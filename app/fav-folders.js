/* Favourite folders, shared by "My account" (account-page.js) and the picture card (the 📁 Folder button).
   Folders live in localStorage "gm-favdirs"; account.js syncs them. Free plan: 3 folders, supporters: unlimited.
   Pure rules (limit, one folder per painting) are in account-sync.js (GMSync). */
(function () {
  "use strict";
  const S = window.GMSync, KEY = "gm-favdirs";
  if (!S) return;
  const read = () => { try { return S.cleanDirs(JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { return {}; } };
  const save = (d) => { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} };
  const limit = () => { const a = window.GMAcct; return a && a.user ? a.folderLimit : S.FOLDERS_FREE; };
  const order = (d) => Object.keys(d).sort((x, y) => d[x].o - d[y].o || (x < y ? -1 : 1));
  const folderOf = (d, id) => order(d).find((k) => d[k].ids.includes(id)) || "";
  const newId = () => "f" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
  /* returns the new folder id, or "" at the plan limit */
  function create(name) {
    const lim = limit(), d = S.addFolder(read(), name, lim === Infinity ? "supporter" : "free", Date.now(), newId());
    if (!d) return "";
    const added = Object.keys(d).find((k) => !(k in read())); save(d); return added;
  }
  function move(ids, fid) { let d = read(); (Array.isArray(ids) ? ids : [ids]).forEach((id) => { d = S.moveToFolder(d, id, fid || null); }); save(d); }
  window.GMFolders = { read, save, limit, order, folderOf, create, move };

  /* ---- 📁 Folder button on the picture card ---- */
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const css = document.createElement("style");
  css.textContent = `#fdMenu{position:absolute;left:0;top:46px;z-index:6;background:#1b1812;border:1px solid var(--line);border-radius:10px;box-shadow:0 14px 34px rgba(0,0,0,.55);padding:6px;display:none;min-width:230px;max-width:min(320px,90vw)}#fdMenu.show{display:grid;gap:2px}
#fdMenu .fdh{font-size:12px;color:var(--mute);padding:4px 10px 6px}#fdMenu button{display:flex;justify-content:space-between;gap:10px;min-height:42px;align-items:center;text-align:left;border:0;background:none;color:var(--ink);font:inherit;font-size:14.5px;padding:0 10px;border-radius:8px}#fdMenu button:hover{background:rgba(212,171,85,.15)}#fdMenu button[aria-checked=true]{color:var(--gilt)}#fdMenu input{min-height:42px;border-radius:8px;border:1px solid var(--gilt);background:var(--bg);color:var(--ink);padding:0 10px;font:inherit;font-size:15px}#lcFolder.on{border-color:var(--gilt);color:var(--gilt)}`;
  document.head.appendChild(css);

  let naming = false;
  let curId = "";
  function paint(id) {
    const m = document.getElementById("fdMenu"), b = document.getElementById("lcFolder"); if (!m || !b) return;
    const d = read(), ord = order(d), here = folderOf(d, id), lim = limit();
    b.classList.toggle("on", !!here); b.textContent = here ? "📁 " + d[here].name : "📁 Folder";
    let h = `<div class="fdh">Keep this painting in a folder (it is also added to your favourites)</div>`;
    ord.forEach((k) => { h += `<button type="button" role="menuitemradio" aria-checked="${k === here}" data-fd="${esc(k)}"><span>📁 ${esc(d[k].name)}</span><span>${k === here ? "✓" : ""}</span></button>`; });
    if (here) h += `<button type="button" role="menuitem" data-fd="-">Take out of its folder</button>`;
    if (naming) h += `<input id="fdName" maxlength="40" placeholder="New folder name" aria-label="New folder name">`;
    else if (ord.length < lim) h += `<button type="button" role="menuitem" data-fd="+">＋ New folder…</button>`;
    else h += `<div class="fdh">Free accounts can have ${lim} folders. Members get unlimited folders.</div>`;
    m.innerHTML = h;
    const i = document.getElementById("fdName"); if (i) i.focus();
  }
  const toast = (t) => { try { window.GMPage.toast(t); } catch (e) {} };
  function put(id, fid) {
    if (fid) { try { window.GMPage.favPainting(id); } catch (e) {} }
    move([id], fid); paint(id);
    try { if (window.renderAcctPage && document.body.classList.contains("showAcct")) window.renderAcctPage(); } catch (e) {}
  }
  document.addEventListener("click", (e) => {
    const m = document.getElementById("fdMenu"); if (!m) return;
    const b = e.target.closest("#lcFolder");
    if (b) {
      e.stopPropagation();
      if (m.classList.contains("show")) { m.classList.remove("show"); return; }
      naming = false; curId = b.dataset.id || window.GMPage.lcId(); paint(curId); m.classList.add("show"); return;
    }
    const it = e.target.closest("#fdMenu [data-fd]");
    if (it) {
      e.stopPropagation(); const k = it.dataset.fd;
      if (k === "+") { naming = true; paint(curId); return; }
      put(curId, k === "-" ? "" : k); toast(k === "-" ? "Taken out of its folder" : "Added to " + (read()[k] || {}).name); return;
    }
    if (!e.target.closest("#fdMenu")) m.classList.remove("show");
  }, true);
  document.addEventListener("keydown", (e) => {
    if (e.target.id !== "fdName") return;
    if (e.key === "Enter") { e.preventDefault(); const v = e.target.value.trim(); naming = false; if (v) { const k = create(v); if (k) { put(curId, k); toast("Added to " + v); return; } toast("Free accounts can have " + limit() + " folders"); } paint(curId); }
    else if (e.key === "Escape") { naming = false; paint(curId); }
  });
})();
