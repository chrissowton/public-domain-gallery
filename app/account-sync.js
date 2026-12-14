/* Account sync: pure merge logic, no DOM and no network (tested in Node: scripts/test_account_sync.js).
   Each synced kind (favs, favgal, gals, studio) is a map key -> value on this device and, on the server,
   a record key -> {v: value, t: time in ms, d: 1 when deleted}. Newest time wins per key. */
(function (root) {
  const J = JSON.stringify;
  const TOMB_MS = 90 * 864e5;

  /* local: keys this device holds that may be synced; snap: what this device last synced;
     rem: the server record; protectedKeys: held locally but not synced (plan limit), never treated as deleted */
  function plan(local, snap, rem, now, protectedKeys) {
    const out = Object.assign({}, rem || {});
    protectedKeys = protectedKeys || new Set();
    for (const k in local) {
      if (!(k in snap) || J(local[k]) !== J(snap[k])) out[k] = { v: local[k], t: now, d: 0 };
    }
    for (const k in snap) {
      if (!(k in local) && !protectedKeys.has(k)) out[k] = { t: now, d: 1 };
    }
    for (const k in out) if (out[k].d && now - out[k].t > TOMB_MS) delete out[k];
    const active = {};
    for (const k in out) if (!out[k].d) active[k] = out[k].v;
    return { rem: out, active };
  }

  /* galleries are keyed by the gid the page gives each one; any without a gid are left alone */
  function galleryMap(list) {
    const map = {}, order = [];
    list.forEach((g) => {
      if (!g || typeof g !== "object" || !g.gid) return;
      map[g.gid] = g; order.push(g.gid);
    });
    return { map, order };
  }

  /* first `limit` galleries sync; the rest stay on this device only */
  function limitGalleries(gm, limit) {
    const keep = gm.order.slice(0, limit), map = {};
    keep.forEach((k) => (map[k] = gm.map[k]));
    return { map, protectedKeys: new Set(gm.order.slice(limit)) };
  }

  /* new local gallery list after a merge: keep local order, drop deleted, append remote-only newest last */
  function mergeGalleryList(list, active, protectedKeys, remRec) {
    const seen = new Set(), out = [];
    list.forEach((g) => {
      if (!g) return;
      if (!g.gid) { out.push(g); return; }
      seen.add(g.gid);
      if (protectedKeys.has(g.gid)) out.push(g);
      else if (g.gid in active) out.push(active[g.gid]);
    });
    Object.keys(active).filter((k) => !seen.has(k)).sort((a, b) => ((remRec[a] || {}).t || 0) - ((remRec[b] || {}).t || 0)).forEach((k) => out.push(active[k]));
    return out;
  }

  const setToMap = (a) => { const m = {}; (Array.isArray(a) ? a : []).forEach((x) => { if (typeof x === "string") m[x] = 1; }); return m; };

  const api = { plan, galleryMap, limitGalleries, mergeGalleryList, setToMap, TOMB_MS };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.GMSync = api;
})(typeof window !== "undefined" ? window : globalThis);
