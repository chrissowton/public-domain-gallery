// Opens Stripe's customer portal (cancel, switch plan, update card, invoices) for a signed-in member. Returns {url}.
// Secrets: STRIPE_SECRET_KEY. Optional: SITE_URL.
import { createClient } from "npm:@supabase/supabase-js@2";
import { CORS, json, stripe } from "../_shared/stripe.mjs";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const sb = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
const SITE = env("SITE_URL", "https://makeyourown.gallery").replace(/\/$/, "");

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ error: "POST only" }, 405);
  try {
    const jwt = (req.headers.get("Authorization") || "").replace(/^Bearer /i, "");
    const { data: u } = await sb.auth.getUser(jwt);
    if (!u?.user) return json({ ok: false, error: "Please sign in first." }, 401);
    const { data: prof } = await sb.from("profiles").select("stripe_customer_id").eq("user_id", u.user.id).maybeSingle();
    if (!prof?.stripe_customer_id) return json({ ok: false, error: "No membership found for this account." }, 404);
    const s = await stripe(env("STRIPE_SECRET_KEY"), "billing_portal/sessions", { customer: prof.stripe_customer_id, return_url: SITE + "/" });
    return json({ ok: true, url: s.url });
  } catch (e) {
    console.error(e);
    return json({ ok: false, error: "Could not open the membership page. Please try again." }, 500);
  }
});
