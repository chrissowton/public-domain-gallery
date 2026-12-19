/* Members' own link names: makeyourown.gallery/your-name.
   Everyone can share a gallery by link. Members can also choose the end of the web address.
   Needs the sign-in from account.js (window.GMAccount). The rules (length, characters, reserved words, limits, membership check)
   are enforced in the database (supabase/sharenames.sql); this file is only the screens.
   Visitors opening a link do not need this file: index.html looks the name up by itself. */
(function () {
  "use strict";
  const A = () => window.GMAccount;
  const SITE = "https://makeyourown.gallery/";
  const NAME_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/;
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const $ = (id) => document.getElementById(id);
  const isMember = () => !!(A() && A().user() && A().plan() === "supporter");
  const say = (t) => { if (A()) A().say(t); };
  const copy = async (t) => { try { await navigator.clipboard.writeText(t); say("Link copied"); } catch (e) { say("Select the link and copy it"); } };

  const css = document.createElement("style");
  css.textContent = `#shName{display:grid;gap:8px;border-top:1px solid var(--line,#3a342b);padding-top:12px}
#shName h3{margin:0;font-size:15px}#shName p{margin:0;font-size:14px}#shName .snrow{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#shName .snpre{font-size:14px;opacity:.8}#shName input[type=text]{flex:1;min-width:120px;min-height:44px;border-radius:8px;border:1px solid var(--line,#3a342b);background:var(--bg,#12100d);color:inherit;padding:0 12px;font-size:15px}
#shName .snmsg{min-height:18px;font-size:13px}#shName .snmsg.bad{color:#d9694a}#shName .snmsg.good{color:#6fae6f}
.sn-list{display:grid;gap:8px}.sn-item{display:flex;gap:8px;align-items:center;flex-wrap:wrap;border:1px solid var(--line,#3a342b);border-radius:10px;padding:8px 12px}
.sn-item b{word-break:break-all}.sn-item small{display:block;opacity:.75}.sn-item .sn-main{flex:1;min-width:160px}`;
  document.head.appendChild(css);

  let cur = null, mine = null, timer = null, seq = 0, rtok = 0;

  async function loadMine() {
    const a = A(), c = a && a.client();
    if (!c || !a.user()) { mine = []; return mine; }
    const r = await c.from("share_names").select("name,gid,title,released_at,blocked,updated_at").order("updated_at", { ascending: false });
    mine = r.error ? [] : r.data || [];
    return mine;
  }
  const active = (r) => !r.released_at && !r.blocked;

  /* ---------- the Share window ---------- */
  async function render(d) {
    cur = d || cur;
    const host = $("shName"); if (!host || !cur) return;
    const tok = ++rtok;
    const a = A();
    if (!a || !window.GM_ACCOUNT || !window.GM_ACCOUNT.url) { host.innerHTML = ""; return; }
    if (!a.user()) {
      host.innerHTML = `<h3>Choose your own link name</h3><p>Members can give a gallery a web address of their choosing, such as ${SITE}your-name. Sign in to find out more.</p>
<div class="snrow"><button class="btn" type="button" id="snSign">Sign in</button></div>`;
      $("snSign").onclick = () => { $("shareM").classList.remove("show"); if (window.GMAcct) window.GMAcct.openSignIn(); };
      return;
    }
    const SPS = window.GMSharePass;
    const pass = !isMember() && SPS && cur.gid ? await SPS.status(cur.gid) : null;
    if (!$("shName") || tok !== rtok) return;
    if (!isMember() && !pass) {
      const on = SPS && (await SPS.enabled());
      if (!$("shName") || tok !== rtok) return;
      host.innerHTML = `<h3>Choose your own link name</h3><p>${on ? "A Share pass (£1.49, once) gives this gallery a web address of your choosing, such as " + SITE + "your-name, for 12 months. Members can do this for up to 10 galleries." : "Members can give a gallery a web address of their choosing, such as " + SITE + "your-name."} The long link above works for everyone.</p>
<div class="snrow">${on ? '<button class="btn main" type="button" id="snPass">Get a Share pass</button>' : ""}<button class="btn" type="button" id="snMem">About membership</button></div>`;
      if (on) $("snPass").onclick = () => SPS.offer(cur.gid, cur.title);
      $("snMem").onclick = () => { $("shareM").classList.remove("show"); if (window.GMPage) window.GMPage.setTab("acct"); };
      return;
    }
    host.innerHTML = `<p class="sm">Loading…</p>`;
    const list = await loadMine();
    if (!$("shName") || tok !== rtok) return;
    const own = cur.gid ? list.find((r) => active(r) && r.gid === cur.gid) : null;
    const passNote = pass ? `<p class="sm">Share pass: live until ${esc(new Date(pass.expires_at).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }))}, with ${Math.max(0, (pass.ai_cap || 0) - (pass.ai_used || 0))} ✨ Add text writes left for this gallery.</p>` : "";
    host.innerHTML = `<h3>Your own link name</h3>${passNote}
<p>${own ? "This gallery is at <b>" + esc(SITE + own.name) + "</b>. Press Save to point it at the gallery as it is now, or type a different name." : "Pick the end of the address. Letters, numbers and hyphens, 3 to 30 characters."}</p>
<div class="snrow"><span class="snpre">${esc(SITE.replace("https://", ""))}</span><input type="text" id="snIn" maxlength="30" autocomplete="off" autocapitalize="none" spellcheck="false" aria-label="Link name" value="${esc(own ? own.name : "")}" placeholder="your-name"></div>
<div class="snmsg" id="snMsg" role="status"></div>
<div class="snrow"><button class="btn main" type="button" id="snSave">${own ? "Save" : "Use this name"}</button>${own ? '<button class="btn" type="button" id="snCopy">Copy this link</button><button class="btn" type="button" id="snRel">Release the name</button>' : ""}</div>`;
    const inp = $("snIn"), msg = $("snMsg"), set = (t, k) => { msg.textContent = t; msg.className = "snmsg" + (k ? " " + k : ""); };
    const WHY = { invalid: "Use 3 to 30 letters, numbers and single hyphens, with at least one letter.", reserved: "That name is not available. Please choose another.", taken: "That name is taken. Please choose another." };
    inp.oninput = () => {
      clearTimeout(timer); const v = inp.value.trim().toLowerCase(), my = ++seq;
      if (!v) { set(""); return; }
      if (!NAME_RE.test(v) || v.length < 3 || !/[a-z]/.test(v)) { set(WHY.invalid, "bad"); return; }
      set("Checking…");
      timer = setTimeout(async () => {
        const r = await A().client().rpc("share_name_status", { p_name: v });
        if (my !== seq) return;
        if (r.error) { set("Could not check that name.", "bad"); return; }
        if (r.data === "ok" || r.data === "mine") set(SITE + v + (r.data === "ok" ? " is free" : " is yours"), "good"); else set(WHY[r.data] || WHY.invalid, "bad");
      }, 350);
    };
    $("snSave").onclick = async () => {
      const v = inp.value.trim().toLowerCase(); if (!v) { set("Type a name first.", "bad"); return; }
      set("Saving…");
      const r = await A().client().rpc("claim_share_name", { p_name: v, p_gid: cur.gid, p_title: cur.title, p_code: cur.code });
      if (r.error || !r.data) { set((r.error && r.error.message) || "Could not save.", "bad"); return; }
      if (!r.data.ok) { set(r.data.error, "bad"); return; }
      const url = SITE + r.data.name; const sl = $("shareLink"); if (sl) sl.value = url;
      say("Saved. Your link is " + url); render();
    };
    if (own) {
      $("snCopy").onclick = () => copy(SITE + own.name);
      $("snRel").onclick = async () => {
        if (!confirm("Release " + own.name + "? The link stops working now. Only you can take the name back for 30 days.")) return;
        const r = await A().client().rpc("release_share_name", { p_name: own.name });
        say(r.error ? "Could not release the name" : "Name released"); render();
      };
    }
  }
  window.addEventListener("gm-share", (e) => render(e.detail));

  /* ---------- My account > Membership: the member's link names, added under what membership.js shows ---------- */
  async function names(el, a) {
    if (!el) return;
    let box = el.querySelector("#snList");
    if (!box) { box = document.createElement("div"); box.id = "snList"; box.className = "sn-list"; el.appendChild(box); }
    const signed = !!(a && a.user), member = signed && a.plan === "supporter";
    if (!signed || !A() || !A().client()) { box.innerHTML = ""; return; }
    const rows = await loadMine();
    if (!el.isConnected) return;
    if (!rows.length) { box.innerHTML = member ? `<h4>Your link names</h4><p>No link names yet. Open a gallery, press Share and choose a name such as ${SITE}your-name.</p>` : ""; return; }
    const SPS = window.GMSharePass, passRows = !member && SPS ? await SPS.mine() : [];
    if (!el.isConnected) return;
    const passLive = (gid) => passRows.some((p) => p.gid === gid && p.active);
    const held = !member && !rows.some((r) => active(r) && passLive(r.gid));
    box.innerHTML = `<h4>Your link names</h4>` + rows.map((r, i) => `<div class="sn-item"><div class="sn-main"><b>${esc(SITE.replace("https://", "") + r.name)}</b><small>${esc(r.title || "Untitled gallery")} · ${r.released_at ? "released, held for you for 30 days" : r.blocked ? "switched off by the site owner" : !member && !passLive(r.gid) ? "paused until you rejoin or get a Share pass" : "live"}</small></div>${active(r) ? `<button class="btn sm" type="button" data-sncopy="${i}">Copy link</button><button class="btn sm" type="button" data-snrel="${i}">Release</button>` : ""}</div>`).join("") + (held ? `<p>Your names stop working 30 days after membership (or a Share pass) ends and are released after 90 days. Rejoin, or buy a new Share pass for the gallery, to switch them back on.</p>` : "");
    box.onclick = async (e) => {
      const c = e.target.closest("[data-sncopy]"), r = e.target.closest("[data-snrel]");
      if (c) copy(SITE + rows[+c.dataset.sncopy].name);
      if (r) {
        const n = rows[+r.dataset.snrel].name;
        if (!confirm("Release " + n + "? The link stops working now. Only you can take the name back for 30 days.")) return;
        const x = await A().client().rpc("release_share_name", { p_name: n });
        say(x.error ? "Could not release the name" : "Name released"); names(el, a);
      }
    };
  }
  window.GM_ACCT_SLOTS = window.GM_ACCT_SLOTS || {};
  const prevSlot = window.GM_ACCT_SLOTS.membership;
  window.GM_ACCT_SLOTS.membership = function (el, a) {
    if (prevSlot) { try { prevSlot(el, a); } catch (e) { console.warn(e); } }
    names(el, a);
  };
})();
