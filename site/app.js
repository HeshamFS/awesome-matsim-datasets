'use strict';

const $ = selector => document.querySelector(selector);
const paths = {
  compass: 'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0ZM16.7 7.3l-3 6.4-6.4 3 3-6.4z',
  bookmark: 'M6 3h12a1 1 0 0 1 1 1v17l-7-4.6L5 21V4a1 1 0 0 1 1-1z',
  compare: 'M3 5h7v14H3zM14 5h7v14h-7z',
  shield: 'M12 2c3 2 6 3 9 3 0 9-2 13-9 17C5 18 3 14 3 5c3 0 6-1 9-3Zm-4 10 3 3 5-6',
  github: 'M9 22v-3c-4 .9-4-1.6-6-2m12 5v-4a3.5 3.5 0 0 0-1-2.6C18 15 22 13.6 22 8a6 6 0 0 0-1.7-4.1A5.5 5.5 0 0 0 20 1s-1.5-.3-4.3 1.5a15 15 0 0 0-7.4 0C5.5.7 4 1 4 1a5.5 5.5 0 0 0-.3 2.9A6 6 0 0 0 2 8c0 5.6 4 7 8 7.4A3.5 3.5 0 0 0 9 18v1',
  moon: 'M21 13A9 9 0 0 1 11 3a9.3 9.3 0 1 0 10 10Z',
  sun: 'M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4',
  search: 'M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 0 1 15 0ZM16 16l5 5',
  filters: 'M3 7h4m4 0h10M3 17h10m4 0h4M11 7a2 2 0 1 1-4 0 2 2 0 0 1 4 0Zm6 10a2 2 0 1 1-4 0 2 2 0 0 1 4 0Z',
  grid: 'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  list: 'M8 5h13M8 12h13M8 19h13M3 5h1M3 12h1M3 19h1',
  down: 'M6 9l6 6 6-6', close: 'M6 6l12 12M18 6 6 18',
  external: 'M5 19 19 5M6 5h13v13',
  cite: 'M3 6h7v7l-4 5H3l3-5H3zM14 6h7v7l-4 5h-3l3-5h-3z',
  check: 'M4 12l5 5L20 6',
  atom: 'M15 9C24 18 20 24 9 15S4-2 15 9ZM9 9C0 18 4 24 15 15S20-2 9 9ZM12 12h.01',
  network: 'M12 2l9 5v10l-9 5-9-5V7zM3 7l9 5 9-5M12 12v10M12 2v5',
  wave: 'M2 12c4-21 6 21 10 0s6 21 10 0M2 19h20',
  grains: 'M2 3h20v18H2zM9 3l2 7-5 5-4-1m9-4 6 2 5-5m-5 5-1 9M6 15l3 6',
  mesh: 'M3 5l15-3 3 17-15 3zM3 5l18 14M6 22 18 2M5 14l14-4',
  flow: 'M2 7q4-4 10 0t10 0M2 12q4-4 10 0t10 0M2 17q4-4 10 0t10 0',
  flask: 'M9 3h6m-5 0v7L3 20q0 1 2 1h14q2 0 2-1l-7-10V3M7 15h10',
  db: 'M3 6a9 3.5 0 1 0 18 0A9 3.5 0 1 0 3 6ZM3 6v12a9 3.5 0 1 0 18 0V6M3 12a9 3.5 0 1 0 18 0',
  chip: 'M5 5h14v14H5zM9 9h6v6H9zM9 2v3m6-3v3M9 19v3m6-3v3M2 9h3m-3 6h3m14-6h3m-3 6h3',
};
function icon(name) {
  return `<svg class="icon ${name}" viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[name]}"/></svg>`;
}
document.querySelectorAll('[data-icon]').forEach(el => el.outerHTML = icon(el.dataset.icon));

const domains = {
  'electronic-dft': ['Electronic Structure & DFT', 'atom', '#185af1'],
  'mlip-atomistic': ['MLIP & Atomistic', 'network', '#8043da'],
  'md-polymers-soft-matter': ['Molecular Dynamics', 'wave', '#ba337e'],
  'microstructure-phase-field': ['Microstructure & Phase‑Field', 'grains', '#c44150'],
  'continuum-fem-mechanics': ['Continuum & FEM', 'mesh', '#c05515'],
  'multiphysics-cfd-process': ['Multiphysics & CFD', 'flow', '#00877f'],
  'experimental-validation': ['Experimental Validation', 'flask', '#6852be'],
  'apis-platforms-standards': ['APIs & Databases', 'db', '#047ca8'],
  'agents-llm-benchmarks': ['AI & LLM Benchmarks', 'chip', '#955914'],
};
const access = {
  'open-direct': 'Open download', 'open-registration': 'Registration',
  'non-commercial': 'Non-commercial', 'subset-open': 'Public subset', proprietary: 'Proprietary',
};
const featured = ['jarvis-dft', 'omat24', 'pdebench', 'nist-pfhub', 'spice-v2', 'fem-bench',
  'matbench-discovery', 'materials-project-api', 'cod'];
const fields = { category: 'Simulation domain', scale: 'Scale', formats: 'Format',
  access: 'Access', tier: 'Verification tier' };
const selected = new Map(Object.keys(fields).map(key => [key, new Set()]));
const comparing = new Set();
const saved = new Set();
const byId = new Map();
const titles = new Map();
const searchIndex = new Map();
const batch = 18;
let records = [], visible = batch, savedOnly = false, toastTimer;

function esc(value) {
  return String(value ?? '').replace(/[&<>"']/g, c => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  })[c]);
}

function toast(message) {
  clearTimeout(toastTimer);
  const el = $('#toast');
  el.textContent = message;
  if (el.showPopover) el.showPopover();
  else el.style.display = 'block';
  toastTimer = setTimeout(() => {
    if (el.hidePopover) el.hidePopover();
    else el.style.display = 'none';
  }, 2400);
}

function store(key, value) {
  try { localStorage.setItem('matsim-' + key, value); }
  catch { toast('Browser storage unavailable. Changes last until reload.'); }
}
function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  $('#theme').innerHTML = icon(theme === 'dark' ? 'sun' : 'moon');
  $('.brand img').src = theme === 'dark' ? 'mark-dark.svg' : 'mark.svg';
}
let initialTheme = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
try { initialTheme = localStorage.getItem('matsim-theme') || initialTheme; } catch {}
setTheme(initialTheme);
$('#theme').onclick = () => {
  const theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  setTheme(theme);
  store('theme', theme);
};

function values(d, key) {
  if (key === 'tier') return [String(d.verification.tier)];
  return [].concat(d[key]);
}
function label(key, value) {
  if (key === 'category') return domains[value]?.[0] || titles.get(value);
  if (key === 'access') return access[value] || value;
  if (key === 'tier') return 'Tier ' + value;
  return value.charAt(0).toUpperCase() + value.slice(1);
}
function buildFilters() {
  $('#groups').innerHTML = Object.entries(fields).map(([key, title]) => {
    const all = records.flatMap(d => values(d, key));
    const options = key === 'category' ? [...titles.keys()] : [...new Set(all)].sort();
    return `<details ${['category','scale'].includes(key) ? 'open' : ''}>
      <summary>${title}${icon('down')}</summary>
      ${options.map(value => {
        const domain = key === 'category' && domains[value];
        return `<label title="${esc(key === 'category' ? titles.get(value) : label(key, value))}">
          <input type="checkbox" name="${key}" value="${esc(value)}">
          ${domain ? `<span style="--color:${domain[2]}">${icon(domain[1])}</span>` : ''}
          ${esc(label(key, value))}<small>${all.filter(x => x === value).length}</small></label>`;
      }).join('')}
    </details>`;
  }).join('');
}
function normalize(text) {
  return text.toLowerCase().replace(/[-_/–]/g, ' ').trim();
}
function matches(d, terms) {
  if (savedOnly && !saved.has(d.id)) return false;
  for (const [key, options] of selected) {
    if (options.size && !values(d, key).some(value => options.has(value))) return false;
  }
  return terms.every(term => searchIndex.get(d.id).includes(term));
}
function rank(d) {
  const pos = featured.indexOf(d.id);
  return pos < 0 ? featured.length : pos;
}
const sorters = {
  featured: (a, b) => rank(a) - rank(b),
  name: (a, b) => a.name.localeCompare(b.name, 'en', { numeric: true }),
  newest: (a, b) => b.release_date.localeCompare(a.release_date),
  tier: (a, b) => b.verification.tier - a.verification.tier,
};
function saveButton(d) {
  return `<button class="save" data-save="${d.id}" aria-pressed="${saved.has(d.id)}"
    title="Save dataset" aria-label="Save ${esc(d.name)}">${icon('bookmark')}</button>`;
}
function actions(d) {
  return `<button data-compare="${d.id}" aria-pressed="${comparing.has(d.id)}">
    ${icon(comparing.has(d.id) ? 'check' : 'compare')}Compare</button>
    <button data-cite="${d.id}" title="Copy BibTeX">${icon('cite')}Copy BibTeX</button>`;
}
function card(d) {
  const [name, glyph, color] = domains[d.category] || [titles.get(d.category), 'db', '#185af1'];
  return `<article style="--color:${color}">
    <div class="figure"><img src="figures/${d.category}.webp" alt="" loading="lazy"></div>
    ${saveButton(d)}
    <div class="body">
      <div class="domain">${icon(glyph)}${esc(name)}</div>
      <h3><button data-detail="${d.id}">${esc(d.name)}</button></h3>
      <p>${esc(d.summary)}</p>
      <div class="tags"><span class="tier">${icon('shield')}Tier ${d.verification.tier}</span>
        ${d.formats.slice(0, 3).map(f => `<span>${esc(f)}</span>`).join('')}
        ${d.formats.length > 3 ? `<span>+${d.formats.length - 3}</span>` : ''}
      </div>
    </div>
    <div class="actions">${actions(d)}</div>
  </article>`;
}
function render(reset = false) {
  if (reset) visible = batch;
  const query = $('#query').value.trim();
  const terms = normalize(query).split(/\s+/);
  const sort = sorters[$('#sort').value];
  const results = records.filter(d => matches(d, terms)).sort((a,b) => sort(a,b) || sorters.name(a,b));
  const chips = [];
  for (const [key, options] of selected) {
    for (const value of options) {
      chips.push(`<button data-remove="${key}" data-value="${esc(value)}">${esc(label(key,value))}${icon('close')}</button>`);
    }
  }
  $('#chips').innerHTML = chips.join('');
  const heading = savedOnly ? 'Saved datasets' : chips.length || query ? 'Search results' : 'All datasets';
  $('#heading').innerHTML = `${heading} <span>${results.length}</span>`;
  $('#apply').textContent = `Show ${results.length} results`;
  $('#saved span').textContent = saved.size || '';
  $('#compare span').textContent = comparing.size || '';
  $('#saved').setAttribute('aria-pressed', savedOnly);
  $('#explore').setAttribute('aria-pressed', !savedOnly);
  $('#tray').hidden = !comparing.size;
  $('#tray').innerHTML = `<button data-clear aria-label="Clear comparison">${icon('close')}</button>
    ${comparing.size} of 4 selected <button class="primary" data-open>Compare ${icon('compare')}</button>`;
  $('#more').hidden = results.length <= visible;
  $('#records').innerHTML = results.slice(0, visible).map(card).join('') || (
    savedOnly && !saved.size
      ? `<div class="empty">${icon('bookmark')}<h3>No saved datasets yet</h3>
          <p>Use the bookmark on a dataset to save it in this browser.</p><button class="primary" data-browse>Explore datasets</button></div>`
      : `<div class="empty">${icon('search')}<h3>No matching datasets</h3>
          <p>Try a different search or remove a filter.</p><button class="primary" data-reset>Clear search and filters</button></div>`
  );
}

function bibtex(d) {
  const year = d.release_date.slice(0, 4);
  const tex = text => text.replace(/[&%_#$]/g, '\\$&');
  return [
    `@misc{${d.id.replace(/[^a-z0-9]/gi, '')}${year},`,
    `  title = {{${tex(d.name)}}},`,
    d.authors_or_org && `  author = {{${tex(d.authors_or_org)}}},`,
    `  year = {${year}},`,
    d.doi && `  doi = {${d.doi}},`,
    `  url = {${d.data_url}}`,
    '}',
  ].filter(Boolean).join('\n');
}
async function copy(text, label) {
  try {
    await navigator.clipboard.writeText(text);
    toast(label + ' copied');
  } catch {
    const field = document.createElement('textarea');
    field.value = text;
    field.setAttribute('aria-label', label);
    ($('#modal').open ? $('#content') : document.body).append(field);
    field.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch {}
    if (ok) { field.remove(); toast(label + ' copied'); }
    else {
      field.remove();
      modal('Copy ' + label, '<textarea readonly aria-label="Select and copy"></textarea>');
      $('#content textarea').value = text;
      $('#content textarea').select();
    }
  }
}
function modal(title, html, mode = '') {
  $('#modal').className = mode;
  $('#title').textContent = title;
  $('#content').innerHTML = html;
  $('#modal').showModal();
  $('#modal').scrollTop = 0;
  $('#close').focus({ preventScroll: true });
}
function links(d) {
  return ['data','paper','code'].map(key => {
    const url = d[key + '_url'];
    return url ? `<a href="${esc(url)}" target="_blank" rel="noopener">${key}${icon('external')}</a>` : '';
  }).join('');
}
const attributes = {
  Domain: d => titles.get(d.category),
  Scale: d => label('scale', d.scale),
  Modality: d => d.modality,
  Methods: d => d.physics_method.join(', '),
  Observables: d => d.observables.join(', '),
  Size: d => d.size.display,
  Formats: d => d.formats.join(', '),
  Access: d => label('access', d.access),
  License: d => d.license,
  Released: d => d.release_date,
  Attribution: d => d.authors_or_org,
  DOI: d => d.doi,
  Verification: d => `Tier ${d.verification.tier} · ${d.verification.last_verified} · ${d.verification.verified_by}`,
};
function showDetail(d) {
  const checks = d.verification.checks.map(c => `<span>${icon('check')}${esc(c)}</span>`);
  modal(d.name, `
    <div class="sources">${links(d)}${saveButton(d)}</div>
    <p>${esc(d.summary)}</p>
    <div class="actions">${actions(d)}</div>
    ${d.caveats.length ? `<h3>Caveats</h3><ul>${d.caveats.map(c => `<li>${esc(c)}</li>`).join('')}</ul>` : ''}
    <dl>${Object.entries(attributes).map(([label, get]) =>
      `<dt>${label}</dt><dd>${esc(get(d) || '—')}</dd>`).join('')}</dl>
    <h3>Verification checks</h3><div class="tags">${checks.join('')}</div>
    ${d.loader_snippet ? `<div class="row"><h3>Loader snippet</h3>
      <button class="link" data-snippet="${d.id}">Copy code</button></div>
      <pre><code>${esc(d.loader_snippet)}</code></pre>` : ''}
    <details><summary>BibTeX ${icon('down')}</summary><pre>${esc(bibtex(d))}</pre></details>`);
}
function comparison() {
  const items = [...comparing].map(id => byId.get(id));
  if (!items.length) {
    modal('Compare datasets', `<p>Choose Compare on up to four datasets to see methods, observables, access and caveats side by side.</p>
      <button class="primary" data-browse>Explore datasets</button>`);
    return;
  }
  const rows = { ...attributes, Caveats: d => d.caveats.join(' ') };
  modal('Compare datasets', `<div class="scroll"><table>
    <thead><tr><th>Dataset</th>${items.map(d => `<th scope="col">
      <button class="link" data-detail="${d.id}">${esc(d.name)}</button>
      <button data-compare="${d.id}" aria-label="Remove ${esc(d.name)}">${icon('close')}</button>
      </th>`).join('')}</tr></thead>
    <tbody><tr><th scope="row">Sources</th>${items.map(d =>
      `<td><div class="sources">${links(d)}</div><button data-cite="${d.id}">Copy BibTeX</button></td>`).join('')}</tr>
    ${Object.entries(rows).map(([label,get]) => `<tr><th scope="row">${label}</th>
      ${items.map(d => `<td>${esc(get(d) || '—')}</td>`).join('')}</tr>`).join('')}
    </tbody></table></div>`, 'comparison');
}
function resetFilters() {
  $('#query').value = '';
  for (const options of selected.values()) options.clear();
  document.querySelectorAll('#groups input').forEach(el => el.checked = false);
  render(true);
}
function browse(onlySaved) {
  $('#modal').close();
  savedOnly = onlySaved;
  resetFilters();
  $('#catalog').scrollIntoView();
}
function updateAction(button, d) {
  const { save, compare } = button.dataset;
  if (save) {
    if (saved.has(save)) saved.delete(save);
    else saved.add(save);
    store('saved', JSON.stringify([...saved]));
  } else {
    if (comparing.has(compare)) comparing.delete(compare);
    else if (comparing.size < 4) comparing.add(compare);
    else return toast('Remove a dataset before adding a fifth.');
  }
  render();
  if ($('#modal').open) {
    if ($('#modal').classList.contains('comparison')) comparison();
    else {
      button.setAttribute('aria-pressed', save ? saved.has(save) : comparing.has(compare));
      if (compare) button.innerHTML = icon(comparing.has(compare) ? 'check' : 'compare') + 'Compare';
    }
  } else {
    const selector = save ? `[data-save="${d.id}"]` : `[data-compare="${d.id}"]`;
    $(selector)?.focus({ preventScroll: true });
  }
}
document.addEventListener('click', event => {
  const button = event.target.closest('button');
  if (!button) return;
  const data = button.dataset;
  if ('reset' in data) resetFilters();
  if ('browse' in data) browse(false);
  if ('clear' in data) { comparing.clear(); render(); }
  if ('open' in data) comparison();
  if (data.detail) showDetail(byId.get(data.detail));
  if (data.cite) copy(bibtex(byId.get(data.cite)), 'BibTeX');
  if (data.snippet) copy(byId.get(data.snippet).loader_snippet, 'Loader snippet');
  if (data.save || data.compare) updateAction(button, byId.get(data.save || data.compare));
  if (data.remove) {
    selected.get(data.remove).delete(data.value);
    document.querySelectorAll('#groups input').forEach(el => {
      if (el.name === data.remove && el.value === data.value) el.checked = false;
    });
    render(true);
  }
});
$('#groups').onchange = ({target}) => {
  const options = selected.get(target.name);
  if (target.checked) options.add(target.value);
  else options.delete(target.value);
  render(true);
};
$('#explore').onclick = () => browse(false);
$('#saved').onclick = () => browse(true);
$('#compare').onclick = comparison;
$('#verification').onclick = () => modal('Verification standard', `
  <p>Each record lists its checks, verifier and verification date. Verification describes the evidence collected at that time. Access terms and upstream files can change.</p>
  <h3>Catalog checks</h3><p>The builder validates required metadata and checks for duplicate identifiers, URLs and DOIs.</p>
  <h3>Tier 2 · Source cross-check</h3><p>Records are checked against the host and primary paper. Inspect the individual checks and caveats before using a dataset.</p>
  <h3>Tier 3 · Sample parsed</h3><p>This tier also requires downloading and parsing a sample. Neither tier establishes that the scientific results were reproduced.</p>
  <a class="link" href="https://github.com/HeshamFS/awesome-matsim-datasets#verification-standard" target="_blank" rel="noopener">Read the verification standard ↗</a>`);
$('#close').onclick = () => $('#modal').close();
$('#showFilters').onclick = () => {
  $('#drawer').append($('#filters'));
  $('#drawer').showModal();
};
$('#apply').onclick = () => $('#drawer').close();
$('#drawer').onclose = () => $('#catalog').prepend($('#filters'));
matchMedia('(min-width: 981px)').onchange = e => { if (e.matches) $('#drawer').close(); };
document.querySelectorAll('dialog').forEach(dialog => dialog.onclick = e => {
  if (e.target !== dialog) return;
  const box = dialog.getBoundingClientRect();
  if (e.clientX < box.left || e.clientX > box.right || e.clientY < box.top || e.clientY > box.bottom) dialog.close();
});
$('#query').oninput = $('#sort').onchange = () => render(true);
const compact = matchMedia('(max-width: 370px)');
function searchHint() {
  $('#query').placeholder = compact.matches ? 'Search datasets, methods...' : 'Search datasets, methods, materials...';
}
compact.onchange = searchHint;
searchHint();
document.addEventListener('keydown', e => {
  if (e.key === '/' && !e.ctrlKey && !e.metaKey && !$('dialog[open]') && e.target !== $('#query')) {
    e.preventDefault();
    $('#query').focus();
  }
});
$('#more').onclick = () => {
  visible += batch;
  render();
  $('#records').children[visible - batch]?.querySelector('[data-detail]').focus({ preventScroll:true });
};
function layout(list) {
  $('#records').classList.toggle('listView', list);
  $('#grid').setAttribute('aria-pressed', !list);
  $('#list').setAttribute('aria-pressed', list);
}
$('#grid').onclick = () => layout(false);
$('#list').onclick = () => layout(true);

async function load() {
  const response = await fetch('data/datasets.json');
  if (!response.ok) throw Error(response.status);
  const catalog = await response.json();
  records = catalog.datasets;
  for (const c of catalog.categories) titles.set(c.id, c.title);
  for (const d of records) {
    byId.set(d.id, d);
    searchIndex.set(d.id, normalize([d.name, d.id, titles.get(d.category), d.summary, d.domain_tags,
      d.physics_method, d.observables, d.scale, d.formats, d.modality, d.license, d.authors_or_org,
      d.doi, d.access, d.caveats, d.release_date].flat().join(' ')));
  }
  try {
    for (const id of JSON.parse(localStorage.getItem('matsim-saved') || '[]')) {
      if (byId.has(id)) saved.add(id);
    }
  } catch {}
  $('#subtitle').innerHTML = `Explore <strong>${records.length} verified datasets</strong> across <strong>${titles.size} simulation domains</strong>.`;
  buildFilters();
  render();
}
load().catch(error => {
  console.error(error);
  $('#heading').textContent = 'Catalog unavailable';
  $('#records').innerHTML = '<p>Unable to load the catalog. <a class="link" href="./">Retry</a></p>';
});
