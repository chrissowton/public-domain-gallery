// Run: node scripts/test_account_sync.js
const S = require("../app/account-sync.js"), assert = require("assert");
const D = 864e5, now = 1e12;
// first sign-in: local favourites go up, remote-only ones come down
let r = S.plan({ a: 1 }, {}, { b: { v: 1, t: now - 5, d: 0 } }, now);
assert.deepStrictEqual(Object.keys(r.active).sort(), ["a", "b"]);
// removal on this device is recorded as a tombstone and wins over the older remote entry
r = S.plan({}, { a: 1 }, { a: { v: 1, t: now - 5, d: 0 } }, now);
assert.strictEqual(r.rem.a.d, 1); assert.deepStrictEqual(r.active, {});
// remote deletion from another device removes the unchanged local key
r = S.plan({ a: 1 }, { a: 1 }, { a: { t: now - 5, d: 1 } }, now);
assert.deepStrictEqual(r.active, {});
// remote edit wins over unchanged local copy
r = S.plan({ g: { t: "old" } }, { g: { t: "old" } }, { g: { v: { t: "new" }, t: now - 5, d: 0 } }, now);
assert.strictEqual(r.active.g.t, "new");
// local edit wins over older remote
r = S.plan({ g: { t: "mine" } }, { g: { t: "old" } }, { g: { v: { t: "old" }, t: now - 5, d: 0 } }, now);
assert.strictEqual(r.active.g.t, "mine");
// protected keys (over the plan limit) are not deleted
r = S.plan({}, { x: 1 }, {}, now, new Set(["x"])); assert.ok(!r.rem.x);
// old tombstones are pruned
r = S.plan({}, {}, { z: { t: now - 91 * D, d: 1 } }, now); assert.ok(!("z" in r.rem));
// galleries: gids assigned, limit keeps the first N
const list = ["a", "b", "c", "d"].map((t, i) => ({ title: t, gid: "id" + i }));
const gm = S.galleryMap(list); assert.strictEqual(gm.order.length, 4); assert.strictEqual(S.galleryMap([{ title: "no id" }]).order.length, 0);
const lim = S.limitGalleries(gm, 3); assert.strictEqual(Object.keys(lim.map).length, 3); assert.ok(lim.protectedKeys.has(list[3].gid));
// merge list: local order kept, remote-only appended, deleted dropped, protected kept
const act = { [list[0].gid]: { title: "a2", gid: list[0].gid }, n: { title: "new", gid: "n" } };
const out = S.mergeGalleryList(list, act, lim.protectedKeys, { n: { t: 5 } });
assert.deepStrictEqual(out.map(g => g.title), ["a2", "d", "new"]);
// favourite folders: free limit 3, unlimited for supporters, a painting sits in one folder only
let d = {};
["a", "b", "c"].forEach((n, i) => { d = S.addFolder(d, n, "free", 100 + i, "f" + i); });
assert.strictEqual(Object.keys(d).length, 3); assert.strictEqual(S.addFolder(d, "d", "free", 200, "f9"), null);
assert.strictEqual(Object.keys(S.addFolder(d, "d", "supporter", 200, "f9")).length, 4);
d = S.moveToFolder(d, "p1", "f0"); d = S.moveToFolder(d, "p1", "f1");
assert.deepStrictEqual(d.f0.ids, []); assert.deepStrictEqual(d.f1.ids, ["p1"]);
assert.deepStrictEqual(S.dropFavourite(d, "p1").f1.ids, []);
assert.deepStrictEqual(S.cleanDirs({ x: { name: "x", ids: ["p", "p", 5], o: 1 }, y: { name: "y", ids: ["p", "q"], o: 2 } }), { x: { name: "x", ids: ["p"], o: 1 }, y: { name: "y", ids: ["q"], o: 2 } });
console.log("account sync tests passed");
