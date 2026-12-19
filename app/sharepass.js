/* Share pass: a one-off £1.49 payment that gives ONE gallery its own link name and a few ✨ Add text writes for 12 months.
   Needs the sign-in (account.js). Everything stays hidden unless the database says the offer is on (ai_limits.pass_enabled = 1,
   see supabase/sharepass.sql), so nothing shows, and nothing can break, before the setup steps are done.
   The rules (who may buy, limits, expiry, refunds) are enforced in the database and the Stripe functions; this file is only the screens. */
(function () {
  "use strict";
  const C = window.GM_SHAREPASS || {};
  if (C.on === false) return;
  const A = () => window.GMAccount;
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const say = (t) => { if (A()) A().say(t); };
  const fmt = (iso) => new Date(iso).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
  const configured = () => !!(window.GM_ACCOUNT && window.GM_ACCOUNT.url && window.GM_ACCOUNT.anonKey);
  const signedIn = () => !!(A() && A().user());
  const isMember = () => !!(A() && A().user() && A().plan() === "supporter");

  const SP = (window.GMSharePass = {});
  let en = null, enAt = 0;          // is the offer on (cached for 5 minutes)
  const st = {};                    // gid -> {at, pass}
  let mineCache = null;

  /* Is the offer switched on? Public check, works signed out. Any failure means no. */
  SP.enabled = async function () {
    if (!configured()) return false;
    if (en !== null && Date.now() - enAt < 300000) return en;
    try {
      const r = await fetch(window.GM_ACCOUNT.url + "/rest/v1/rpc/share_pass_enabled", { method: "POST", headers: { apikey: window.GM_ACCOUNT.anonKey, Authorization: "Bearer " + window.GM_ACCOUNT.anonKey, "Content-Type": "application/json" }, body: "{}" });
      en = r.ok ? (await r.json()) === true : false;
    } catch (e) { en = false; }
    enAt = Date.now();
    return en;
  };
  SP.offered = () => en === true;   // sync, after enabled() has run

  /* The signed-in person's live pass for a gallery: {expires_at, ai_cap, ai_used} or null. */
  SP.status = async function (gid, force) {
    if (!gid || !signedIn() || !A().client()) return null;
    const c = st[gid];
    if (c && !force && Date.now() - c.at < 60000) return c.pass;
    let pass = null;
    try { const r = await A().client().rpc("share_pass_status", { p_gid: gid }); if (!r.error && r.data) { pass = r.data.pass || null; if (r.data.enabled === true) { en = true; enAt = Date.now(); } } } catch (e) {}
    st[gid] = { at: Date.now(), pass };
    return pass;
  };
  SP.cached = (gid) => (st[gid] && st[gid].pass) || null;                       // sync
  SP.hasPass = (gid) => !!SP.cached(gid);
  SP.aiLeft = (gid) => { const p = SP.cached(gid); return p ? Math.max(0, (p.ai_cap || 0) - (p.ai_used || 0)) : 0; };
  SP.mine = async function (force) {
    if (!signedIn() || !A().client()) return [];
    if (mineCache && !force && Date.now() - mineCache.at < 30000) return mineCache.rows;
    let rows = [];
    try { const r = await A().client().rpc("my_share_passes"); if (!r.error && Array.isArray(r.data)) rows = r.data; } catch (e) {}
    mineCache = { at: Date.now(), rows };
    return rows;
  };

  const css = document.createElement("style");
  css.textContent = `#spM{position:fixed;inset:0;z-index:10000;background:rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;padding:16px}
#spM .box{background:var(--bg2,#1d1a16);color:var(--ink,#f3ece0);border:1px solid var(--line,#3a342b);border-radius:14px;max-width:460px;width:100%;padding:22px;max-height:90vh;overflow:auto}
#spM h2{margin:0 0 6px;font-size:21px}#spM p,#spM li{line-height:1.45;font-size:14px}#spM p{margin:8px 0}#spM ul{margin:8px 0;padding-left:20px}
#spM .opt{border:1px solid var(--line,#3a342b);border-radius:10px;padding:12px;margin:10px 0}#spM .opt.main{border-color:var(--gilt,#d4ab55)}#spM .opt b{font-size:16px}
#spM label.uk{display:flex;gap:10px;align-items:flex-start;margin:10px 0;font-size:13px}#spM label.uk input{width:20px;height:20px;flex:none}
#spM .row{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}#spM .stt{min-height:20px;font-size:13px;color:var(--gilt,#d4ab55)}
.sp-item{display:flex;gap:8px;align-items:center;flex-wrap:wrap;border:1px solid var(--line,#3a342b);border-radius:10px;padding:8px 12px;margin:6px 0}.sp-item small{display:block;opacity:.75}
@media(max-width:640px){#spM{align-items:flex-end;padding:0}#spM .box{border-radius:14px 14px 0 0;max-width:none}}`;
  document.head.appendChild(css);

  const close = () => { const m = document.getElementById("spM"); if (m) m.remove(); };
  async function call(body) {
    const sb = A() && A().client(); if (!sb) throw new Error("Sign in first.");
    const r = await sb.functions.invoke("create-checkout", { body });
    let d = r.data || {};
    if (r.error && !d.error) { try { d = await r.error.context.json(); } catch (e) { d = {}; } }
    if (!d.ok) throw new Error(d.error || "Something went wrong. Please try again.");
    return d;
  }

  /* The pop-up: the pass for this gallery, with membership as the alternative. */
  SP.offer = function (gid, title) {
    if (!gid || !configured()) return;
    const user = signedIn();
    close();
    try { window.gmTrack && window.gmTrack("Share pass offered"); } catch (e) {}
    const m = document.createElement("div"); m.id = "spM"; m.setAttribute("role", "dialog"); m.setAttribute("aria-modal", "true"); m.setAttribute("aria-labelledby", "spH");
    m.innerHTML = `<div class="box"><h2 id="spH">Give this gallery its own address</h2>
<div class="opt main"><b>Share pass: £1.49, once</b>
<ul><li>Your own link name for this gallery, such as makeyourown.gallery/your-name</li><li>Kept live for 12 months from today</li><li>A few ✨ Add text writes, to write room boards for you (10 for this gallery)</li></ul>
<p><small>One payment for this one gallery. It does not renew.</small></p>
<label class="uk"><input type="checkbox" id="spUK"><span>I live in the United Kingdom and will pay with a UK billing address. The pass is UK only for now.</span></label>
<div class="stt" id="spSt" role="status"></div>
<div class="row"><button class="btn main" type="button" id="spGo">${user ? "Get the Share pass" : "Sign in to continue"}</button></div></div>
${isMember() ? "" : `<div class="opt"><b>Or become a member: £1.99 a month, or £19.99 a year</b>
<p>Link names for up to 10 galleries, 300 ✨ Add text writes a month, every curated gallery and more saved galleries.</p>
<div class="row"><button class="btn" type="button" id="spMem">About membership</button></div></div>`}
<div class="row"><button class="btn" type="button" id="spX">Not now</button></div></div>`;
    m.addEventListener("click", (e) => { if (e.target === m) close(); });
    document.body.appendChild(m);
    m.querySelector("#spX").onclick = close;
    const mem = m.querySelector("#spMem"); if (mem) mem.onclick = () => { close(); if (window.GMMembership && window.GMMembership.on) window.GMMembership.join(); else location.href = "membership.html"; };
    m.querySelector("#spGo").onclick = async () => {
      const s = m.querySelector("#spSt"), go = m.querySelector("#spGo");
      if (!signedIn()) { close(); const sh = document.getElementById("shareM"); if (sh) sh.classList.remove("show"); if (window.GMAcct) window.GMAcct.openSignIn(); return; }
      if (!m.querySelector("#spUK").checked) { s.textContent = "Please tick the box to confirm you live in the UK."; return; }
      s.textContent = "Opening payment…"; go.disabled = true;
      try { const d = await call({ kind: "pass", gid, title: title || "", uk: true }); location.href = d.url; }
      catch (e) { s.textContent = e.message; go.disabled = false; }
    };
    m.querySelector("#spGo").focus();
  };

  /* First Share click on a gallery: offer it once. Never for members, never for a gallery that has a pass, never when the offer is off. */
  const seenKey = (gid) => "gm-sp-seen:" + gid;
  window.addEventListener("gm-share", async (e) => {
    try {
      const d = e.detail || {}; if (!d.gid) return;
      if (isMember()) return;
      try { if (localStorage.getItem(seenKey(d.gid))) return; } catch (x) { return; }
      if (!(await SP.enabled())) return;
      if (isMember()) return;
      if (signedIn() && (await SP.status(d.gid))) return;
      try { localStorage.setItem(seenKey(d.gid), "1"); } catch (x) { return; }
      if (!document.getElementById("shareM") || !document.getElementById("shareM").classList.contains("show")) return;
      SP.offer(d.gid, d.title);
    } catch (x) { /* never get in the way of sharing */ }
  });

  /* Keep the Add text button honest: when the account or pass state changes, tell the page. */
  const curGid = () => { try { return window.GM_CURGID && window.GM_CURGID(); } catch (e) { return ""; } };
  async function refresh() {
    if (!configured()) return;
    await SP.enabled();
    const g = curGid();
    if (g && signedIn() && !isMember()) await SP.status(g, true);
    try { window.dispatchEvent(new Event("gm-pass")); } catch (e) {}
  }
  window.addEventListener("gm-account", refresh);
  window.addEventListener("gm-plan", refresh);
  setTimeout(refresh, 1500);

  /* Coming back from Stripe */
  const q = new URLSearchParams(location.search).get("pass");
  if (q) {
    try { history.replaceState(null, "", location.pathname + location.hash); } catch (e) {}
    if (q === "success") {
      const started = Date.now();
      let tries = 0;
      const tick = async () => {
        if (!signedIn()) { if (++tries < 15) return setTimeout(tick, 1000); return; }
        const rows = await SP.mine(true);
        if (rows.some((r) => r.active && Date.parse(r.created_at) > started - 30 * 60000)) { say("Share pass ready. Press Share to choose your link name."); await refresh(); }
        else if (++tries < 12) setTimeout(tick, 2500);
        else say("Payment received. Your Share pass can take a minute to appear: reload the page shortly.");
      };
      setTimeout(tick, 1500);
    }
  }

  /* My account > Membership: the person's passes, under what membership.js and sharenames.js show */
  window.GM_ACCT_SLOTS = window.GM_ACCT_SLOTS || {};
  const prev = window.GM_ACCT_SLOTS.membership;
  window.GM_ACCT_SLOTS.membership = function (el, a) {
    if (prev) { try { prev(el, a); } catch (e) { console.warn(e); } }
    list(el);
  };
  async function list(el) {
    if (!el || !signedIn()) return;
    const rows = await SP.mine(true);
    if (!el.isConnected) return;
    let box = el.querySelector("#spList");
    if (!rows.length) { if (box) box.remove(); return; }
    if (!box) { box = document.createElement("div"); box.id = "spList"; el.appendChild(box); }
    box.innerHTML = `<h4>Your Share passes</h4>` + rows.map((r) => `<div class="sp-item"><div><b>${esc(r.title || "Untitled gallery")}</b><small>${r.revoked ? "refunded, ended" : r.active ? "live until " + esc(fmt(r.expires_at)) + " · " + Math.max(0, r.ai_cap - r.ai_used) + " of " + r.ai_cap + " ✨ Add text writes left" : "ended " + esc(fmt(r.expires_at)) + ". Its link name keeps working for 30 days after that"}</small></div></div>`).join("");
  }
})();
