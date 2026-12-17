/* Member uploads (Phase 1: private). Needs a signed-in account (account.js exposes window.GMAccount).
   The image is shrunk and re-encoded in the browser (this also removes hidden data such as GPS location), uploaded to a
   private folder, and screened by a server function. Only the member can see it; the site owner reviews it. */
(function () {
  "use strict";
  const A = () => window.GMAccount;
  const TERMS_VERSION = "draft-1";
  const MAX_SIDE = 1600, MAX_SOURCE = 20 * 1048576;
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const $ = (id) => document.getElementById(id);
  let modal = null, busy = false;

  const css = document.createElement("style");
  css.textContent = `#upM{position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;padding:16px}
#upM .box{background:var(--bg2,#1d1a16);color:var(--ink,#f3ece0);border:1px solid var(--line,#3a342b);border-radius:14px;max-width:560px;width:100%;padding:22px;max-height:90vh;overflow:auto}
#upM h2{margin:0 0 6px;font-size:20px}#upM p{margin:8px 0;line-height:1.45;font-size:14px;opacity:.9}#upM .sm{font-size:12px;opacity:.75}
#upM a{color:var(--gilt,#d4af57)}#upM .row{display:flex;flex-direction:column;gap:10px;margin:12px 0}
#upM input[type=text]{min-height:44px;border-radius:8px;border:1px solid var(--line,#3a342b);background:var(--bg,#12100d);color:inherit;padding:0 12px;font-size:15px}
#upM label.chk{display:flex;gap:10px;align-items:flex-start;font-size:14px;line-height:1.4}#upM label.chk input{margin-top:3px;width:20px;height:20px}
#upM .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:12px 0}
#upM .card{border:1px solid var(--line,#3a342b);border-radius:10px;overflow:hidden;background:var(--bg,#12100d)}
#upM .card img{display:block;width:100%;height:110px;object-fit:cover;background:#000}#upM .card div{padding:6px 8px;font-size:12px}
#upM .st{min-height:18px;font-size:13px}`;
  document.head.appendChild(css);

  const label = { screening: "Being checked", pending: "Waiting for review", approved: "Approved", rejected: "Removed: it did not meet the rules" };

  // shrink + re-encode: drops EXIF/GPS and keeps files small
  async function shrink(file) {
    if (!/^image\/(jpeg|png|webp)$/.test(file.type)) throw new Error("Please choose a JPEG, PNG or WebP picture.");
    if (file.size > MAX_SOURCE) throw new Error("That file is over 20 MB. Please choose a smaller one.");
    const url = URL.createObjectURL(file);
    try {
      const img = await new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => rej(new Error("That picture could not be read.")); i.src = url; });
      const k = Math.min(1, MAX_SIDE / Math.max(img.naturalWidth, img.naturalHeight));
      const w = Math.max(1, Math.round(img.naturalWidth * k)), h = Math.max(1, Math.round(img.naturalHeight * k));
      const c = document.createElement("canvas"); c.width = w; c.height = h;
      const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, w, h); g.drawImage(img, 0, 0, w, h);
      const blob = await new Promise((res) => c.toBlob(res, "image/jpeg", 0.85));
      if (!blob) throw new Error("That picture could not be prepared.");
      return blob;
    } finally { URL.revokeObjectURL(url); }
  }

  async function list() {
    const { client, user } = { client: A().client(), user: A().user() };
    const r = await client.from("uploads").select("id,title,status,created_at").order("created_at", { ascending: false });
    if (r.error) throw r.error;
    const rows = r.data || [], urls = {};
    const ok = rows.filter((x) => x.status !== "rejected");
    if (ok.length) {
      const s = await client.storage.from("uploads").createSignedUrls(ok.map((x) => user.id + "/" + x.id + ".jpg"), 3600);
      (s.data || []).forEach((x, i) => { if (x.signedUrl) urls[ok[i].id] = x.signedUrl; });
    }
    return { rows, urls };
  }

  async function open() {
    const a = A();
    if (!a || !a.user()) { if (a) a.say("Sign in first."); return; }
    if (!modal) { modal = document.createElement("div"); modal.id = "upM"; modal.setAttribute("role", "dialog"); modal.setAttribute("aria-modal", "true"); document.body.appendChild(modal); }
    modal.innerHTML = '<div class="box"><h2>My uploads</h2><p>Loading…</p></div>';
    let data;
    try { data = await list(); } catch (e) { modal.innerHTML = '<div class="box"><h2>My uploads</h2><p>Could not load your uploads: ' + esc(e.message || "network problem") + '. Uploads may not be switched on yet.</p><button class="btn" id="upX" type="button">Close</button></div>'; $("upX").onclick = close; return; }
    const limit = a.plan() === "supporter" ? 100 : 10;
    const used = data.rows.filter((r) => r.status !== "rejected").length;
    const cards = data.rows.map((r) => `<div class="card">${data.urls[r.id] ? `<img src="${esc(data.urls[r.id])}" alt="${esc(r.title || "Your upload")}">` : '<div style="height:110px"></div>'}<div><b>${esc(r.title || "Untitled")}</b><br>${esc(label[r.status] || r.status)}<br><button class="btn" data-del="${esc(r.id)}" type="button">Delete</button></div></div>`).join("");
    modal.innerHTML = `<div class="box"><h2>My uploads</h2>
<p>Add your own paintings and drawings. For now they are <b>private: only you can see them</b>. Each one is checked automatically and then by a person.</p>
<p class="sm">${used} of ${limit} images used. Pictures are shrunk to 1600 pixels and stripped of hidden data such as location before upload.</p>
<div class="row"><input type="file" id="upF" accept="image/jpeg,image/png,image/webp" aria-label="Choose a picture">
<input type="text" id="upT" maxlength="80" placeholder="Title (optional)" aria-label="Title">
<label class="chk"><input type="checkbox" id="upC"><span>This is my own work, or I have the right to use it, and I have read the <a href="upload-terms.html" target="_blank" rel="noopener">upload terms</a>.</span></label>
<button class="btn main" id="upGo" type="button">Upload</button></div>
<div class="st" id="upSt" role="status"></div>
<div class="grid">${cards || '<p class="sm">Nothing uploaded yet.</p>'}</div>
<button class="btn" id="upX" type="button">Close</button></div>`;
    $("upX").onclick = close;
    modal.onclick = (e) => { if (e.target === modal) close(); };
    $("upGo").onclick = upload;
    modal.querySelectorAll("[data-del]").forEach((b) => (b.onclick = () => del(b.getAttribute("data-del"))));
  }
  function close() { if (modal) { modal.remove(); modal = null; } }
  const status = (t) => { const e = $("upSt"); if (e) e.textContent = t; };

  async function upload() {
    if (busy) return;
    const f = $("upF").files[0], title = $("upT").value.trim().slice(0, 80);
    if (!f) { status("Choose a picture first."); return; }
    if (!$("upC").checked) { status("Please tick the box to confirm it is your own work."); return; }
    busy = true; $("upGo").disabled = true;
    const sb = A().client(), uid = A().user().id, id = crypto.randomUUID();
    try {
      status("Preparing picture…");
      const blob = await shrink(f);
      status("Uploading…");
      const ins = await sb.from("uploads").insert({ id, user_id: uid, title, own_work_at: new Date().toISOString(), terms_version: TERMS_VERSION });
      if (ins.error) throw ins.error;
      const up = await sb.storage.from("uploads").upload(uid + "/" + id + ".jpg", blob, { contentType: "image/jpeg", upsert: false });
      if (up.error) { await sb.from("uploads").delete().eq("id", id); throw up.error; }
      status("Checking…");
      // the check runs on the server; if it cannot be reached the owner can re-run it from the review page
      sb.functions.invoke("screen-upload", { body: { id } }).catch(() => {});
      status("Uploaded. It is private to you while it is checked."); busy = false;
      setTimeout(open, 900);
    } catch (e) {
      busy = false; const b = $("upGo"); if (b) b.disabled = false;
      status("Could not upload: " + ((e && e.message) || "network problem"));
    }
  }

  async function del(id) {
    if (!confirm("Delete this upload?")) return;
    const sb = A().client(), uid = A().user().id;
    await sb.storage.from("uploads").remove([uid + "/" + id + ".jpg"]);
    const r = await sb.from("uploads").delete().eq("id", id);
    if (r.error) { status("Could not delete: " + r.error.message); return; }
    open();
  }

  // used by "Delete my account": remove every file first (database rows go with the account)
  async function purge() {
    const a = A(); if (!a || !a.user()) return;
    const sb = a.client(), uid = a.user().id;
    const r = await sb.from("uploads").select("id");
    const paths = (r.data || []).map((x) => uid + "/" + x.id + ".jpg");
    if (paths.length) await sb.storage.from("uploads").remove(paths);
  }

  window.GMUploads = { open, purge };

  /* put a "Share-ready uploads" entry on the My account page (account-page.js calls this slot each time it draws) */
  window.GM_ACCT_SLOTS = window.GM_ACCT_SLOTS || {};
  const prev = window.GM_ACCT_SLOTS.uploads;
  window.GM_ACCT_SLOTS.uploads = function (el, acct) {
    if (prev) try { prev(el, acct); } catch (e) {}
    if (!el || !acct || !acct.user || !A()) return;
    const d = document.createElement("div");
    d.className = "ap-card";
    d.innerHTML = '<h4>Pictures uploaded to your account</h4><p>Upload your own paintings and drawings to your account. They are private to you and are checked before anything could ever be shared.</p><div class="ap-btns"><button class="btn main sm" type="button">Open my account uploads</button></div>';
    d.querySelector("button").onclick = open;
    el.appendChild(d);
  };
})();
