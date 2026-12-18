// Cancels the signed-in person's Stripe subscription(s) at once. The page calls this before "Delete my account",
// so a deleted account is never billed again. Secrets: STRIPE_SECRET_KEY.
import { createClient } from "npm:@supabase/supabase-js@2";
import { CORS, json, stripe } from "../_shared/stripe.mjs";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const sb = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ error: "POST only" }, 405);
  try {
    const jwt = (req.headers.get("Authorization") || "").replace(/^Bearer /i, "");
    const { data: u } = await sb.auth.getUser(jwt);
    if (!u?.user) return json({ ok: false, error: "Please sign in first." }, 401);
    const { data: prof } = await sb.from("profiles").select("stripe_customer_id").eq("user_id", u.user.id).maybeSingle();
    let n = 0;
    if (prof?.stripe_customer_id) {
      const key = env("STRIPE_SECRET_KEY");
      const subs = await stripe(key, "subscriptions", { customer: prof.stripe_customer_id, status: "all", limit: 20 }, "GET");
      for (const s of subs.data || []) if (!["canceled", "incomplete_expired"].includes(s.status)) { await stripe(key, "subscriptions/" + s.id, null, "DELETE"); n++; }
    }
    return json({ ok: true, cancelled: n });
  } catch (e) {
    console.error(e);
    return json({ ok: false, error: "Could not cancel your membership, so your account was not deleted. Please try again, or use Manage membership first." }, 500);
  }
});
