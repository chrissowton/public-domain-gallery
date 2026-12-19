// Starts Stripe Checkout for a signed-in person. Body: {"interval":"month"|"year"}. Returns {url}.
// Secrets (supabase secrets set ...): STRIPE_SECRET_KEY, STRIPE_PRICE_MONTH, STRIPE_PRICE_YEAR. Optional: SITE_URL (default https://makeyourown.gallery).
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
    const body = await req.json().catch(() => ({}));
    if (body.uk !== true) return json({ ok: false, code: "uk", error: "Membership is for people living in the UK. Please tick the box to confirm you live in the UK." }, 400);
    const price = body.interval === "year" ? env("STRIPE_PRICE_YEAR") : body.interval === "month" ? env("STRIPE_PRICE_MONTH") : "";
    if (!price) return json({ ok: false, error: "Choose monthly or yearly." }, 400);

    const { data: prof } = await sb.from("profiles").select("plan, stripe_customer_id, member_status, member_until, comp_until").eq("user_id", u.user.id).maybeSingle();
    // A free trial or grant does not block paying (it lets a trial holder keep going); only a live Stripe membership does.
    const paying = ["active", "past_due", "cancelling"].includes(prof?.member_status || "") && new Date(prof?.member_until || 0).getTime() > Date.now();
    const handMade = prof?.plan === "supporter" && !prof?.member_status && !prof?.comp_until;   // switched on by hand in the table
    if (paying || handMade) return json({ ok: false, code: "already", error: "You are already a member. Use Manage membership in your account." }, 409);

    let customer = prof?.stripe_customer_id as string | undefined;
    if (!customer) {
      const c = await stripe(env("STRIPE_SECRET_KEY"), "customers", { email: u.user.email, metadata: { user_id: u.user.id } });
      customer = c.id;
      await sb.from("profiles").update({ stripe_customer_id: customer }).eq("user_id", u.user.id);
    }
    const s = await stripe(env("STRIPE_SECRET_KEY"), "checkout/sessions", {
      mode: "subscription", customer, client_reference_id: u.user.id,
      line_items: [{ price, quantity: 1 }],
      billing_address_collection: "required",
      subscription_data: { metadata: { user_id: u.user.id } },
      custom_text: { submit: { message: "Membership is for people living in the United Kingdom: enter a UK billing address, or the payment will be refunded and cancelled. By subscribing you ask for your membership to start now. It renews until you cancel, and you can cancel at any time from your account." } },
      success_url: SITE + "/?member=success", cancel_url: SITE + "/?member=cancel",
    });
    return json({ ok: true, url: s.url });
  } catch (e) {
    console.error(e);
    return json({ ok: false, error: "Could not start checkout. Please try again." }, 500);
  }
});
