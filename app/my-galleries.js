/* "My galleries" in the Visit tab: a button under the hero that swaps the ready-made galleries for the visitor's own.
   Reads the page's own gallery list through window.GMPage (the same list the account page shows), so it works signed out too.
   Later stages (members' galleries, favourite creators) add more buttons to the same bar: see window.GMVisitBar. */
(function () {
  "use strict";
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const P = () => window.GMPage;
  let view = "ready";            /* "ready" or "mine" (more views are added by later stages) */
  const views = {};              /* id -> { label, count(), render(el), show(on) } */
  const order = [];

  const css = document.createElement("style");
  css.textContent = `#ig[hidden],#vCatsWrap[hidden],#vGrid[hidden],#memBan[hidden],.vmine[hidden]{display:none!important}
#vBar{max-width:1500px;margin:0 auto;padding:10px max(3vw,18px) 4px;width:100%;box-sizing:border-box;display:flex;gap:8px;flex-wrap:wrap}
#vBar button{min-height:44px;padding:0 20px;border-radius:999px;border:1px solid var(--line);background:none;color:var(--mute);font-size:15px;cursor:pointer}
#vBar button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
#vBar button b{font-weight:700;margin-left:4px}
.vmine{max-width:1500px;margin:0 auto;padding:10px max(3vw,18px) 24px;width:100%;box-sizing:border-box}
.vmine h3{font:400 clamp(22px,2.6vw,28px)/1.1 Georgia,"Iowan Old Style",serif;margin:6px 0 6px}
.vmine .vmn{color:var(--mute);font-size:14.5px;line-height:1.5;margin:0 0 14px;max-width:70ch}
.vmine .vmg{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}
.vmine .vmc{display:grid;grid-template-rows:auto 1fr;border-radius:4px;background:#1a1610;border:1px solid #2f2819;overflow:hidden}
.vmine .vmc .vgcb{padding:12px 14px 14px}.vmine .vmc h4{margin:2px 0 4px;font:400 19px/1.2 Georgia,serif}
.vmine .vmc small{color:var(--mute)}
.vmine .vmb{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}.vmine .vmb .btn{min-height:40px}@media(max-width:700px){.vmine .vmb{flex-wrap:nowrap;gap:6px}.vmine .vmb .btn{flex:1 1 auto;min-width:0;padding:0 8px;white-space:nowrap;font-size:14px}}
.vmine .vme{border:1px dashed var(--line);border-radius:10px;padding:22px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}.vmine .vme span{flex:1;min-width:220px}`;
  document.head.appendChild(css);

  function bar() {
    let b = document.getElementById("vBar");
    if (b) return b;
    const hero = document.getElementById("vHero");
    if (!hero) return null;
    b = document.createElement("div"); b.id = "vBar"; b.setAttribute("role", "group"); b.setAttribute("aria-label", "Which galleries to show");
    hero.insertAdjacentElement("afterend", b);
    b.addEventListener("click", (e) => { const t = e.target.closest("[data-vv]"); if (t) setView(t.dataset.vv); });
    return b;
  }

  function paintBar() {
    const b = bar(); if (!b) return;
    b.innerHTML = order.map((id) => { const v = views[id], n = v.count ? v.count() : null;
      return `<button type="button" data-vv="${id}" aria-pressed="${id === view}">${esc(v.label)}${n ? `<b>${n}</b>` : ""}</button>`; }).join("");
  }

  const READY_IDS = ["ig", "vCatsWrap", "vGrid", "memBan"];
  function setView(id) {
    if (!views[id]) id = "ready";
    view = id;
    READY_IDS.forEach((x) => { const el = document.getElementById(x); if (el) el.hidden = id !== "ready"; });
    order.forEach((k) => { if (k !== "ready") { const v = views[k]; if (v.show) v.show(k === id); } });
    paintBar();
    if (id !== "ready" && views[id].render) views[id].render(document.getElementById("vPanel-" + id));
  }

  /* other stages register a view here */
  window.GMVisitBar = {
    add(id, def) {
      if (!views[id]) order.push(id);
      views[id] = def;
      let p = document.getElementById("vPanel-" + id);
      if (!p) { p = document.createElement("section"); p.id = "vPanel-" + id; p.className = "vmine"; p.hidden = true; const g = document.getElementById("vGrid"); if (g) g.insertAdjacentElement("afterend", p); }
      def.show = def.show || ((on) => { p.hidden = !on; });
      paintBar();
    },
    refresh() { if (view !== "ready" && views[view]) views[view].render(document.getElementById("vPanel-" + view)); paintBar(); },
    set: setView
  };

  /* ---------- the two built-in views ---------- */
  const own = () => { const p = P(); if (!p) return []; const out = []; p.GALS().forEach((g, i) => { if (g && !p.isEmptyG(g)) out.push([g, i]); }); return out; };

  window.GMVisitBar.add("ready", { label: "Ready-made galleries", show() {} });
  window.GMVisitBar.add("mine", {
    label: "My galleries",
    count: () => own().length,
    render(el) {
      const p = P(); if (!p || !el) return;
      const rows = own(), BY = p.BY(), A = window.GMAccount, signed = !!(A && A.user && A.user());
      const note = signed ? "Your galleries are copied to your account automatically, so they are here on any device you sign in on."
        : "These galleries are saved in this browser only. Sign in from the account page to keep them safe and see them on other devices.";
      let h = `<h3>My galleries</h3><p class="vmn">${esc(note)}</p>`;
      if (!rows.length) h += `<div class="vme"><span>You have not made a gallery yet. Design one, hang a few paintings, and it will appear here.</span><button class="btn main" type="button" data-mg="new">Design a gallery</button></div>`;
      else h += `<div class="vmg">` + rows.map(([g, i]) => {
        const ids = [...new Set(g.rooms.flatMap((r) => (r && r.items) || []))].filter((id) => BY[id]);
        const k = Math.floor(ids.length / 3), pick = ids.length >= 3 ? [ids[0], ids[k], ids[2 * k]] : [ids[0], ids[1], ids[2]];
        const rooms = g.rooms.filter(Boolean).length;
        return `<article class="vmc"><div class="gcimg">${pick.map((id) => (id ? p.thSp(id) : "<span></span>")).join("")}</div><div class="vgcb"><h4>${esc(p.gname(g, i))}</h4>
<small>${rooms} room${rooms === 1 ? "" : "s"} · ${ids.length} painting${ids.length === 1 ? "" : "s"}</small>
<div class="vmb"><button class="btn main" type="button" data-mg="walk" data-i="${i}">Walk through ›</button><button class="btn" type="button" data-mg="edit" data-i="${i}">Edit</button><button class="btn" type="button" data-mg="share" data-i="${i}">Share link</button></div></div></article>`;
      }).join("") + `</div><div class="vmb" style="margin-top:16px"><button class="btn" type="button" data-mg="new">+ Design another gallery</button></div>`;
      el.innerHTML = h;
    }
  });

  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-mg]"); if (!b || !b.closest("#vPanel-mine")) return;
    const p = P(), i = +b.dataset.i;
    if (b.dataset.mg === "walk") p.walkGallery(i);
    else if (b.dataset.mg === "edit") p.openGallery(i);
    else if (b.dataset.mg === "share") p.shareGallery(i);
    else if (b.dataset.mg === "new") p.newGallery();
  });

  /* keep it fresh: when Visit is shown, after a sync, and when the gallery list changes */
  function refresh() { if (P() && document.body.classList.contains("showVisit")) { paintBar(); if (view !== "ready") setView(view); if (view === "mine") views.mine.render(document.getElementById("vPanel-mine")); } }
  new MutationObserver(refresh).observe(document.body, { attributes: true, attributeFilter: ["class"] });
  window.addEventListener("gm-plan", refresh);
  window.addEventListener("storage", refresh);
  let tries = 0;
  (function wait() { if (P() && P().ready && P().ready()) { paintBar(); setView(view); } else if (tries++ < 200) setTimeout(wait, 150); })();
})();
