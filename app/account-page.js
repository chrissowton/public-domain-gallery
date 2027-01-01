/* "My account" view: one place to see and manage everything the visitor has saved.
   It reads the page's own state (galleries, favourites, notes), so it works signed out too.
   account.js supplies window.GMAcct (sign-in state and actions) when accounts are switched on.
   Reached from the header "My account" button: setTab("acct") calls renderAcctPage(). */
(function () {
  "use strict";
  const host = document.getElementById("acct");
  if (!host) return;
  const P = () => window.GMPage;
  const A = () => window.GMAcct || null;
  const ACC = { ren: -1, copy: -1, favAll: false, dir: "all", dirRen: "", dirNew: false, sel: new Set() };
  const FAV_SHOW = 12;

  const css = document.createElement("style");
  css.textContent = `#acct{display:none;overflow-y:auto;flex-direction:column;background:radial-gradient(1200px 500px at 70% -10%,#2a2114 0,transparent 70%),var(--bg);min-height:0}body.showAcct #acct{display:flex}
.ap{width:100%;max-width:1100px;margin:0 auto;padding:34px max(3vw,18px) 48px;box-sizing:border-box;display:grid;gap:30px}
.ap h2{font:400 clamp(32px,4.6vw,52px)/1.05 Georgia,"Iowan Old Style",serif;margin:12px 0 10px;letter-spacing:-.01em}
.ap .lede{color:var(--mute);font-size:17px;line-height:1.55;max-width:60ch;margin:0}
.ap h3{font:400 clamp(22px,2.6vw,28px)/1.15 Georgia,"Iowan Old Style",serif;margin:0}
.ap .sh{display:flex;align-items:baseline;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:0 0 6px}.ap .sh p{margin:0;color:var(--mute);font-size:14px}
.ap .sub{margin:0 0 14px;color:var(--mute);font-size:14.5px;line-height:1.45;max-width:70ch}
.ap-stats{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.ap-stat{background:var(--bg2);border:1px solid var(--line);border-radius:12px;padding:14px 16px;display:grid;gap:2px;text-align:left;color:var(--ink);font:inherit;cursor:pointer}.ap-stat:hover{border-color:var(--gilt)}
.ap-stat b{font:400 32px/1 Georgia,serif;color:var(--gilt)}.ap-stat span{color:var(--mute);font-size:13.5px}
.ap-card{background:var(--bg2);border:1px solid var(--line);border-radius:14px;padding:18px 20px;display:grid;gap:10px}
.ap-card.gilt{border-color:var(--gilt);background:linear-gradient(180deg,#2a2418,#1c1813)}
.ap-card h4{margin:0;font-size:17px}.ap-card p{margin:0;color:var(--mute);font-size:14.5px;line-height:1.5}
.ap-id{display:flex;gap:14px;align-items:center;flex-wrap:wrap}.ap-av{width:46px;height:46px;border-radius:50%;background:var(--gilt);color:#1a140a;font:700 20px system-ui;display:grid;place-items:center;flex:none}
.ap-id b{display:block;font-size:16px;overflow-wrap:anywhere}.ap-id small{color:var(--mute);font-size:13.5px}
.ap-chip{display:inline-block;border:1px solid var(--gilt);color:var(--gilt);border-radius:999px;font-size:12px;font-weight:700;padding:2px 10px;letter-spacing:.04em}
.ap-btns{display:flex;gap:8px;flex-wrap:wrap}.ap .btn{min-height:42px;padding:0 16px;font-size:14.5px}.ap .btn.sm{min-height:38px;padding:0 13px;font-size:13.5px}
.ap .btn.warn{border-color:#a8505f;color:#f0a0ae}.ap .btn.warn:hover{background:#a8505f;color:#fff}.ap .btn.warn[data-sure]{background:#a8505f;color:#fff}
.ap-st{min-height:18px;font-size:13.5px;color:var(--gilt)}
.ap-gals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.ap-gal{background:#1a1610;border:1px solid #2f2819;border-radius:6px;overflow:hidden;display:grid;grid-template-rows:auto 1fr;position:relative}
.ap-gal.cur{border-color:var(--gilt)}
.ap-gal .gcimg{height:150px}
.ap-gal .ab{padding:14px 16px 16px;display:grid;gap:6px;align-content:start}
.ap-gal h4{font:400 21px/1.2 Georgia,"Iowan Old Style",serif;margin:0;overflow-wrap:anywhere}
.ap-gal small{color:var(--mute);font-size:13px}
.ap-gal .tag{position:absolute;top:10px;left:10px;z-index:2;font-size:11px;font-weight:700;padding:2px 9px;border-radius:999px;background:rgba(20,18,14,.88);color:var(--gilt);border:1px solid var(--gilt)}
.ap-gal .tag.loc{color:var(--mute);border-color:var(--line)}
.ap-gal input.rn{min-height:42px;border-radius:8px;border:1px solid var(--gilt);background:var(--bg);color:var(--ink);padding:0 10px;font:600 16px inherit;width:100%;box-sizing:border-box}
.cpf{display:grid;gap:8px;margin-top:6px}.cpf label{display:grid;gap:4px;font-size:13px;color:var(--mute)}.cpf input,.cpf textarea{border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);padding:8px 10px;font:inherit;font-size:15px;width:100%;box-sizing:border-box}.cpf input{min-height:42px}.cpf .sm{margin:0;font-size:13px;color:var(--mute)}
.ap-empty{border:1px dashed var(--line);border-radius:12px;padding:22px;text-align:center;color:var(--mute);font-size:14.5px;display:grid;gap:10px;justify-items:center}
.ap-favs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px}
.ap-fav{position:relative;display:grid;gap:6px;align-content:start}
.ap-fav .pic{display:block;padding:0;border:2px solid transparent;border-radius:6px;background:var(--bg2);height:150px;overflow:hidden;display:grid;place-items:center;cursor:pointer}.ap-fav .pic:hover{border-color:var(--gilt)}
.ap-fav img{max-width:100%;max-height:100%;object-fit:contain;display:block}
.ap-fav b{font-size:13.5px;line-height:1.25;font-weight:600}.ap-fav small{color:var(--mute);font-size:12.5px}
.ap-fav .heart{position:absolute;top:6px;right:6px;width:40px;height:40px;border-radius:50%;border:0;background:rgba(21,19,15,.88);color:#e8607a;font-size:19px;display:grid;place-items:center}.ap-fav .heart:hover{background:#e8607a;color:#fff}
.ap-seltools{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:0 0 14px;padding:10px 12px;background:var(--bg2);border:1px solid var(--line);border-radius:10px}.ap-seltools .cnt{color:var(--mute);font-size:14px;margin-right:auto}.ap-seltools .ask{flex:1 1 100%;color:var(--ink);font-size:14.5px}
.ap-fav.pick .pic{border-color:var(--gilt)}.ap-fav .chk{position:absolute;top:6px;left:6px;width:28px;height:28px;border-radius:50%;border:2px solid #fff;background:rgba(21,19,15,.7);color:transparent;display:grid;place-items:center;font-size:17px;font-weight:700;pointer-events:none}.ap-fav.pick .chk{background:var(--gilt);border-color:var(--gilt);color:#1a140a}
.ap-fav.pick .pic img{opacity:.75}
.ap-rows{display:grid;gap:8px}.ap-row{display:flex;gap:12px;align-items:center;background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:10px 12px;flex-wrap:wrap}.ap-row>div{flex:1;min-width:160px}.ap-row b{display:block;font-size:15px}.ap-row small{color:var(--mute);font-size:13px}
.ap-slots{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ap-ups{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px}.ap-up{display:grid;gap:6px;align-content:start}.ap-up .pic{height:150px;border-radius:6px;background:var(--bg2);border:2px solid transparent;display:grid;place-items:center;overflow:hidden;padding:0;cursor:pointer}.ap-up .pic:hover{border-color:var(--gilt)}.ap-up img{max-width:100%;max-height:100%;object-fit:contain}.ap-up .ap-btns .btn{flex:1 1 0;padding:0 6px}.ap-up b{font-size:13.5px;line-height:1.25}.ap-up small{color:var(--mute);font-size:12.5px}
.ap-sent details{flex:1 1 100%;color:var(--mute);font-size:14px}.ap-sent summary{cursor:pointer;color:var(--gilt);font-size:13.5px;min-height:28px}.ap-sent dl{margin:6px 0 0;display:grid;grid-template-columns:auto 1fr;gap:4px 12px}.ap-sent dt{color:var(--mute)}.ap-sent dd{margin:0;color:var(--ink);overflow-wrap:anywhere}
.ap-slot{align-content:start;border:1px dashed var(--line);border-radius:14px;padding:18px 20px;display:grid;gap:8px;background:rgba(30,27,22,.6)}.ap-slot .ap-chip{justify-self:start;color:var(--mute);border-color:var(--line)}
.ap-slot h4{margin:0;font-size:17px}.ap-slot p{margin:0;color:var(--mute);font-size:14.5px;line-height:1.5}
.ap-fx{display:grid;grid-template-columns:200px minmax(0,1fr);gap:18px;align-items:start}
.ap-tree{display:grid;gap:4px;background:var(--bg2);border:1px solid var(--line);border-radius:12px;padding:8px}
.ap-dir{display:flex;align-items:center;gap:8px;width:100%;min-height:42px;padding:0 10px;border:1px solid transparent;border-radius:8px;background:transparent;color:var(--ink);font:inherit;font-size:14.5px;text-align:left;cursor:pointer}.ap-dir:hover{background:rgba(255,255,255,.05)}.ap-dir.on{border-color:var(--gilt);background:rgba(212,175,87,.1)}.ap-dir.over{border-color:var(--gilt);background:rgba(212,175,87,.25)}.ap-dir span{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.ap-dir small{color:var(--mute);font-size:12.5px}
.ap-fx input.rn{min-height:42px;border-radius:8px;border:1px solid var(--gilt);background:var(--bg);color:var(--ink);padding:0 10px;font:inherit;font-size:15px;width:100%;box-sizing:border-box}
.ap-fbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 12px}.ap-fbar b{font-size:16px;margin-right:auto}
.ap-fav select{min-height:36px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;font-size:13px;width:100%}.ap-fav[draggable=true]{cursor:grab}
.ap-fav .ck{position:absolute;top:6px;left:6px;z-index:2;width:34px;height:34px;border-radius:8px;background:rgba(21,19,15,.88);display:grid;place-items:center;cursor:pointer;margin:0}.ap-fav .ck input{width:20px;height:20px;margin:0;accent-color:var(--gilt);cursor:pointer}.ap-fav.sel .pic{border-color:var(--gilt)}
.ap-sel{position:sticky;top:0;z-index:3;display:flex;gap:8px;flex-wrap:wrap;align-items:center;background:#241f16;border:1px solid var(--gilt);border-radius:10px;padding:8px 12px;margin:0 0 12px}.ap-sel b{margin-right:auto;font-size:14.5px}.ap-sel select{min-height:38px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;font-size:14px}.ap-sel .ask{flex:1 1 100%;font-size:14.5px}
@media(max-width:700px){.ap-fx{grid-template-columns:1fr}.ap-tree{grid-auto-flow:column;grid-auto-columns:max-content;overflow-x:auto}.ap-dir{width:auto}}
@media(max-width:1000px){.ap-gals{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:1000px){.ap-stats{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:700px){.ap{padding-top:22px;gap:26px}.ap-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.ap-stats .ap-stat:last-child:nth-child(odd){grid-column:1/-1}.ap-ups{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.ap-gals{grid-template-columns:1fr}.ap-slots{grid-template-columns:1fr}.ap-favs{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.ap .lede{font-size:16px}.ap-btns .btn{flex:1 1 auto}}`;
  document.head.appendChild(css);

  const esc = (s) => P().esc(s), th = (id) => P().th(id), thSp = (id) => P().thSp(id);
  const isEmptyG = (g) => P().isEmptyG(g), gname = (g, i) => P().gname(g, i);
  const D = () => { const p = P(); return { BY: p.BY(), GALS: p.GALS(), AI: p.AI(), STARTERS: p.STARTERS(), FAVS: p.FAVS(), FAVG: p.FAVG(), STUDIO: p.STUDIO() }; };
  const plural = (n, w) => n + " " + w + (n === 1 ? "" : "s");

  /* ---------- sections ---------- */
  function identityHTML() {
    const a = A();
    if (!a) return `<div class="ap-card"><h4>Saved in this browser</h4><p>Accounts are not switched on for this copy of the site. Everything below is kept in this browser only.</p></div>`;
    if (!a.ready) return `<div class="ap-card"><p role="status">Checking your sign-in…</p></div>`;
    const u = a.user;
    if (!u) return `<div class="ap-card gilt"><h4>Sign in to keep all of this safe</h4>
<p>What you see below is saved in this browser only. An account keeps your galleries, favourites and note edits on every device. The site works fully without one.</p>
<div class="ap-btns"><button class="btn main" type="button" data-ap="signin">Sign in or create an account</button></div></div>`;
    const prov = (u.app_metadata && u.app_metadata.provider) || "";
    const how = prov === "google" ? "Signed in with Google" : prov === "email" ? "Signed in with an email link" : "Signed in";
    const mail = u.email || "Signed in";
    return `<div class="ap-card"><div class="ap-id"><span class="ap-av" aria-hidden="true">${esc(mail.charAt(0).toUpperCase())}</span><div style="flex:1;min-width:200px"><b>${esc(mail)}</b><small>${how}</small></div><span class="ap-chip">${a.plan === "supporter" ? "MEMBER" : "FREE ACCOUNT"}</span></div>
<div class="ap-st" id="acctSt" role="status">${esc(a.status)}</div>
<div class="ap-btns"><button class="btn main sm" type="button" data-ap="sync">Sync now</button><button class="btn sm" type="button" data-ap="download">Download my data</button></div></div>`;
  }

  function galleryCards() {
    const { BY, GALS, AI } = D();
    const a = A(), signed = !!(a && a.user), lim = a ? a.limit : 0;
    const rows = [];
    GALS.forEach((g, i) => { if (g && !isEmptyG(g)) rows.push([g, i]); });
    if (!rows.length) return `<div class="ap-empty"><span>You have not made a gallery yet.</span><button class="btn main" type="button" data-ap="new">Design a gallery</button></div>`;
    return `<div class="ap-gals">` + rows.map(([g, i], n) => {
      const ids = [...new Set(g.rooms.flatMap((r) => (r && r.items) || []))].filter((id) => BY[id]);
      const k = Math.floor(ids.length / 3), pick = ids.length >= 3 ? [ids[0], ids[k], ids[2 * k]] : [ids[0], ids[1], ids[2]];
      const mosaic = pick.map((id) => (id ? thSp(id) : "<span></span>")).join("");
      const rooms = g.rooms.filter(Boolean).length;
      const local = signed && lim && n >= lim;
      const tag = i === AI ? `<span class="tag">Open in designer</span>` : local ? `<span class="tag loc">This browser only</span>` : "";
      const title = ACC.ren === i
        ? `<input class="rn" id="apRn" data-i="${i}" value="${esc(g.title || "")}" maxlength="80" aria-label="Gallery name" placeholder="Name this gallery">`
        : `<h4>${esc(gname(g, i))}</h4>`;
      const copyForm = ACC.copy === i ? `<div class="cpf"><p class="sm">A new copy with the same title. Change who it is for and the dedication, then share the copy.</p>
<label>For<input id="cpFor" maxlength="80" placeholder="Who is it for?"></label><label>From<input id="cpFrom" maxlength="80" value="${esc(g.fromN || "")}"></label>
<label>Dedication<textarea id="cpDed" maxlength="200" rows="3" placeholder="Your message"></textarea></label>
<div class="ap-btns"><button class="btn main sm" type="button" data-ap="cpmake" data-i="${i}">Make copy</button><button class="btn sm" type="button" data-ap="cpcancel">Cancel</button></div></div>` : "";
      const btns = ACC.copy === i ? "" : ACC.ren === i
        ? `<button class="btn main sm" type="button" data-ap="rensave" data-i="${i}">Save name</button><button class="btn sm" type="button" data-ap="rencancel">Cancel</button>`
        : `<button class="btn main sm" type="button" data-ap="gopen" data-i="${i}">Open</button><button class="btn sm" type="button" data-ap="gwalk" data-i="${i}">Walk through</button><button class="btn sm" type="button" data-ap="gshare" data-i="${i}">Share link</button><button class="btn sm" type="button" data-ap="gcopy" data-i="${i}">Copy for someone</button><button class="btn sm" type="button" data-ap="ren" data-i="${i}">Rename</button><button class="btn sm warn" type="button" data-ap="gdel" data-i="${i}">Delete</button>`;
      return `<article class="ap-gal${i === AI ? " cur" : ""}">${tag}<div class="gcimg">${mosaic}</div><div class="ab">${title}<small>${plural(rooms, "room")} · ${plural(ids.length, "painting")}</small><div class="ap-btns" style="margin-top:6px">${btns}</div>${copyForm}</div></article>`;
    }).join("") + `</div>`;
  }

  /* ---- favourite folders (kept in localStorage "gm-favdirs"; account.js syncs them) ---- */
  const FA = () => window.GMSync;
  const readDirs = () => window.GMFolders.read();
  const saveDirs = (d) => window.GMFolders.save(d);
  const dirLimit = () => window.GMFolders.limit();
  const dirList = (dirs) => Object.keys(dirs).sort((x, y) => dirs[x].o - dirs[y].o || (x < y ? -1 : 1));

  function favCard(id, dirs, order) {
    const { BY } = D(), r = BY[id], cur = order.find((k) => dirs[k].ids.includes(id)) || "";
    const opts = `<option value=""${cur ? "" : " selected"}>Unsorted</option>` + order.map((k) => `<option value="${esc(k)}"${k === cur ? " selected" : ""}>${esc(dirs[k].name)}</option>`).join("");
    return `<div class="ap-fav${ACC.sel.has(id) ? " sel" : ""}" draggable="true" data-fid="${esc(id)}"><label class="ck" title="Select"><input type="checkbox" data-sel="${esc(id)}"${ACC.sel.has(id) ? " checked" : ""} aria-label="Select ${esc(r.t)}"></label><button class="pic" type="button" data-ap="fopen" data-id="${esc(id)}" aria-label="Open ${esc(r.t)}"><img src="${th(id)}" alt="" loading="lazy" decoding="async" draggable="false"></button><button class="heart" type="button" data-ap="funfav" data-id="${esc(id)}" aria-label="Remove ${esc(r.t)} from favourites" title="Remove from favourites">♥</button><b>${esc(r.t)}</b><small>${esc(r.a || "Unknown artist")}</small>${order.length ? `<select data-mv="${esc(id)}" aria-label="Move ${esc(r.t)} to a folder">${opts}</select>` : ""}</div>`;
  }

  function favsHTML(ids) {
    if (!ids.length) return `<div class="ap-empty"><span>No favourite paintings yet. Press the heart on any painting to keep it here.</span><button class="btn" type="button" data-ap="browse">Browse artworks</button></div>`;
    const dirs = readDirs(), order = dirList(dirs), lim = dirLimit(), have = new Set(ids);
    const filed = new Set(); order.forEach((k) => dirs[k].ids.forEach((x) => have.has(x) && filed.add(x)));
    if (ACC.dir !== "all" && ACC.dir !== "un" && !dirs[ACC.dir]) ACC.dir = "all";
    const view = ACC.dir === "all" ? ids : ACC.dir === "un" ? ids.filter((x) => !filed.has(x)) : ids.filter((x) => dirs[ACC.dir].ids.includes(x));
    const cnt = (k) => dirs[k].ids.filter((x) => have.has(x)).length;
    const row = (key, label, n, ico) => `<button class="ap-dir${ACC.dir === key ? " on" : ""}" type="button" data-ap="dirgo" data-k="${esc(key)}" data-drop="${key === "all" ? "" : esc(key)}"><span>${ico} ${esc(label)}</span><small>${n}</small></button>`;
    let tree = row("all", "All favourites", ids.length, "★") + row("un", "Unsorted", ids.length - filed.size, "▫");
    order.forEach((k) => { tree += ACC.dirRen === k ? `<input class="rn" id="apDirRn" data-k="${esc(k)}" value="${esc(dirs[k].name)}" maxlength="40" aria-label="Folder name">` : row(k, dirs[k].name, cnt(k), "📁"); });
    if (ACC.dirNew) tree += `<input class="rn" id="apDirNew" maxlength="40" placeholder="Folder name" aria-label="New folder name">`;
    const limTxt = lim === Infinity ? plural(order.length, "folder") : order.length + " of " + lim + " folders";
    const canAdd = order.length < lim, a = A();
    const note = !canAdd ? `<p class="sub">${a && a.user && a.plan === "supporter" ? "" : "Free accounts can have " + lim + " folders. Members get unlimited folders."}</p>` : "";
    let bar = "";
    if (dirs[ACC.dir]) bar = `<div class="ap-fbar"><b>📁 ${esc(dirs[ACC.dir].name)}</b><button class="btn sm" type="button" data-ap="dirren" data-k="${esc(ACC.dir)}">Rename</button><button class="btn sm warn" type="button" data-ap="dirdel" data-k="${esc(ACC.dir)}">Delete folder</button></div>`;
    const shown = ACC.favAll ? view : view.slice(0, FAV_SHOW);
    ACC.sel.forEach((x) => { if (!have.has(x)) ACC.sel.delete(x); });
    const nSel = ACC.sel.size, allOn = shown.length && shown.every((x) => ACC.sel.has(x));
    const mvOpts = `<option value="">Move to…</option><option value="-">Unsorted</option>` + order.map((k) => `<option value="${esc(k)}">📁 ${esc(dirs[k].name)}</option>`).join("");
    const selBar = nSel ? `<div class="ap-sel" role="group" aria-label="Selected paintings"><b>${nSel} selected</b><select data-mvsel aria-label="Move selected paintings to a folder">${mvOpts}</select><button class="btn sm" type="button" data-ap="selall">${allOn ? "Unselect shown" : "Select all shown"}</button><button class="btn sm" type="button" data-ap="selclear">Clear</button>${ACC.rmAsk ? `<span class="ask">Remove ${plural(nSel, "painting")} from your favourites? They stay in the library.</span><button class="btn warn sm" type="button" data-ap="selgo">Yes, remove ${nSel}</button><button class="btn sm" type="button" data-ap="selno">Cancel</button>` : `<button class="btn warn sm" type="button" data-ap="selrm">Remove selected (${nSel})</button>`}</div>`
      : (view.length > 1 ? `<div class="ap-btns" style="margin:0 0 10px"><button class="btn sm" type="button" data-ap="selall">Select all shown</button></div>` : "");
    const grid = !view.length ? `<div class="ap-empty"><span>${dirs[ACC.dir] ? "This folder is empty. Drag a painting onto it, or use “Move to” under a painting." : "Nothing here."}</span></div>`
      : `<div class="ap-favs">` + shown.map((id) => favCard(id, dirs, order)).join("") + `</div>` + (view.length > FAV_SHOW ? `<div class="ap-btns" style="margin-top:14px"><button class="btn" type="button" data-ap="favmore">${ACC.favAll ? "Show fewer" : "Show all " + view.length}</button></div>` : "");
    return `<div class="ap-fx"><div><div class="ap-tree" role="group" aria-label="Favourite folders">${tree}</div>
<div class="ap-btns" style="margin-top:10px"><button class="btn sm" type="button" data-ap="dirnew"${canAdd ? "" : " disabled"}>＋ New folder</button></div><p class="sub" style="margin:8px 0 0">${limTxt}</p>${note}</div><div>${bar}${selBar}${grid}</div></div>`;
  }

  function favGalsHTML() {
    const { FAVG, STARTERS, GALS } = D();
    const keys = [...FAVG];
    if (!keys.length) return `<div class="ap-empty"><span>No favourite galleries yet. Press “♡ Gallery” while you walk through one.</span><button class="btn" type="button" data-ap="visit">Visit galleries</button></div>`;
    return `<div class="ap-rows">` + keys.map((k) => {
      const si = STARTERS.findIndex((s) => s.title === k), mi = GALS.findIndex((g) => g && g.title === k);
      const sub = si >= 0 ? plural(STARTERS[si].rooms.length, "room") + " · " + (STARTERS[si].cat || "Gallery") : mi >= 0 ? "One of your own galleries" : "No longer in the list";
      const open = si >= 0 ? `<button class="btn sm main" type="button" data-ap="fgopen" data-k="${esc(k)}">Step inside</button>` : mi >= 0 ? `<button class="btn sm main" type="button" data-ap="fgopen" data-k="${esc(k)}">Open</button>` : "";
      return `<div class="ap-row"><div><b>♥ ${esc(k || "Untitled gallery")}</b><small>${esc(sub)}</small></div>${open}<button class="btn sm" type="button" data-ap="fgun" data-k="${esc(k)}" aria-label="Remove ${esc(k)} from favourite galleries">Remove</button></div>`;
    }).join("") + `</div>`;
  }

  function notesHTML(ids) {
    const { BY, STUDIO } = D();
    if (!ids.length) return `<div class="ap-empty"><span>No notes yet. Open any painting and press “✎ Studio” to write your own introduction and hotspots.</span><button class="btn" type="button" data-ap="browse">Browse artworks</button></div>`;
    return `<div class="ap-rows">` + ids.map((id) => `<div class="ap-row"><div><b>${esc(P().vname(id))}</b><small>${esc(BY[id.split("~")[0]].a || "")} · edited ${esc(new Date(STUDIO[id].t).toLocaleDateString())} · ${plural(STUDIO[id].spots.length, "hotspot")}</small></div><button class="btn sm main" type="button" data-ap="nopen" data-id="${esc(id)}">Open</button><button class="btn sm warn" type="button" data-ap="ndel" data-id="${esc(id)}">Delete</button></div>`).join("") + `</div>`;
  }

  function uploadsHTML() {
    const ups = P().uploads(), max = P().myMax;
    const add = `<button class="btn main" type="button" data-ap="upadd">＋ Add to this device only</button>`;
    if (!ups.length) return `<div class="ap-empty"><span>Nothing kept on this device yet.</span>${add}</div>`;
    return `<div class="ap-ups">` + ups.map((r) => `<div class="ap-up"><button class="pic" type="button" data-ap="upedit" data-id="${esc(r.id)}" aria-label="Edit details of ${esc(r.t)}"><img src="${th(r.id)}" alt="" loading="lazy" decoding="async"></button><b>${esc(r.t)}</b><small>${esc(r.a || "")}</small><div class="ap-btns"><button class="btn sm" type="button" data-ap="upedit" data-id="${esc(r.id)}">Details</button><button class="btn sm warn" type="button" data-ap="updel" data-id="${esc(r.id)}">Remove</button></div></div>`).join("") + `</div><div class="ap-btns" style="margin-top:14px">${add}<span class="sub" style="margin:0;align-self:center">${ups.length} of ${max}</span></div>`;
  }

  function sentHTML() {
    const list = P().sent();
    if (!list.length) return `<div class="ap-empty"><span>Nothing sent yet. When you press Share on a gallery, a record of who it is for and its dedication appears here.</span><button class="btn" type="button" data-ap="new">Design a gallery</button></div>`;
    return `<div class="ap-rows ap-sent">` + list.map((x, i) => {
      const to = x.to ? "To " + x.to : "No recipient named";
      const rows = [["Gallery", x.title || "Untitled gallery"], ["For", x.to || "Not named"], ["From", x.from || "Not named"], ["Dedication", x.ded || "None"], ["Paintings", String(x.n || 0)], ["Link made", new Date(x.t).toLocaleString()]];
      return `<div class="ap-row"><div><b>${esc(to)}</b><small>${esc(x.title || "Untitled gallery")} · ${esc(new Date(x.t).toLocaleDateString())}</small></div><button class="btn sm main" type="button" data-ap="sopen" data-i="${i}">Open</button><button class="btn sm" type="button" data-ap="scopy" data-i="${i}">Copy link</button><button class="btn sm warn" type="button" data-ap="sdel" data-i="${i}">Remove</button>
<details><summary>Details and dedication</summary><dl>${rows.map(([a, b]) => `<dt>${a}</dt><dd>${esc(b)}</dd>`).join("")}</dl></details></div>`;
    }).join("") + `</div>`;
  }

  function safeHTML() {
    const a = A(), p = P(); if (!p || !p.safe) return "";
    const sf = p.safe(), u = a && a.user, mine = u && sf.owner === u.id;
    let body, btn = "";
    if (sf.owner && mine) { body = "Safe search is <b>locked on</b> by this account, on every device you sign in to. Nobody can switch it off in Browse. Signed-out visitors using a device you locked stay locked too."; btn = `<button class="btn" type="button" data-ap="safeoff">Unlock safe search</button>`; }
    else if (sf.owner) body = "Safe search is <b>locked on</b> on this device. Only the account that locked it can unlock it: sign in as that account.";
    else if (!u) body = "Safe search hides nude and explicit works in Browse, the designer and visited galleries. Sign in to lock it on, for example for pupils on a shared computer.";
    else { body = "Lock safe search on for this account. Once locked, it stays on whenever you are signed in, on this device even after you sign out, and cannot be switched off from the Browse page. Handy for a teacher setting up a classroom computer."; btn = `<button class="btn" type="button" data-ap="safeon">Lock safe search on</button>`; }
    return `<section aria-labelledby="apSf"><div class="sh"><h3 id="apSf">Safe search</h3></div><div class="ap-card"><p>${body}</p><p style="font-size:13px">It hides about 2% of the library: nudity (including classical and religious scenes) and anything tagged erotic. It does not filter violence.</p>${btn ? `<div class="ap-btns">${btn}</div>` : ""}${!sf.owner && !u ? `<div class="ap-btns"><button class="btn" type="button" data-ap="signin">Sign in</button></div>` : ""}</div></section>`;
  }

  function backupHTML() {
    return `<section aria-labelledby="apBk"><div class="sh"><h3 id="apBk">Backup and restore</h3></div><div class="ap-card"><p>Keep a copy of your favourites, notes and hotspots, or move them to another device. Export saves a file; Import adds one back.</p><div class="ap-btns"><button class="btn" type="button" data-ap="backup">⚙ Backup and restore…</button></div></div></section>`;
  }

  function dangerHTML() {
    const a = A(); if (!a || !a.user) return "";
    return `<section aria-labelledby="apDz"><div class="sh"><h3 id="apDz">Sign out and account</h3></div>
<div class="ap-card"><p>Signing out keeps your galleries in this browser. Deleting your account removes everything stored on our servers; copies in this browser stay until you clear them.</p>
<div class="ap-btns"><button class="btn" type="button" data-ap="out">Sign out</button><button class="btn" type="button" data-ap="outclear">Sign out and clear this device</button><button class="btn warn" type="button" data-ap="delacct">Delete my account</button></div></div></section>`;
  }

  /* places kept clean for membership and uploads; other code can fill them via window.GM_ACCT_SLOTS.membership(el) / .uploads(el) */
  function slotsHTML() {
    return `<section aria-labelledby="apSl"><div class="sh"><h3 id="apSl">Membership</h3></div><div class="ap-slots">
<div class="ap-slot" id="apSlotMember" data-slot="membership"><span class="ap-chip">COMING SOON</span><h4>Your plan</h4><p>Your plan and gallery allowance will be shown here, along with members-only extras such as a bespoke link for a gallery (for example makeyourown.gallery/your-name).</p></div></div></section>`;
  }

  /* ---------- render ---------- */
  window.renderAcctPage = function renderAcctPage() {
    if (!P()) return;
    const { BY, GALS, FAVS, FAVG, STUDIO } = D();
    const keep = host.scrollTop;
    const favIds = [...FAVS].filter((id) => BY[id]).reverse();
    const noteIds = Object.keys(STUDIO).filter((id) => BY[id.split("~")[0]]).sort((x, y) => STUDIO[y].t - STUDIO[x].t);
    const gals = GALS.filter((g) => g && !isEmptyG(g)).length, fg = [...FAVG].length, sentN = P().sent().length;
    const a = A(), lim = a && a.user ? ` of ${a.limit} saved to your account` : "";
    host.innerHTML = `<div class="ap">
<div><span class="vk">makeyourown.gallery</span><h2>My account</h2><p class="lede">Your galleries, favourite paintings and notes in one place.</p></div>
<section aria-label="Sign-in details">${identityHTML()}</section>
<div class="ap-stats" role="group" aria-label="Summary">
<button class="ap-stat" type="button" data-jump="apGal"><b>${gals}</b><span>${gals === 1 ? "gallery" : "galleries"}</span></button>
<button class="ap-stat" type="button" data-jump="apFav"><b>${favIds.length}</b><span>favourite paintings</span></button>
<button class="ap-stat" type="button" data-jump="apFg"><b>${fg}</b><span>favourite galleries</span></button>
<button class="ap-stat" type="button" data-jump="apSent"><b>${sentN}</b><span>sent</span></button>
<button class="ap-stat" type="button" data-jump="apNotes"><b>${noteIds.length}</b><span>${noteIds.length === 1 ? "note" : "notes"}</span></button></div>
<div class="ap-btns" role="group" aria-label="Show in Browse"><span class="sub" style="align-self:center;margin:0">Show in Browse:</span><button class="btn sm" type="button" data-ap="col" data-v="fav">♥ My favourites</button><button class="btn sm" type="button" data-ap="col" data-v="up">⬆ My uploads</button><button class="btn sm" type="button" data-ap="col" data-v="notes">✎ Works with my notes</button><button class="btn sm" type="button" data-ap="col" data-v="gal">In the gallery I am designing</button></div>
<section id="apGal" aria-labelledby="apGalT"><div class="sh"><h3 id="apGalT">My galleries</h3><p>${gals} ${gals === 1 ? "gallery" : "galleries"}${lim}</p></div>
<p class="sub">Open one in the designer, walk through it, rename it or delete it.</p>${galleryCards()}
${gals ? `<div class="ap-btns" style="margin-top:14px"><button class="btn" type="button" data-ap="new">＋ New gallery</button></div>` : ""}</section>
<section id="apFav" aria-labelledby="apFavT"><div class="sh"><h3 id="apFavT">Favourite paintings</h3><p>${favIds.length}${favIds.length && !ACC.sel ? ` <button class="btn sm" type="button" data-ap="selmode" style="margin-left:10px">Select</button>` : ""}</p></div>${favsHTML(favIds)}</section>
<section id="apSent" aria-labelledby="apSentT"><div class="sh"><h3 id="apSentT">Galleries I have sent</h3><p>${sentN}</p></div><p class="sub">A private record of each gallery you made a share link for: who it was for, who it was from and the dedication. It is kept in this browser only.</p>${sentHTML()}</section>
<section id="apFg" aria-labelledby="apFgT"><div class="sh"><h3 id="apFgT">Favourite galleries</h3><p>${fg}</p></div>${favGalsHTML()}</section>
<section id="apUp" aria-labelledby="apUpT"><div class="sh"><h3 id="apUpT">My uploads</h3></div><div id="apSlotUploads" data-slot="uploads"></div></section>
<section id="apNotes" aria-labelledby="apNT"><div class="sh"><h3 id="apNT">My notes</h3><p>${noteIds.length}</p></div><p class="sub">Introductions and hotspots you have written or changed.</p>${notesHTML(noteIds)}</section>
${backupHTML()}${slotsHTML()}${safeHTML()}${dangerHTML()}</div>`;
    host.scrollTop = keep;
    const S = window.GM_ACCT_SLOTS || {};
    try { if (S.membership) S.membership(document.getElementById("apSlotMember"), a); if (S.uploads) S.uploads(document.getElementById("apSlotUploads"), a); } catch (e) { console.warn(e); }
    const rn = document.getElementById("apRn") || document.getElementById("apDirNew") || document.getElementById("apDirRn"); if (rn) { rn.focus(); rn.select(); }
  };

  /* ---------- actions ---------- */
  const sure = (b, label) => { if (b.dataset.sure) return true; b.dataset.sure = 1; const was = b.textContent; b.textContent = label || "Sure?"; setTimeout(() => { if (b.isConnected) { delete b.dataset.sure; b.textContent = was; } }, 3000); return false; };
  const saveRename = (i) => {
    const el = document.getElementById("apRn"), v = el ? el.value.trim() : "";
    P().renameGallery(i, v); P().toast(v ? "Renamed" : "Name cleared");
    ACC.ren = -1; renderAcctPage();
  };

  const mkDir = () => {
    const el = document.getElementById("apDirNew"); if (!el || !ACC.dirNew) return;
    const name = el.value.trim(); ACC.dirNew = false;
    if (name) {
      const id = "f" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), d = FA().addFolder(readDirs(), name, dirLimit() === Infinity ? "supporter" : "free", Date.now(), id);
      if (d) { saveDirs(d); ACC.dir = id; ACC.favAll = false; } else P().toast("Free accounts can have " + dirLimit() + " folders");
    }
    renderAcctPage();
  };
  const renDir = () => {
    const el = document.getElementById("apDirRn"); if (!el || !ACC.dirRen) return;
    const d = readDirs(), v = el.value.trim();
    if (v && d[el.dataset.k]) { d[el.dataset.k].name = v.slice(0, 40); saveDirs(d); }
    ACC.dirRen = ""; renderAcctPage();
  };
  host.addEventListener("keydown", (e) => {
    if (e.target.id === "apDirNew") { if (e.key === "Enter") { e.preventDefault(); mkDir(); } else if (e.key === "Escape") { ACC.dirNew = false; renderAcctPage(); } return; }
    if (e.target.id === "apDirRn") { if (e.key === "Enter") { e.preventDefault(); renDir(); } else if (e.key === "Escape") { ACC.dirRen = ""; renderAcctPage(); } return; }
    if (e.target.id !== "apRn") return;
    if (e.key === "Enter") { e.preventDefault(); saveRename(+e.target.dataset.i); }
    else if (e.key === "Escape") { ACC.ren = -1; renderAcctPage(); }
  });

  host.addEventListener("focusout", (e) => { if (e.target.id === "apDirNew") mkDir(); else if (e.target.id === "apDirRn") renDir(); });
  host.addEventListener("change", (e) => {
    if (e.target.dataset && e.target.dataset.sel) { const x = e.target.dataset.sel; if (e.target.checked) ACC.sel.add(x); else ACC.sel.delete(x); renderAcctPage(); return; }
    if (e.target.dataset && "mvsel" in e.target.dataset) {
      const v = e.target.value; if (!v) return;
      const n = ACC.sel.size, dest = v === "-" ? "" : v;
      window.GMFolders.move([...ACC.sel], dest); ACC.sel.clear();
      P().toast(n + (n === 1 ? " painting" : " paintings") + (dest ? " moved to " + (readDirs()[dest] || {}).name : " moved to Unsorted")); renderAcctPage(); return;
    }
    const id = e.target.dataset && e.target.dataset.mv; if (!id) return;
    saveDirs(FA().moveToFolder(readDirs(), id, e.target.value || null)); renderAcctPage();
  });
  /* drag a painting onto a folder (like moving a file in Explorer) */
  let dragId = "";
  host.addEventListener("dragstart", (e) => { const c = e.target.closest && e.target.closest("[data-fid]"); if (!c) return; dragId = c.dataset.fid; try { e.dataTransfer.setData("text/plain", dragId); e.dataTransfer.effectAllowed = "move"; } catch (x) {} });
  host.addEventListener("dragover", (e) => { const t = dragId && e.target.closest("[data-drop]"); if (!t) return; e.preventDefault(); host.querySelectorAll(".ap-dir.over").forEach((n) => n !== t && n.classList.remove("over")); t.classList.add("over"); });
  host.addEventListener("dragend", () => { dragId = ""; host.querySelectorAll(".ap-dir.over").forEach((n) => n.classList.remove("over")); });
  host.addEventListener("drop", (e) => {
    const t = dragId && e.target.closest("[data-drop]"); if (!t) return; e.preventDefault();
    const dest = t.dataset.drop, id = dragId; dragId = "";
    window.GMFolders.move(ACC.sel.has(id) ? [...ACC.sel] : [id], dest === "un" ? "" : dest || ""); if (ACC.sel.has(id)) ACC.sel.clear(); renderAcctPage();
  });
  host.addEventListener("click", (e) => {
    const j = e.target.closest("[data-jump]");
    if (j) { const t = document.getElementById(j.dataset.jump); if (t) t.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    const b = e.target.closest("[data-ap]"); if (!b) return;
    const a = A(), p = P(), i = +b.dataset.i, id = b.dataset.id, k = b.dataset.k;
    switch (b.dataset.ap) {
      case "signin": a && a.openSignIn(); break;
      case "sync": a.syncNow(); break;
      case "download": a.downloadData(); break;
      case "out": a.signOut(false); break;
      case "outclear": if (sure(b, "Sure? This clears this device")) a.signOut(true); break;
      case "delacct": if (sure(b, "Sure? This cannot be undone")) a.deleteAccount(true).then(() => renderAcctPage()); break;
      case "new": p.newGallery(); break;
      case "gopen": p.openGallery(i); break;
      case "gwalk": p.walkGallery(i); break;
      case "gshare": p.shareGallery(i); break;
      case "gcopy": ACC.copy = i; ACC.ren = -1; renderAcctPage(); { const f = document.getElementById("cpFor"); if (f) f.focus(); } break;
      case "cpcancel": ACC.copy = -1; renderAcctPage(); break;
      case "cpmake": { const v = (id) => (document.getElementById(id) || {}).value || ""; if (p.copyGallery(i, { forN: v("cpFor").trim(), fromN: v("cpFrom").trim(), ded: v("cpDed").trim() })) { ACC.copy = -1; renderAcctPage(); } break; }
      case "ren": ACC.ren = i; renderAcctPage(); break;
      case "rensave": saveRename(i); break;
      case "rencancel": ACC.ren = -1; renderAcctPage(); break;
      case "gdel": if (sure(b)) { p.deleteGallery(i); p.toast("Gallery deleted"); renderAcctPage(); } break;
      case "fopen": p.openPainting(id); break;
      case "nopen": p.openNote(id); break;
      case "funfav": ACC.sel.delete(id); p.unfavPainting(id); saveDirs(FA().dropFavourite(readDirs(), id)); renderAcctPage(); break;
      case "selall": { const box = [...host.querySelectorAll("[data-sel]")].map((x) => x.dataset.sel), all = box.length && box.every((x) => ACC.sel.has(x)); box.forEach((x) => (all ? ACC.sel.delete(x) : ACC.sel.add(x))); renderAcctPage(); break; }
      case "selclear": ACC.sel.clear(); ACC.rmAsk = false; renderAcctPage(); break;
      case "selrm": if (ACC.sel.size) { ACC.rmAsk = true; renderAcctPage(); } break;
      case "selno": ACC.rmAsk = false; renderAcctPage(); break;
      case "selgo": { const dirs = readDirs(), ids = [...ACC.sel]; let d = dirs; ids.forEach((x) => { p.unfavPainting(x); d = FA().dropFavourite(d, x); }); saveDirs(d); ACC.sel.clear(); ACC.rmAsk = false; renderAcctPage(); p.toast(ids.length === 1 ? "Removed 1 painting from your favourites" : "Removed " + ids.length + " paintings from your favourites"); break; }
      case "dirgo": ACC.dir = k; ACC.favAll = false; ACC.dirRen = ""; renderAcctPage(); break;
      case "dirnew": ACC.dirNew = true; renderAcctPage(); break;
      case "dirren": ACC.dirRen = k; renderAcctPage(); break;
      case "dirdel": if (sure(b, "Sure? Paintings stay in favourites")) { const d = readDirs(); delete d[k]; saveDirs(d); ACC.dir = "all"; p.toast("Folder deleted"); renderAcctPage(); } break;
      case "favmore": ACC.favAll = !ACC.favAll; renderAcctPage(); break;
      case "fgopen": {
        const si = p.STARTERS().findIndex((s) => s.title === k);
        if (si >= 0) p.openStarter(si); else { const mi = p.GALS().findIndex((g) => g && g.title === k); if (mi >= 0) p.openOwnWalk(mi); }
        break; }
      case "fgun": p.unfavGallery(k); renderAcctPage(); break;
      case "ndel": if (sure(b)) { p.deleteNote(id); renderAcctPage(); } break;
      case "upadd": p.addUpload(); break;
      case "upedit": p.editUpload(id); break;
      case "updel": if (sure(b)) p.removeUpload(id); break;
      case "sopen": p.sentOpen(p.sent()[i].code); break;
      case "scopy": { const l = p.sentLink(p.sent()[i].code); (navigator.clipboard ? navigator.clipboard.writeText(l) : Promise.reject()).then(() => p.toast("Link copied"), () => p.toast("Could not copy the link")); break; }
      case "sdel": p.sentRemove(i); renderAcctPage(); break;
      case "safeon": case "safeoff": { const on = b.dataset.ap === "safeon"; b.disabled = true; a.setSafeLock(on).then((err) => { if (err) { p.toast("Could not change the lock: " + err); b.disabled = false; return; } p.setSafeLock(on ? a.user.id : null); p.toast(on ? "Safe search is locked on" : "Safe search is unlocked"); renderAcctPage(); }); break; }
      case "backup": if (p.openBackup) p.openBackup(); break;
      case "browse": p.setTab("lib"); break;
      case "col": p.showCollection(b.dataset.v); break;
      case "visit": p.setTab("visit"); break;
    }
  });

  /* come back here after a sync reload, or from the #account link */
  let back = false;
  try { back = sessionStorage.getItem("gm-acct-view") === "1"; sessionStorage.removeItem("gm-acct-view"); } catch (e) {}
  if (back || location.hash === "#account") {
    let n = 0;
    const t = setInterval(() => {
      if (++n > 130) { clearInterval(t); return; }
      if (P() && P().ready()) { clearInterval(t); P().setTab("acct"); }
    }, 150);
  }
})();
