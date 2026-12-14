// Run: node scripts/test_screening.mjs
import assert from "assert";
import { dhash, hamming, nearest, parseAi, decide } from "../supabase/functions/screen-upload/lib.mjs";

// a horizontal gradient and a slightly noisy copy hash alike; a vertical-edge picture does not
const W = 90, H = 80, grad = new Uint8Array(W * H), noisy = new Uint8Array(W * H), other = new Uint8Array(W * H);
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  grad[y * W + x] = Math.floor((x / W) * 255);
  noisy[y * W + x] = Math.min(255, Math.max(0, grad[y * W + x] + ((x * 7 + y * 13) % 5) - 2));
  other[y * W + x] = (Math.floor(x / 10) + Math.floor(y / 10)) % 2 ? 230 : 20;
}
const a = dhash(grad, W, H), b = dhash(noisy, W, H), c = dhash(other, W, H);
assert.strictEqual(a.length, 16);
assert.ok(hamming(a, b) <= 4, "near copy: " + hamming(a, b));
assert.ok(hamming(a, c) > 10, "different picture: " + hamming(a, c));
assert.strictEqual(hamming("0000000000000000", "ffffffffffffffff"), 64);
assert.strictEqual(hamming("abc", "abcd"), 64);
assert.deepStrictEqual(nearest(a, [{ id: "X", h: c }, { id: "B1", h: b }]).id, "B1");
assert.strictEqual(nearest(a, [{ id: "X", h: c }]), null);

// parsing is defensive
let ai = parseAi('Sure! {"recommendation":"approve","reasons":["Looks like a child drawing."],"flags":{"famous_artwork":false},"description":"A cat."} done');
assert.strictEqual(ai.recommendation, "approve"); assert.ok(ai.ok);
ai = parseAi("not json"); assert.strictEqual(ai.recommendation, "needs_look"); assert.ok(!ai.ok);
ai = parseAi('{"recommendation":"banana"}'); assert.strictEqual(ai.recommendation, "needs_look");
ai = parseAi('{"recommendation":"approve","flags":{"adult_content":"true"}}'); assert.strictEqual(ai.flags.adult_content, false);

// decisions only ever tighten
const good = parseAi('{"recommendation":"approve","reasons":["ok"],"flags":{}}');
assert.strictEqual(decide(good, null, null).label, "approve");
assert.strictEqual(decide(good, { id: "Q123", d: 2 }, null).label, "needs_look");
assert.strictEqual(decide(good, null, { id: "u1", d: 0 }).label, "needs_look");
const adult = parseAi('{"recommendation":"approve","flags":{"adult_content":true}}');
assert.strictEqual(decide(adult, null, null).label, "reject");
const wm = parseAi('{"recommendation":"approve","flags":{"text_or_watermark":true}}');
assert.strictEqual(decide(wm, null, null).label, "needs_look");
const bad = parseAi("");
assert.strictEqual(decide(bad, null, null).label, "needs_look");
const rej = parseAi('{"recommendation":"reject","reasons":["nudity"],"flags":{}}');
assert.strictEqual(decide(rej, null, null).label, "reject");
console.log("screening tests passed");
