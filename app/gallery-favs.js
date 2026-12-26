/* Favourite counts for the ready-made galleries (supabase/feedback.sql).
   Everyone sees the counts. Only signed-in people are counted (one vote each); other people's favourites stay in their browser.
   The page keeps its own list in localStorage "gm-favgal"; this file sends that list to the server when it changes or after sign-in. */
(function () {
  "use strict";
  var C = window.GM_ACCOUNT;
  if (!C || !C.url || !C.anonKey) return;
  var counts = {}, timer = null, KEY = "gm-favgal", LS = window.localStorage;
  /* only the ready-made galleries are counted, not people's own galleries that happen to share a title */
  var isReady = function (k) { try { return STARTERS.some(function (g) { return g.title === k; }); } catch (e) { return false; } };
  var count = function (k) { return isReady(k) ? counts[k] || 0 : 0; };
  var label = function (n) { return n > 0 ? n + (n === 1 ? " favourite" : " favourites") : ""; };
  window.GMFavs = { count: count, label: label };

  function redraw() {
    try { if (typeof renderVisit === "function") renderVisit(); } catch (e) {}
    try { if (typeof updWalkFav === "function") updWalkFav(); } catch (e) {}
  }
  function load() {
    fetch(C.url + "/rest/v1/rpc/gallery_fav_counts", { method: "POST", headers: { apikey: C.anonKey, Authorization: "Bearer " + C.anonKey, "Content-Type": "application/json" }, body: "{}" })
      .then(function (r) { return r.ok ? r.json() : []; })
      .then(function (rows) { var m = {}; (rows || []).forEach(function (x) { m[x.gkey] = Number(x.n) || 0; }); counts = m; redraw(); })
      .catch(function () {});
  }
  function mine() { try { return JSON.parse(LS.getItem(KEY) || "[]"); } catch (e) { return []; } }
  function push() {
    var A = window.GMAccount, sb = A && A.client && A.client();
    if (!sb || !A.user()) return;
    sb.rpc("sync_gallery_favs", { keys: mine().filter(isReady) }).then(function (r) { if (!r.error) load(); });
  }
  function later() { clearTimeout(timer); timer = setTimeout(push, 1500); }

  var rawSet = Storage.prototype.setItem;
  Storage.prototype.setItem = function (k) {
    var r = rawSet.apply(this, arguments);
    if (this === LS && k === KEY) later();
    return r;
  };
  window.addEventListener("gm-account", later);   /* signed in or out: send the current list once */
  load();
})();
