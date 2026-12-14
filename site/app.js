(() => {
  const ACCESS_LABELS = {
    "open-direct": "Open (direct)",
    "open-registration": "Open (registration)",
    "non-commercial": "Non-commercial",
    "subset-open": "Public subset",
    proprietary: "Proprietary",
  };

  let allDatasets = [];
  let categoryMap = {};
  let activeScales = new Set();

  const els = {
    search: document.getElementById("searchInput"),
    category: document.getElementById("categorySelect"),
    format: document.getElementById("formatSelect"),
    access: document.getElementById("accessSelect"),
    sort: document.getElementById("sortSelect"),
    rows: document.getElementById("datasetRows"),
    tableContainer: document.getElementById("tableContainer"),
    emptyState: document.getElementById("emptyState"),
    resultsMeta: document.getElementById("resultsMeta"),
    statTotal: document.getElementById("statTotal"),
    statScales: document.getElementById("statScales"),
    statOpen: document.getElementById("statOpen"),
    scaleChips: document.getElementById("scaleChips"),
    resetBtn: document.getElementById("resetFiltersBtn"),
    themeBtn: document.getElementById("themeToggle"),
    modal: document.getElementById("detailModal"),
    modalTitle: document.getElementById("modalTitle"),
    modalKicker: document.getElementById("modalKicker"),
    modalBody: document.getElementById("modalBody"),
    closeModalBtn: document.getElementById("closeModalBtn"),
    toast: document.getElementById("toast"),
  };

  function esc(str) {
    return String(str ?? "")
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
  }

  let toastTimer = null;
  function showToast(msg) {
    els.toast.textContent = msg;
    els.toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      els.toast.hidden = true;
    }, 2400);
  }

  function makeBibtex(ds) {
    const year = (ds.release_date || "2026").slice(0, 4);
    const key = ds.id.replace(/[^a-z0-9]/gi, "");
    const lines = [
      `@misc{${key}${year},`,
      `  title = {${ds.name}},`,
      `  author = {${ds.authors_or_org || "Unknown"}},`,
      `  year = {${year}},`,
      ds.doi ? `  doi = {${ds.doi}},` : null,
      `  url = {${ds.data_url}}`,
      `}`,
    ].filter(Boolean);
    return lines.join("\n");
  }

  function initTheme() {
    const saved = localStorage.getItem("matsim-theme");
    if (saved === "light" || saved === "dark") {
      document.documentElement.setAttribute("data-theme", saved);
    }
    const updateLabel = () => {
      const current =
        document.documentElement.getAttribute("data-theme") ||
        (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
      els.themeBtn.textContent = current === "dark" ? "Light mode" : "Dark mode";
    };
    updateLabel();
    els.themeBtn.addEventListener("click", () => {
      const cur =
        document.documentElement.getAttribute("data-theme") ||
        (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
      const next = cur === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem("matsim-theme", next);
      updateLabel();
    });
  }

  function syncScaleUI() {
    els.scaleChips.querySelectorAll(".chip").forEach((btn) => {
      const s = btn.dataset.scale;
      if (!s) {
        btn.setAttribute("aria-pressed", String(activeScales.size === 0));
      } else {
        btn.setAttribute("aria-pressed", String(activeScales.has(s)));
      }
    });
    document.querySelectorAll(".scale-card").forEach((card) => {
      const group = (card.dataset.scaleFilter || "").split(",").filter(Boolean);
      const isMatch =
        activeScales.size === group.length && group.every((g) => activeScales.has(g));
      card.setAttribute("aria-pressed", String(isMatch));
    });
  }

  function filterAndRender() {
    const q = els.search.value.trim().toLowerCase();
    const cat = els.category.value;
    const fmt = els.format.value;
    const acc = els.access.value;
    const sortBy = els.sort.value;

    let filtered = allDatasets.filter((ds) => {
      if (cat && ds.category !== cat) return false;
      if (fmt && !(ds.formats || []).includes(fmt)) return false;
      if (acc && ds.access !== acc) return false;
      if (activeScales.size > 0 && !activeScales.has(ds.scale)) return false;
      if (q) {
        const hay = [
          ds.name,
          ds.summary,
          ds.authors_or_org,
          ds.license,
          ...(ds.physics_method || []),
          ...(ds.observables || []),
          ...(ds.formats || []),
          ...(ds.domain_tags || []),
        ]
          .join(" ")
          .toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (sortBy === "newest") {
      filtered.sort((a, b) => (b.release_date || "").localeCompare(a.release_date || ""));
    } else if (sortBy === "tier") {
      filtered.sort(
        (a, b) =>
          (b.verification?.tier || 0) - (a.verification?.tier || 0) ||
          a.name.localeCompare(b.name)
      );
    } else {
      filtered.sort((a, b) => a.name.localeCompare(b.name));
    }

    els.resultsMeta.textContent = `Showing ${filtered.length} of ${allDatasets.length} verified datasets`;

    if (filtered.length === 0) {
      els.tableContainer.hidden = true;
      els.emptyState.hidden = false;
      return;
    }

    els.tableContainer.hidden = false;
    els.emptyState.hidden = true;

    els.rows.innerHTML = filtered
      .map((ds) => {
        const methods = (ds.physics_method || [])
          .map((m) => `<span class="tag">${esc(m)}</span>`)
          .join("");
        const obs = (ds.observables || [])
          .slice(0, 4)
          .map((o) => `<span class="tag">${esc(o)}</span>`)
          .join("");
        const fmts = (ds.formats || [])
          .map((f) => `<span class="tag">${esc(f)}</span>`)
          .join("");
        const caveats =
          ds.caveats && ds.caveats.length
            ? `<div class="ds-caveat">${esc(ds.caveats[0])}</div>`
            : "";
        return `
          <tr>
            <td>
              <a class="ds-name" href="${esc(ds.data_url)}" target="_blank" rel="noopener">${esc(ds.name)}</a>
              <p class="ds-summary">${esc(ds.summary)}</p>
              ${caveats}
            </td>
            <td>
              <div class="tag-list">${methods}</div>
              <div class="tag-list" style="margin-top:6px">${obs}</div>
            </td>
            <td>
              <div style="font-variant-numeric:tabular-nums;margin-bottom:6px">${esc(ds.size?.display || "Not stated")}</div>
              <div class="tag-list">${fmts}</div>
            </td>
            <td>
              <div>${esc(ACCESS_LABELS[ds.access] || ds.access)}</div>
              <div class="tag" style="margin-top:6px">${esc(ds.license)}</div>
            </td>
            <td>
              <span class="tier-badge">Tier ${esc(ds.verification?.tier)}</span>
              <div style="font-family:var(--font-mono);font-size:10.5px;color:var(--muted-foreground);margin-top:6px">
                ${esc(ds.verification?.last_verified)}
              </div>
            </td>
            <td>
              <div class="row-actions">
                <a class="mini-btn" href="${esc(ds.data_url)}" target="_blank" rel="noopener">Data</a>
                ${ds.paper_url ? `<a class="mini-btn" href="${esc(ds.paper_url)}" target="_blank" rel="noopener">Paper</a>` : ""}
                <button class="mini-btn" type="button" data-detail-id="${esc(ds.id)}">Details</button>
                <button class="mini-btn" type="button" data-bib-id="${esc(ds.id)}">BibTeX</button>
              </div>
            </td>
          </tr>
        `;
      })
      .join("");
  }

  function openDetail(id) {
    const ds = allDatasets.find((d) => d.id === id);
    if (!ds) return;
    els.modalKicker.textContent = `${categoryMap[ds.category] || ds.category} / ${ds.scale} / Released ${ds.release_date}`;
    els.modalTitle.textContent = ds.name;

    const checks = (ds.verification?.checks || [])
      .map((c) => `<span class="tag">${esc(c)}</span>`)
      .join("");
    const caveats =
      ds.caveats && ds.caveats.length
        ? `<div class="ds-caveat" style="margin-top:12px">${ds.caveats.map(esc).join("<br>")}</div>`
        : "";
    const snippet = ds.loader_snippet
      ? `<h4 style="margin:16px 0 4px;font-size:13px">Python Loader Snippet</h4><pre class="code-block"><code>${esc(ds.loader_snippet)}</code></pre>`
      : "";

    els.modalBody.innerHTML = `
      <p style="margin:0;color:var(--muted-foreground)">${esc(ds.summary)}</p>
      ${caveats}
      <dl style="display:grid;grid-template-columns:130px 1fr;gap:8px 14px;margin:16px 0;font-size:13px">
        <dt style="color:var(--muted-foreground)">Authors / Org</dt><dd style="margin:0">${esc(ds.authors_or_org || "Not stated")}</dd>
        <dt style="color:var(--muted-foreground)">Size</dt><dd style="margin:0">${esc(ds.size?.display)}</dd>
        <dt style="color:var(--muted-foreground)">Formats</dt><dd style="margin:0">${esc((ds.formats || []).join(", "))}</dd>
        <dt style="color:var(--muted-foreground)">Access / License</dt><dd style="margin:0">${esc(ACCESS_LABELS[ds.access] || ds.access)} (${esc(ds.license)})</dd>
        <dt style="color:var(--muted-foreground)">Verification</dt><dd style="margin:0">Tier ${esc(ds.verification?.tier)} &middot; Verified ${esc(ds.verification?.last_verified)} by ${esc(ds.verification?.verified_by)}</dd>
      </dl>
      <div class="tag-list">${checks}</div>
      ${snippet}
      <div class="hero-actions" style="margin-top:18px">
        <a class="btn-primary" href="${esc(ds.data_url)}" target="_blank" rel="noopener">Open dataset</a>
        ${ds.paper_url ? `<a class="link-arrow" href="${esc(ds.paper_url)}" target="_blank" rel="noopener">Primary paper &rarr;</a>` : ""}
        ${ds.code_url ? `<a class="link-arrow" href="${esc(ds.code_url)}" target="_blank" rel="noopener">Code &rarr;</a>` : ""}
      </div>
    `;
    els.modal.showModal();
  }

  async function boot() {
    initTheme();
    try {
      const resp = await fetch("data/datasets.json");
      const payload = await resp.json();
      allDatasets = payload.datasets || [];
      (payload.categories || []).forEach((c) => {
        categoryMap[c.id] = c.title;
        const opt = document.createElement("option");
        opt.value = c.id;
        const count = allDatasets.filter((d) => d.category === c.id).length;
        opt.textContent = `${c.title} (${count})`;
        els.category.appendChild(opt);
      });

      const formats = [...new Set(allDatasets.flatMap((d) => d.formats || []))].sort();
      formats.forEach((f) => {
        const opt = document.createElement("option");
        opt.value = f;
        opt.textContent = f;
        els.format.appendChild(opt);
      });

      els.statTotal.textContent = String(allDatasets.length);
      els.statScales.textContent = String((payload.categories || []).length);
      els.statOpen.textContent = String(
        allDatasets.filter((d) => d.access === "open-direct").length
      );

      filterAndRender();
    } catch (err) {
      els.resultsMeta.textContent = "Could not load catalog data.";
      console.error(err);
    }

    ["input", "change"].forEach((ev) => {
      els.search.addEventListener(ev, filterAndRender);
      els.category.addEventListener(ev, filterAndRender);
      els.format.addEventListener(ev, filterAndRender);
      els.access.addEventListener(ev, filterAndRender);
      els.sort.addEventListener(ev, filterAndRender);
    });

    els.scaleChips.addEventListener("click", (e) => {
      const btn = e.target.closest(".chip");
      if (!btn) return;
      const s = btn.dataset.scale;
      if (!s) {
        activeScales.clear();
      } else if (activeScales.has(s)) {
        activeScales.delete(s);
      } else {
        activeScales.add(s);
      }
      syncScaleUI();
      filterAndRender();
    });

    document.querySelectorAll(".scale-card").forEach((card) => {
      card.addEventListener("click", () => {
        const group = (card.dataset.scaleFilter || "").split(",").filter(Boolean);
        const already =
          activeScales.size === group.length && group.every((g) => activeScales.has(g));
        activeScales.clear();
        if (!already) group.forEach((g) => activeScales.add(g));
        syncScaleUI();
        filterAndRender();
        document.getElementById("catalog").scrollIntoView({ behavior: "smooth" });
      });
    });

    els.resetBtn.addEventListener("click", () => {
      els.search.value = "";
      els.category.value = "";
      els.format.value = "";
      els.access.value = "";
      activeScales.clear();
      syncScaleUI();
      filterAndRender();
    });

    els.rows.addEventListener("click", async (e) => {
      const detailBtn = e.target.closest("[data-detail-id]");
      if (detailBtn) {
        openDetail(detailBtn.dataset.detailId);
        return;
      }
      const bibBtn = e.target.closest("[data-bib-id]");
      if (bibBtn) {
        const ds = allDatasets.find((d) => d.id === bibBtn.dataset.bibId);
        if (ds) {
          try {
            await navigator.clipboard.writeText(makeBibtex(ds));
            showToast(`Copied BibTeX for ${ds.name}`);
          } catch {
            showToast("Clipboard unavailable in this browser");
          }
        }
      }
    });

    els.closeModalBtn.addEventListener("click", () => els.modal.close());
    els.modal.addEventListener("click", (e) => {
      if (e.target === els.modal) els.modal.close();
    });
  }

  boot();
})();
