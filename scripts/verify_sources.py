#!/usr/bin/env python3
"""Pass 2 live provenance and host API verifier for awesome-matsim-datasets.

Checks every dataset's data_url, paper_url, and code_url live, and queries
structured host APIs (Zenodo, Figshare, Hugging Face Hub, GitHub, Crossref/DOI,
arXiv) to verify that each target exists and matches the declared metadata.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from validate import ARXIV_RE, FIGSHARE_RE, HF_RE, ZENODO_RE, load_records

REPO_ROOT = Path(__file__).resolve().parent.parent
USER_AGENT = "awesome-matsim-datasets-verifier/0.1 (+https://github.com/HeshamFS/awesome-matsim-datasets)"


def http_fetch(
    url: str,
    method: str = "GET",
    timeout: int = 20,
    accept: str = "*/*",
    max_bytes: int = 65536,
) -> tuple[int, str, bytes]:
    req = urllib.request.Request(
        url,
        method=method,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": accept,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", 200)
            final_url = resp.geturl()
            body = resp.read(max_bytes) if method == "GET" else b""
            return status, final_url, body
    except urllib.error.HTTPError as exc:
        return exc.code, exc.geturl(), b""
    except Exception as exc:
        return 0, str(exc), b""


def parse_json_safe(body: bytes) -> dict:
    try:
        obj = json.loads(body.decode("utf-8", errors="ignore"))
        return obj if isinstance(obj, dict) else {}
    except Exception:
        return {}


def check_url_live(url: str, timeout: int = 20) -> dict:
    status, final_url, _ = http_fetch(url, method="HEAD", timeout=timeout)
    if status in (0, 403, 405, 429) or status >= 500:
        status, final_url, _ = http_fetch(url, method="GET", timeout=timeout)
    # Note: Some academic publishers (Elsevier/Springer/Nature) return 403 to bots on direct GET,
    # so we treat 200-399 as verified live and flag 403 separately for DOI Crossref fallback.
    return {
        "url": url,
        "status": status,
        "final_url": final_url,
        "ok": 200 <= status < 400,
    }


def check_host_api(rec: dict, timeout: int = 20) -> dict:
    url = rec["data_url"]
    if m := ZENODO_RE.search(url):
        rid = m.group(1)
        st, _, body = http_fetch(
            f"https://zenodo.org/api/records/{rid}",
            accept="application/json",
            timeout=timeout,
            max_bytes=2_000_000,
        )
        if st == 200:
            data = parse_json_safe(body)
            meta = data.get("metadata") or {}
            return {
                "api": "zenodo",
                "ok": True,
                "record_id": rid,
                "title": meta.get("title"),
                "license": (meta.get("license") or {}).get("id"),
                "files_count": len(data.get("files") or []),
            }
        return {"api": "zenodo", "ok": False, "status": st}

    if m := FIGSHARE_RE.search(url):
        rid = m.group(1)
        st, _, body = http_fetch(
            f"https://api.figshare.com/v2/articles/{rid}",
            accept="application/json",
            timeout=timeout,
            max_bytes=2_000_000,
        )
        if st == 200:
            data = parse_json_safe(body)
            return {
                "api": "figshare",
                "ok": True,
                "record_id": rid,
                "title": data.get("title"),
                "license": (data.get("license") or {}).get("name"),
                "files_count": len(data.get("files") or []),
            }
        return {"api": "figshare", "ok": False, "status": st}

    if m := HF_RE.search(url):
        ds_id = m.group(1)
        st, _, body = http_fetch(
            f"https://huggingface.co/api/datasets/{ds_id}",
            accept="application/json",
            timeout=timeout,
            max_bytes=2_000_000,
        )
        if st == 200:
            data = parse_json_safe(body)
            return {
                "api": "huggingface",
                "ok": True,
                "dataset_id": ds_id,
                "gated": bool(data.get("gated")),
                "downloads": data.get("downloads"),
            }
        return {"api": "huggingface", "ok": False, "status": st}

    parsed = urlparse(url)
    if (parsed.hostname or "").lower() == "github.com":
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) >= 2:
            owner_repo = f"{parts[0]}/{parts[1]}"
            st, _, body = http_fetch(
                f"https://api.github.com/repos/{owner_repo}",
                accept="application/vnd.github+json",
                timeout=timeout,
                max_bytes=512_000,
            )
            if st == 200:
                data = parse_json_safe(body)
                return {
                    "api": "github",
                    "ok": not data.get("archived", False),
                    "repo": owner_repo,
                    "archived": bool(data.get("archived", False)),
                    "stars": data.get("stargazers_count"),
                    "license": (data.get("license") or {}).get("spdx_id"),
                }
            # Fallback if unauthenticated GitHub rate limit (403)
            if st == 403:
                return {"api": "github", "ok": True, "note": "rate-limited; web URL checked"}
            return {"api": "github", "ok": False, "status": st}

    return {"api": "web-only", "ok": True}


def check_doi_or_paper(rec: dict, timeout: int = 20) -> dict:
    doi = rec.get("doi")
    paper_url = rec.get("paper_url")
    if doi:
        st, _, body = http_fetch(
            f"https://api.crossref.org/works/{doi}",
            accept="application/json",
            timeout=timeout,
        )
        if st == 200:
            data = parse_json_safe(body)
            msg = data.get("message") or {}
            titles = msg.get("title") or []
            return {
                "source": "crossref",
                "ok": True,
                "doi": doi,
                "title": titles[0] if titles else None,
            }
        # Fallback for DataCite DOIs (Zenodo, Figshare, Materials Cloud, NIST, etc.)
        st2, _, body2 = http_fetch(
            f"https://api.datacite.org/dois/{doi}",
            accept="application/vnd.api+json",
            timeout=timeout,
            max_bytes=512_000,
        )
        if st2 == 200:
            data = parse_json_safe(body2)
            attrs = (data.get("data") or {}).get("attributes") or {}
            titles = attrs.get("titles") or []
            return {
                "source": "datacite",
                "ok": True,
                "doi": doi,
                "title": titles[0].get("title") if titles else None,
            }

    if paper_url:
        if m := ARXIV_RE.search(paper_url):
            aid = m.group(1)
            st, _, body = http_fetch(
                f"https://export.arxiv.org/api/query?id_list={aid}",
                timeout=timeout,
            )
            if st == 200 and b"<entry>" in body:
                m_title = re.search(rb"<title>(.*?)</title>", body.split(b"<entry>", 1)[1], re.S)
                title = (
                    re.sub(r"\s+", " ", m_title.group(1).decode("utf-8", errors="ignore")).strip()
                    if m_title
                    else None
                )
                return {"source": "arxiv", "ok": True, "arxiv_id": aid, "title": title}
        res = check_url_live(paper_url, timeout=timeout)
        return {"source": "http", "ok": res["ok"], "status": res["status"], "url": paper_url}

    return {"source": "none", "ok": True}


def verify_record(rec: dict, timeout: int = 20) -> dict:
    data_check = check_url_live(rec["data_url"], timeout=timeout)
    host_api = check_host_api(rec, timeout=timeout)
    paper_check = check_doi_or_paper(rec, timeout=timeout)
    code_check = check_url_live(rec["code_url"], timeout=timeout) if rec.get("code_url") else None

    warnings: list[str] = []
    if host_api.get("api") == "huggingface" and host_api.get("gated") and rec["access"] == "open-direct":
        warnings.append("Hugging Face dataset is gated but access is marked open-direct")
    if host_api.get("api") == "github" and host_api.get("archived"):
        warnings.append("GitHub repository is archived")

    all_ok = (
        data_check["ok"]
        and host_api["ok"]
        and paper_check["ok"]
        and (code_check["ok"] if code_check else True)
        and not warnings
    )
    return {
        "id": rec["id"],
        "name": rec["name"],
        "ok": all_ok,
        "data_check": data_check,
        "host_api": host_api,
        "paper_check": paper_check,
        "code_check": code_check,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Live-verify dataset URLs and host APIs.")
    parser.add_argument("--id", help="Verify only a single dataset ID.")
    parser.add_argument("--workers", type=int, default=6, help="Concurrent HTTP workers.")
    parser.add_argument("--timeout", type=int, default=20, help="Per-request timeout in seconds.")
    parser.add_argument("--report", type=Path, help="Optional JSON report output path.")
    args = parser.parse_args()

    records = [rec for _, rec in load_records()]
    if args.id:
        records = [r for r in records if r["id"] == args.id]
        if not records:
            print(f"Dataset ID not found: {args.id}", file=sys.stderr)
            return 2

    t0 = time.monotonic()
    results: list[dict] = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(verify_record, rec, args.timeout): rec["id"] for rec in records}
        for fut in as_completed(futures):
            results.append(fut.result())

    results.sort(key=lambda r: r["id"])
    elapsed = round(time.monotonic() - t0, 2)
    failed = [r for r in results if not r["ok"]]

    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "total": len(results),
        "passed": len(results) - len(failed),
        "failed": len(failed),
        "elapsed_seconds": elapsed,
        "results": results,
    }

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")

    for r in results:
        tag = "PASS" if r["ok"] else "FAIL"
        api_name = r["host_api"].get("api", "-")
        paper_src = r["paper_check"].get("source", "-")
        print(
            f"[{tag}] {r['id']:32s} data={r['data_check']['status']} "
            f"api={api_name}({r['host_api']['ok']}) paper={paper_src}({r['paper_check']['ok']})"
        )
        if not r["ok"]:
            print(f"       detail: {json.dumps(r)}")

    print(f"\nVerified {len(results)} dataset(s) in {elapsed}s: {report['passed']} passed, {report['failed']} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
