/* Membership: locks the 20 member galleries and starts Stripe Checkout. Does nothing unless account-config.js says
   window.GM_MEMBERSHIP = { on: true }. Light protection only: the gallery data stays in the public galleries.json. */
(function () {
  "use strict";
  const C = window.GM_MEMBERSHIP || {};
  const M = (window.GMMembership = { on: !!C.on });
  /* The members' galleries, by title (the free ten are everything else in the original thirty). */
  const LOCKED = new Set(["The Meridian Gallery", "The Brotherhood House", "The Symbolist Gallery", "The Renoir Pavilion", "The Cézanne Studio", "The Degas Rooms",
    "The Pissarro and Sisley Gallery", "The Manet and Morisot Salon", "The Gauguin and Friends Room", "The Portrait Gallery of Europe", "The Harbour Gallery",
    "The Still Life Gallery", "The Paris Nights Gallery", "The Hall of Myth and Faith", "The Country Life Gallery", "The Children's Gallery",
    "The Music and Dance Gallery", "The Animal Gallery", "The Eastern Horizons Gallery", "The Landscape Gallery"]);
  M.LOCKED = LOCKED;
  const A = () => window.GMAccount;
  const isMember = () => !!(A() && A().plan() === "supporter");
  const locked = (title) => M.on && LOCKED.has(title) && !isMember();
  M.isLocked = locked;
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const css = document.createElement("style");
  css.textContent = `.vgc.lk .gcimg{filter:grayscale(1) brightness(.55)}.vgc.lk::before{background:#777}
.vgc.lk .gcm b{background:var(--gilt,#d4ab55);color:#15130f;border-radius:999px;padding:4px 12px}
#memBan{display:flex;gap:12px;align-items:center;flex-wrap:wrap;background:var(--bg2,#1e1b16);border:1px solid var(--gilt,#d4ab55);border-radius:12px;padding:10px 16px;margin:0 0 14px}
#memBan span{flex:1;min-width:220px}
#memM{position:fixed;inset:0;z-index:9998;background:rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;padding:16px}
#memM .box{background:var(--bg2,#1d1a16);color:var(--ink,#f3ece0);border:1px solid var(--line,#3a342b);border-radius:14px;max-width:440px;width:100%;padding:22px;max-height:90vh;overflow:auto}
#memM h2{margin:0 0 6px;font-size:21px}#memM p{margin:8px 0;line-height:1.45;font-size:14px}
#memM .th{display:flex;gap:6px;margin:10px 0}#memM .th span{flex:1;height:70px;background-size:cover;background-position:center;border-radius:4px}
#memM label.pl{display:flex;gap:10px;align-items:center;border:1px solid var(--line,#3a342b);border-radius:10px;padding:12px;margin:8px 0;min-height:48px;cursor:pointer}
#memM label.pl input{width:20px;height:20px}#memM .row{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}#memM .st{min-height:20px;font-size:13px;color:var(--gilt,#d4ab55)}
@media(max-width:640px){#memM{align-items:flex-end;padding:0}#memM .box{border-radius:14px 14px 0 0;max-width:none}}`;
  document.head.appendChild(css);

  function close() { const m = document.getElementById("memM"); if (m) m.remove(); }
  function modal(html) {
    close();
    const m = document.createElement("div"); m.id = "memM"; m.setAttribute("role", "dialog"); m.setAttribute("aria-modal", "true");
    m.innerHTML = `<div class="box">${html}</div>`;
    m.addEventListener("click", (e) => { if (e.target === m) close(); });
    document.body.appendChild(m);
    const f = m.querySelector("button,input"); if (f) f.focus();
    return m;
  }
  const thumbs = (title) => {
    try { const P = window.GMPage, BY = P.by(), TH = P.th(), g = P.starters().find((x) => x.title === title); if (!g) return ""; const ids = g.rooms.flatMap((r) => r.items).filter((id) => BY[id]);
      const n = Math.floor(ids.length / 3); return `<div class="th">${[ids[0], ids[n], ids[2 * n]].filter(Boolean).map((id) => `<span style="background-image:url('${TH[id] || ""}')"></span>`).join("")}</div>`; } catch (e) { return ""; }
  };

  async function call(fn, body) {
    const sb = A() && A().client(); if (!sb) throw new Error("Sign in first.");
    const r = await sb.functions.invoke(fn, { body: body || {} });
    const d = r.data || {};
    if (r.error && !d.error) throw new Error("Something went wrong. Please try again.");
    if (!d.ok) throw new Error(d.error || "Something went wrong. Please try again.");
    return d;
  }

  const track = (n, p) => { try { window.gmTrack && window.gmTrack(n, p); } catch (e) {} };
  M.join = function (title) {
    track("Join clicked");
    if (!M.on) { modal(`<h2>Membership is opening soon</h2><p>You can't join yet. See <a href="membership.html">what membership includes</a>.</p><div class="row"><button class="btn" type="button" id="memX">Close</button></div>`).querySelector("#memX").onclick = close; return; }
    const user = A() && A().user();
    const m = modal(`<h2>${title ? esc(title) + " is for members" : "Become a member"}</h2>${title ? thumbs(title) : ""}
<p>Members can visit all the curated galleries, save up to 50 galleries, keep up to 100 of their own pictures, and use ✨ Add text, which writes a room board for you. Everything that is free stays free. <a href="membership.html">What's included</a></p>
<label class="pl"><input type="radio" name="memI" value="year" checked><span><b>£19.99 a year</b><br><small>about two months free</small></span></label>
<label class="pl"><input type="radio" name="memI" value="month"><span><b>£1.99 a month</b></span></label>
<label class="pl"><input type="checkbox" id="memUK"><span>I live in the United Kingdom and will pay with a UK billing address. <small>Membership is UK only for now. The free parts of the site are open to everyone.</small></span></label>
<p><small>Renews automatically until you cancel. Cancel any time from your account; you keep your membership to the end of the period you paid for. If you change your mind, ask within 14 days of your first payment for a full refund (<a href="about.html#membership" target="_blank" rel="noopener">details</a>). Payment is taken by Stripe.</small></p>
<div class="st" id="memSt" role="status"></div>
<div class="row"><button class="btn main" type="button" id="memGo">${user ? "Continue to payment" : "Sign in to continue"}</button><button class="btn" type="button" id="memX">Not now</button></div>`);
    m.querySelector("#memX").onclick = close;
    m.querySelector(".row").insertAdjacentHTML("afterend", M.redeemHtml()); M.wireRedeem(m);
    m.querySelector("#memGo").onclick = async () => {
      const st = m.querySelector("#memSt");
      if (!A() || !A().user()) { close(); if (window.GMAcct) GMAcct.openSignIn(); return; }
      if (!m.querySelector("#memUK").checked) { st.textContent = "Please tick the box to confirm you live in the UK. Membership is UK only for now."; return; }
      track("Join checkout"); st.textContent = "Opening payment…"; m.querySelector("#memGo").disabled = true;
      try { const d = await call("create-checkout", { interval: m.querySelector("input[name=memI]:checked").value, uk: true }); location.href = d.url; }
      catch (e) { st.textContent = e.message; m.querySelector("#memGo").disabled = false; }
    };
  };
  M.manage = async function () {
    try { const d = await call("create-portal"); location.href = d.url; } catch (e) { if (A()) A().say(e.message); }
  };
  /* Redeem box: a code box for free trials and members' codewords. Shared by the Join dialog and My account. */
  const fmtDate = (x) => new Date(x).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
  M.redeemHtml = () => `<div class="rd"><label for="rdIn"><b>Have a code?</b></label><div class="rdrow"><input id="rdIn" type="text" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="GALL-XXXX-XXXX-XXXX" maxlength="40"><button class="btn" type="button" id="rdGo">Redeem</button></div><div class="st" id="rdSt" role="status"></div></div>`;
  M.wireRedeem = (root, done) => {
    const go = root.querySelector("#rdGo"), inp = root.querySelector("#rdIn"), st = root.querySelector("#rdSt"); if (!go) return;
    const run = async () => {
      if (!A() || !A().user()) { close(); if (window.GMAcct) GMAcct.openSignIn(); return; }
      if (!inp.value.trim()) { st.textContent = "Type or paste your code first."; return; }
      go.disabled = true; st.textContent = "Checking…";
      try {
        const r = await A().client().rpc("redeem_code", { p_code: inp.value });
        const d = r.data || {};
        if (r.error || !d.ok) { st.textContent = d.error || "Something went wrong. Please try again."; go.disabled = false; return; }
        track("Code redeemed");
        await A().refreshPlan();
        const msg = d.kind === "permanent" ? "Welcome! Your free membership is on, with no end date." : "Welcome! Your free membership is on until " + fmtDate(d.until) + ".";
        close(); A().say(msg); redrawNow();
      } catch (e) { st.textContent = "Something went wrong. Please try again."; go.disabled = false; }
      if (done) done();
    };
    go.onclick = run; inp.addEventListener("keydown", (e) => { if (e.key === "Enter") run(); });
  };
  const redrawNow = () => { try { GMPage.renderVisit(); } catch (e) {} try { window.dispatchEvent(new Event("gm-plan")); } catch (e) {} };
  css.textContent += `#memM .rd{margin:14px 0 4px;padding-top:12px;border-top:1px solid var(--line,#3a342b)}#memM .rdrow,.ap-slot .rdrow{display:flex;gap:8px;margin-top:6px}
.rdrow input{flex:1;min-width:0;padding:10px;border-radius:8px;border:1px solid var(--line,#3a342b);background:var(--bg,#15130f);color:inherit;font:inherit;letter-spacing:.06em;text-transform:uppercase}`;
  if (!M.on) return;

  /* ----- grid: padlocks, banner ----- */
  function decorate() {
    if (!window.GMPage) return;
    document.querySelectorAll("#vGrid .vgc[data-g]").forEach((b) => {
      const g = GMPage.starters()[+b.dataset.g]; if (!g || !locked(g.title)) return;
      b.classList.add("lk"); b.setAttribute("aria-label", g.title + ", members only. Unlock.");
      const t = b.querySelector(".gcm b"); if (t) t.textContent = "🔒 Unlock";
    });
    let ban = document.getElementById("memBan"); const grid = document.getElementById("vGrid");
    if (isMember()) { if (ban) ban.remove(); return; }
    if (!ban && grid) { ban = document.createElement("div"); ban.id = "memBan"; grid.parentNode.insertBefore(ban, grid); }
    if (ban) { ban.innerHTML = `<span>10 galleries are free. Join for £1.99 a month to walk through them all.</span><button class="btn main" type="button" id="memBanB">Join</button>`; ban.querySelector("button").onclick = () => M.join(); }
  }
  /* hooks called by index.html: renderVisit, openGV and useGallery */
  M.afterVisit = decorate;
  M.blocks = (title) => { if (!locked(title)) return false; M.join(title); return true; };
  document.addEventListener("click", (e) => {   /* a locked card opens the dialog (openGV also checks, this is the belt) */
    const b = e.target.closest && e.target.closest("#vGrid .vgc.lk"); if (!b) return;
    e.stopPropagation(); e.preventDefault(); M.join(GMPage.starters()[+b.dataset.g].title);
  }, true);
  const redraw = () => { try { GMPage.renderVisit(); } catch (e) {} };
  setTimeout(redraw, 0);

  /* ----- coming back from Stripe ----- */
  const q = new URLSearchParams(location.search).get("member");
  if (q) {
    history.replaceState(null, "", location.pathname + location.hash);
    if (q === "success") {
      let tries = 0; const tick = async () => {
        if (!A() || !A().user()) { if (++tries < 15) return setTimeout(tick, 1000); return; }
        const p = await A().refreshPlan();
        if (p === "supporter") { A().say("Welcome, member! Every gallery is now open."); redraw(); } else if (++tries < 12) setTimeout(tick, 2000);
        else A().say("Payment received. Your membership can take a minute to appear: reload the page shortly.");
      }; setTimeout(tick, 1500);
    }
  }

  /* ----- Membership section on the My account page ----- */
  window.GM_ACCT_SLOTS = window.GM_ACCT_SLOTS || {};
  const prevSlot = window.GM_ACCT_SLOTS.membership;
  window.GM_ACCT_SLOTS.membership = function (el, acct) {
    if (prevSlot) try { prevSlot(el, acct); } catch (e) {}
    if (!el) return;
    if (!M.on) { el.innerHTML = '<h4>Your plan</h4><p class="sub">Membership is opening soon. <a href="membership.html">See what it includes</a>.</p>'; return; }
    const info = (A() && A().member && A().member()) || {};
    const mem = isMember();
    const when = info.until ? fmtDate(info.until) : "";
    const comp = info.comp;
    const perks = "Every gallery is open to you, with up to 50 saved galleries, 100 uploads and 300 ✨ Add text room boards a month.";
    if (mem && comp && !info.paying) {   /* free membership: nothing to manage with Stripe */
      el.innerHTML = `<span class="ap-chip">MEMBER</span><h4>Your free membership</h4><p class="sub">${perks} ${comp.kind === "permanent" ? "It has no end date." : "It runs until " + fmtDate(comp.until) + ". After that you can join for £1.99 a month or £19.99 a year, and everything you have made stays yours."}</p>${comp.kind === "permanent" ? "" : '<div class="ap-btns"><button class="btn main" type="button" data-mj>Become a paying member</button></div>'}`;
    } else {
      el.innerHTML = mem
        ? `<span class="ap-chip">MEMBER</span><h4>Your membership</h4><p class="sub">${perks}${when ? " " + (info.status === "cancelling" ? "Ends on " : "Renews on ") + when + "." : ""}</p><div class="ap-btns"><button class="btn main" type="button" data-mm>Manage membership</button></div><p class="sub">Manage lets you change card, switch monthly or yearly, see receipts or cancel.</p>`
        : `<h4>Your plan: free</h4><p class="sub">10 galleries are open, with up to 3 saved galleries. Members get every gallery and bigger allowances for £1.99 a month or £19.99 a year.</p><div class="ap-btns"><button class="btn main" type="button" data-mj>Become a member</button> <a class="btn" href="membership.html">What members get</a></div>`;
    }
    if (!mem || (comp && !info.paying && comp.kind !== "permanent")) { el.insertAdjacentHTML("beforeend", M.redeemHtml()); M.wireRedeem(el); }
    const j = el.querySelector("[data-mj]"); if (j) j.onclick = () => M.join();
    const m = el.querySelector("[data-mm]"); if (m) m.onclick = () => M.manage();
  };
  window.addEventListener("gm-plan", redraw);
  window.addEventListener("gm-account", redraw);
})();
