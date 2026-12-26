/* Optional accounts (Supabase). Does nothing unless account-config.js holds a project URL and anon key.
   Syncs five things the page already keeps in localStorage: gm-favs, gm-favgal, gm-gals, gm-studio, gm-favdirs (favourite folders).
   The page keeps reading and writing localStorage as before; this file mirrors changes to the account. */
(function () {
  "use strict";
  const C = window.GM_ACCOUNT || {};
  if (!C.url || !C.anonKey || !window.GMSync) return;
  const S = window.GMSync, LS = localStorage, J = JSON.stringify;
  const K = { favs: "gm-favs", favgal: "gm-favgal", gals: "gm-gals", studio: "gm-studio", favdirs: "gm-favdirs" };
  const KINDS = ["favs", "favgal", "gals", "studio", "favdirs"];
  const SNAP = "gm-acct-snap";
  const LIMITS = { free: 3, supporter: 50 };
  const LIB = C.lib || "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.120.0/dist/umd/supabase.js";
  let sb = null, user = null, plan = "free", applying = false, busy = false, again = false, timer = null, status = "", booting = null, memberInfo = {};

  /* a small door for uploads.js, which shares this sign-in */
  window.GMAccount = { client: () => sb, user: () => user, plan: () => plan, say: (t) => say(t), member: () => memberInfo, refreshPlan: async () => { if (user && sb) { await loadPlan(); notify(); } return plan; } };
  const $a = (id) => document.getElementById(id);
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const say = (t) => {
    try { if (typeof toast === "function") { toast(t); return; } } catch (e) {}
    const d = document.createElement("div"); d.setAttribute("role", "status"); d.textContent = t;
    d.style.cssText = "position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:10000;background:#1d1a16;color:#f3ece0;border:1px solid #d4af57;border-radius:10px;padding:10px 16px;font-size:14px";
    document.body.appendChild(d); setTimeout(() => d.remove(), 3000);
  };
  const notify = () => { try { if (window.renderAcctPage && document.body.classList.contains("showAcct")) window.renderAcctPage(); } catch (e) {} };
  const jget = (k, d) => { try { const v = JSON.parse(LS.getItem(k) || "null"); return v == null ? d : v; } catch (e) { return d; } };

  /* ---------- hook: notice when the page saves one of the synced keys ---------- */
  const rawSet = Storage.prototype.setItem;
  Storage.prototype.setItem = function (k) {
    const r = rawSet.apply(this, arguments);
    if (!applying && this === LS && user && KINDS.some((x) => K[x] === k)) schedule();
    return r;
  };
  function schedule() { clearTimeout(timer); timer = setTimeout(syncNow, 2500); }

  /* ---------- local state ---------- */
  const isEmptyGal = (g) => !g.title && !(g.rooms || []).some((r) => r && r.items && r.items.length);

  function readLocal() {
    const gl = jget(K.gals, {}), list = Array.isArray(gl.list) ? gl.list : [];
    const gm = S.galleryMap(list);
    const real = { order: [], map: {} }, skip = new Set();
    list.forEach((g) => { if (g && g.gid && isEmptyGal(g)) skip.add(g.gid); });
    gm.order.forEach((id) => { if (!skip.has(id)) { real.order.push(id); real.map[id] = gm.map[id]; } });
    const max = LIMITS[plan] || LIMITS.free, lim = S.limitGalleries(real, max);
    skip.forEach((id) => lim.protectedKeys.add(id));
    return {
      favs: S.setToMap(jget(K.favs, [])), favgal: S.setToMap(jget(K.favgal, [])),
      gals: lim.map, protectedGals: lim.protectedKeys, galList: list, ai: gl.ai || 0,
      galOverflow: real.order.length > max, studio: jget(K.studio, {}) || {}, favdirs: S.cleanDirs(jget(K.favdirs, {}))
    };
  }

  const loadSnap = () => { const s = jget(SNAP, {}); return s.uid === (user && user.id) ? s : {}; };
  const saveSnap = (res) => { const s = { uid: user.id }; KINDS.forEach((k) => { if (res[k]) s[k] = res[k].active; }); rawSet.call(LS, SNAP, J(s)); };

  /* ---------- sync ---------- */
  async function syncNow() {
    if (!user || !sb) return;
    if (busy) { again = true; return; }
    busy = true; setStatus("Syncing…");
    try {
      for (let attempt = 0; attempt < 3; attempt++) {
        const q = await sb.from("user_data").select("*").eq("user_id", user.id).maybeSingle();
        if (q.error) throw q.error;
        const row = q.data, rems = {}, loc = readLocal();
        /* folders need the favdirs column (re-run supabase/schema.sql); until it exists, sync everything else */
        const KS = KINDS.filter((k) => k !== "favdirs" || (row ? "favdirs" in row : Object.keys(loc.favdirs).length > 0));
        KS.forEach((k) => (rems[k] = (row && row[k]) || {}));
        const snap = loadSnap(), now = Date.now(), res = {};
        KS.forEach((k) => (res[k] = S.plan(loc[k], snap[k] || {}, rems[k], now, k === "gals" ? loc.protectedGals : new Set())));
        const changed = KS.some((k) => J(res[k].rem) !== J(rems[k]));
        let ok = true;
        if (changed) {
          const payload = { user_id: user.id };
          KS.forEach((k) => (payload[k] = res[k].rem));
          if (row) {
            const w = await sb.from("user_data").update(payload).eq("user_id", user.id).eq("updated_at", row.updated_at).select("updated_at");
            if (w.error) throw w.error;
            ok = w.data.length === 1;
          } else {
            const w = await sb.from("user_data").insert(payload).select("updated_at");
            if (w.error) { if (w.error.code === "23505") ok = false; else throw w.error; }
          }
        }
        if (!ok) continue;
        saveSnap(res);
        if (applyLocal(res, loc)) return;
        setStatus(loc.galOverflow ? "Synced. Free accounts save " + LIMITS[plan] + " galleries; the rest stay in this browser." : "Synced");
        return;
      }
      setStatus("Sync was busy; it will retry");
    } catch (e) {
      console.warn("account sync", e);
      setStatus("Could not sync: " + ((e && e.message) || "network problem"));
    } finally {
      busy = false; notify();
      if (again) { again = false; schedule(); }
    }
  }

  /* write remote changes into storage, then reload so every view redraws (the page keeps its state in memory).
     returns true if reloading */
  function applyLocal(res, loc) {
    let dirty = false;
    const put = (key, val) => { applying = true; try { rawSet.call(LS, key, J(val)); } finally { applying = false; } dirty = true; };
    const same = (a, b) => J(a) === J(b);
    const ids = (kind) => Object.keys(res[kind].active).sort();
    if (!same(ids("favs"), Object.keys(loc.favs).sort())) put(K.favs, ids("favs"));
    if (!same(ids("favgal"), Object.keys(loc.favgal).sort())) put(K.favgal, ids("favgal"));
    if (!same(res.studio.active, loc.studio)) put(K.studio, res.studio.active);
    if (res.favdirs && !same(S.cleanDirs(res.favdirs.active), loc.favdirs)) put(K.favdirs, S.cleanDirs(res.favdirs.active));
    const list = S.mergeGalleryList(loc.galList, res.gals.active, loc.protectedGals, res.gals.rem);
    if (!same(list, loc.galList)) {
      const ai = Math.max(0, Math.min(loc.ai, list.length - 1));
      put(K.gals, { list, ai });
      if (list[ai]) put("gm-draft", list[ai]);
    }
    if (!dirty) return false;
    const walk = $a("walk");
    if (walk && walk.classList.contains("show")) { say("Your account data was updated. Reload the page to see it."); return false; }
    try { if (document.body.classList.contains("showAcct")) sessionStorage.setItem("gm-acct-view", "1"); } catch (e) {}
    say("Loaded your account's saved items");
    setTimeout(() => location.reload(), 900);
    return true;
  }

  /* ---------- auth ---------- */
  const hasStoredSession = () => Object.keys(LS).some((k) => /^sb-.*-auth-token$/.test(k));
  const here = () => location.origin + location.pathname;

  function boot() {
    if (booting) return booting;
    booting = new Promise((res, rej) => {
      const s = document.createElement("script");
      s.src = LIB; s.onload = res; s.onerror = () => rej(new Error("Could not load the sign-in library"));
      document.head.appendChild(s);
    }).then(async () => {
      sb = window.supabase.createClient(C.url, C.anonKey, { auth: { flowType: "pkce", detectSessionInUrl: true, persistSession: true, autoRefreshToken: true } });
      sb.auth.onAuthStateChange((ev, session) => {
        const was = user && user.id; user = session ? session.user : null;
        setTimeout(async () => {
          if (user && user.id !== was) { await loadPlan(); syncNow(); }
          if (!user) { plan = "free"; }
          paintButton(); if (modal) openModal(); notify();
        }, 0);
      });
      const { data } = await sb.auth.getSession();
      user = data.session ? data.session.user : null;
      const u = new URL(location.href);
      if (u.searchParams.has("code") || u.searchParams.has("error_description")) {
        ["code", "error", "error_code", "error_description"].forEach((p) => u.searchParams.delete(p));
        history.replaceState(null, "", u.pathname + (u.search || "") + u.hash);
      }
      if (user) { await loadPlan(); syncNow(); }
      paintButton(); notify();
    });
    booting.catch((e) => { booting = null; say(e.message); });
    return booting;
  }
  async function loadPlan(claimed) {
    const r = await sb.from("profiles").select("plan, member_until, member_status, member_interval, stripe_customer_id, comp_until, comp_kind").eq("user_id", user.id).maybeSingle();
    const d = r.data || {};
    /* "supporter" with a past end date is treated as free, so a missed cancel event cannot leave anyone a member for ever; no date = switched on by hand.
       A free grant (redeem code or admin grant) has its own end date, comp_until; the later of the two dates counts. */
    const t = (x) => (x ? new Date(x).getTime() : 0);
    const comp = t(d.comp_until) > Date.now();
    const lapsed = (d.member_until || d.comp_until) && Math.max(t(d.member_until), t(d.comp_until)) < Date.now();
    plan = d.plan === "supporter" && !lapsed ? "supporter" : "free";
    if (plan === "free" && !claimed) {   /* a grant made for this email before sign-up is applied here */
      try { const c = await sb.rpc("claim_grants"); if (c.data && c.data.ok) return loadPlan(true); } catch (e) {}
    }
    memberInfo = { until: d.member_until || null, status: d.member_status || null, interval: d.member_interval || null, customer: !!d.stripe_customer_id,
      comp: comp ? { until: d.comp_until, kind: d.comp_kind } : null, paying: ["active", "past_due", "cancelling"].includes(d.member_status) && t(d.member_until) > Date.now() };
    try { window.dispatchEvent(new Event("gm-plan")); } catch (e) {}   /* membership.js redraws locks and the account page */
  }

  /* ---------- UI ---------- */
  const css = document.createElement("style");
  css.textContent = `#acctM{position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;padding:16px}
#acctM .box{background:var(--bg2,#1d1a16);color:var(--ink,#f3ece0);border:1px solid var(--line,#3a342b);border-radius:14px;max-width:420px;width:100%;padding:22px;max-height:90vh;overflow:auto}
#acctM h2{margin:0 0 6px;font-size:20px}#acctM p{margin:8px 0;line-height:1.45;font-size:14px;opacity:.9}
#acctM .row{display:flex;flex-direction:column;gap:10px;margin:14px 0}
#acctM input[type=email]{min-height:44px;border-radius:8px;border:1px solid var(--line,#3a342b);background:var(--bg,#12100d);color:inherit;padding:0 12px;font-size:15px}
#acctBtn,#acctBtn.btn{background:#8c2f45;border-color:#8c2f45;color:#fff;font-weight:600}#acctBtn:hover,#acctBtn.btn:hover{background:#a63a54;border-color:#d4ab55}#acctM .sm{font-size:12px;opacity:.75}#acctM a{color:var(--gilt,#d4af57)}#acctM .st{min-height:18px;font-size:13px}`;
  document.head.appendChild(css);

  let modal = null;
  const btn = document.createElement("button");
  btn.className = "btn"; btn.id = "acctBtn"; btn.type = "button";
  // My account is the last control in the header, so it sits at the top right on every screen size
  (document.querySelector("header") || document.body).appendChild(btn);
  function paintButton() { try { window.dispatchEvent(new Event("gm-account")); } catch (e) {}
    btn.textContent = "My account"; btn.title = user ? user.email || "Your account" : "Your galleries and favourites, and signing in"; }
  paintButton();
  btn.onclick = async () => {
    if (window.GMPage) { window.GMPage.setTab("acct"); if (!sb) { try { await boot(); } catch (e) {} } return; }
    openModal(); if (!sb) { try { await boot(); } catch (e) {} }
  };

  function setStatus(t) { status = t; const e = $a("acctSt"); if (e) e.textContent = t; }

  function openModal() {
    if (!modal) { modal = document.createElement("div"); modal.id = "acctM"; modal.setAttribute("role", "dialog"); modal.setAttribute("aria-modal", "true"); document.body.appendChild(modal); }
    const privacy = '<p class="sm">By signing in you accept the <a href="privacy.html" target="_blank" rel="noopener">privacy notice</a>. You must be 13 or over.</p>';
    if (!user) {
      modal.innerHTML = `<div class="box"><h2>Sign in</h2><p>An account keeps your favourites, your own galleries and your note edits safe and available on every device. The site works fully without one.</p>
<div class="row"><button class="btn main" id="acG" type="button">Continue with Google</button>
<input type="email" id="acE" placeholder="Email address" autocomplete="email" aria-label="Email address"><button class="btn" id="acM" type="button">Email me a sign-in link</button></div>
<div class="st" id="acctSt" role="status">${esc(status)}</div>${privacy}<button class="btn" id="acX" type="button">Close</button></div>`;
      $a("acG").onclick = async () => { try { await boot(); const r = await sb.auth.signInWithOAuth({ provider: "google", options: { redirectTo: here() } }); if (r.error) setStatus(r.error.message); } catch (e) { setStatus(e.message); } };
      $a("acM").onclick = async () => {
        const em = $a("acE").value.trim(); if (!/^\S+@\S+\.\S+$/.test(em)) { setStatus("Enter a valid email address."); return; }
        try { await boot(); setStatus("Sending…"); const r = await sb.auth.signInWithOtp({ email: em, options: { emailRedirectTo: here(), shouldCreateUser: true } }); setStatus(r.error ? r.error.message : "Check your email for the link (it can take a minute)."); } catch (e) { setStatus(e.message); }
      };
    } else {
      const n = Object.keys(readLocal().gals).length;
      modal.innerHTML = `<div class="box"><h2>Your account</h2><p>${esc(user.email || "Signed in")}<br><span class="sm">${plan === "supporter" ? "Supporter" : "Free account"}: ${n} of ${LIMITS[plan]} galleries saved</span></p>
<div class="st" id="acctSt" role="status">${esc(status)}</div>
<div class="row"><button class="btn main" id="acS" type="button">Sync now</button><button class="btn" id="acU" type="button">My uploads</button>${window.GMMembership && window.GMMembership.on && (plan !== "supporter" || memberInfo.customer) ? `<button class="btn" id="acM" type="button">${plan === "supporter" ? "Manage membership" : "Become a member"}</button>` : ""}<button class="btn" id="acD" type="button">Download my data</button>
<button class="btn" id="acO" type="button">Sign out</button><button class="btn" id="acC" type="button">Sign out and clear this device</button><button class="btn" id="acDel" type="button">Delete my account</button></div>
<p class="sm">Sign out keeps your galleries in this browser. Deleting your account removes everything stored on our servers; copies in this browser stay until you clear them.</p>${privacy}<button class="btn" id="acX" type="button">Close</button></div>`;
      $a("acS").onclick = () => syncNow();
      if ($a("acM")) $a("acM").onclick = () => { plan === "supporter" ? window.GMMembership.manage() : window.GMMembership.join(); };
      $a("acD").onclick = downloadData;
      $a("acU").onclick = () => { if (modal) { modal.remove(); modal = null; } if (window.GMUploads) window.GMUploads.open(); else say("Uploads are not available on this page."); };
      $a("acO").onclick = async () => { await signOut(false); };
      $a("acC").onclick = async () => { await signOut(true); };
      $a("acDel").onclick = deleteAccount;
    }
    $a("acX").onclick = () => { modal.remove(); modal = null; };
    modal.onclick = (e) => { if (e.target === modal) { modal.remove(); modal = null; } };
  }

  async function signOut(clear) {
    clearTimeout(timer);
    try { await sb.auth.signOut(); } catch (e) {}
    rawSet.call(LS, SNAP, "{}");
    if (clear) { try { if (document.body.classList.contains("showAcct")) sessionStorage.setItem("gm-acct-view", "1"); } catch (e) {} ["gm-favs", "gm-favgal", "gm-gals", "gm-draft", "gm-studio", "gm-favdirs"].forEach((k) => LS.removeItem(k)); location.reload(); return; }
    user = null; paintButton(); if (modal) { modal.remove(); modal = null; } say("Signed out"); notify();
  }

  async function downloadData() {
    const r = await sb.from("user_data").select("*").eq("user_id", user.id).maybeSingle();
    const out = { exported: new Date().toISOString(), email: user.email, plan, data: r.data || {} };
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([J(out, null, 2)], { type: "application/json" })); a.download = "my-gallery-data.json"; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }

  async function deleteAccount(skipConfirm) {
    if (!skipConfirm && !confirm("Delete your account and everything saved to it on our servers? This cannot be undone.")) return;
    clearTimeout(timer);
    if (memberInfo.customer && window.GMMembership && window.GMMembership.on) {   // stop any subscription first, or a deleted account would keep being billed
      const c = await sb.functions.invoke("cancel-membership", { body: {} });
      if (c.error || !(c.data && c.data.ok)) { setStatus((c.data && c.data.error) || "Could not cancel your membership, so your account was not deleted. Please try again."); return; }
    }
    try { if (window.GMUploads) await window.GMUploads.purge(); } catch (e) { console.warn("upload cleanup", e); }
    const r = await sb.rpc("delete_my_account");
    if (r.error) { setStatus("Could not delete: " + r.error.message); return; }
    try { if (LS.getItem("gm-safe-lock") === user.id) LS.removeItem("gm-safe-lock"); } catch (e) {}
    try { await sb.auth.signOut(); } catch (e) {}
    rawSet.call(LS, SNAP, "{}"); user = null; paintButton(); if (modal) { modal.remove(); modal = null; } say("Your account was deleted"); notify();
  }

  /* used by account-page.js (the "My account" view) */
  window.GMAcct = {
    get user() { return user; }, get plan() { return plan; }, get limit() { return LIMITS[plan] || LIMITS.free; }, get folderLimit() { return S.folderLimit(plan); },
    get status() { return status; }, get ready() { return !!sb || !hasStoredSession(); },
    openSignIn: () => { openModal(); if (!sb) boot().catch(() => {}); },
    syncNow, signOut, downloadData, deleteAccount,
    /* Safe search lock: stored on the account (user_metadata, no database change) */
    async setSafeLock(on) { if (!sb || !user) return "Sign in first"; const r = await sb.auth.updateUser({ data: { safe_lock: !!on } }); if (r.error) return r.error.message; if (r.data && r.data.user) user = r.data.user; return ""; }
  };

  if (hasStoredSession() || new URL(location.href).searchParams.has("code")) boot();
})();
