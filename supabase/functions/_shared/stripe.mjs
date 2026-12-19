// Shared by create-checkout, create-portal and stripe-webhook. No Stripe SDK: plain fetch, so there is nothing to install.
export const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
export const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, "Content-Type": "application/json" } });

/* Stripe wants form encoding with brackets: {a:{b:1},c:[{d:2}]} -> a[b]=1&c[0][d]=2 */
export function form(obj, prefix = "", out = []) {
  for (const [k, v] of Object.entries(obj)) {
    if (v === undefined || v === null) continue;
    const key = prefix ? `${prefix}[${k}]` : k;
    if (Array.isArray(v)) v.forEach((x, i) => (typeof x === "object" ? form(x, `${key}[${i}]`, out) : out.push([`${key}[${i}]`, String(x)])));
    else if (typeof v === "object") form(v, key, out);
    else out.push([key, String(v)]);
  }
  return prefix ? out : new URLSearchParams(out).toString();
}

export async function stripe(secret, path, body, method = "POST") {
  const get = method === "GET";
  const r = await fetch("https://api.stripe.com/v1/" + path + (get && body ? "?" + form(body) : ""), {
    method,
    headers: { Authorization: "Bearer " + secret, "Content-Type": "application/x-www-form-urlencoded" },
    body: get || method === "DELETE" || !body ? undefined : form(body),
  });
  const j = await r.json();
  if (!r.ok) throw new Error("Stripe " + r.status + " " + (j.error && j.error.message));
  return j;
}

const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
export async function hmac(secret, text) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return hex(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(text)));
}

/* Stripe-Signature: t=123,v1=abc,v1=def  -> true when one v1 matches HMAC(secret, `${t}.${rawBody}`) and t is recent */
export async function verifySignature(raw, header, secret, now = Date.now() / 1000, tolerance = 300) {
  const parts = String(header || "").split(",").map((s) => s.split("="));
  const t = (parts.find((p) => p[0] === "t") || [])[1];
  const sigs = parts.filter((p) => p[0] === "v1").map((p) => p[1]);
  if (!t || !sigs.length || Math.abs(now - Number(t)) > tolerance) return false;
  const want = await hmac(secret, `${t}.${raw}`);
  return sigs.some((s) => s.length === want.length && [...s].reduce((d, c, i) => d | (c.charCodeAt(0) ^ want.charCodeAt(i)), 0) === 0);
}

/* What a subscription object means for the profile row. */
export function subscriptionPatch(sub, nowSec = Date.now() / 1000) {
  const item = (sub.items && sub.items.data && sub.items.data[0]) || {};
  const end = sub.current_period_end || item.current_period_end || null;
  const interval = (item.price && item.price.recurring && item.price.recurring.interval) || (item.plan && item.plan.interval) || null;
  const until = end ? new Date(end * 1000).toISOString() : null;
  const live = ["active", "trialing"].includes(sub.status);
  const grace = sub.status === "past_due" && end && end > nowSec;     // card failed: keep access to the end of the paid period while Stripe retries
  if (live || grace) {
    return { plan: "supporter", member_until: until, member_interval: interval === "year" || interval === "month" ? interval : null,
      member_status: sub.status === "past_due" ? "past_due" : sub.cancel_at_period_end ? "cancelling" : "active" };
  }
  return { plan: "free", member_until: until, member_interval: null, member_status: null };
}

/* UK only at launch (EU VAT, see docs/membership-setup.md): the billing country the person typed at Checkout must be GB. */
export const isUKSession = (session) => {
  const c = session && session.customer_details && session.customer_details.address && session.customer_details.address.country;
  return c === "GB";
};

/* A completed one-off Share pass checkout -> what to record, or null when this session is not a Share pass (e.g. a membership). */
export function passFromSession(s) {
  const m = (s && s.metadata) || {};
  if (!s || s.mode !== "payment" || m.kind !== "share_pass") return null;
  const user = m.user_id || s.client_reference_id;
  const gid = String(m.gid || "").slice(0, 40);
  if (!user || !gid) return null;
  return { user, gid, title: String(m.title || "").slice(0, 80), session: s.id, pi: typeof s.payment_intent === "string" ? s.payment_intent : (s.payment_intent && s.payment_intent.id) || "", amount: Number.isInteger(s.amount_total) ? s.amount_total : null, paid: s.payment_status === "paid" };
}
