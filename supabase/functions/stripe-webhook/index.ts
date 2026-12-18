// Stripe calls this (and only Stripe: the signature on the raw body is the check). Deploy with --no-verify-jwt.
// Secrets: STRIPE_WEBHOOK_SECRET. Events to send: checkout.session.completed, customer.subscription.created/updated/deleted, charge.refunded.
import { createClient } from "npm:@supabase/supabase-js@2";
import { verifySignature, subscriptionPatch, isUKSession, stripe } from "../_shared/stripe.mjs";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const sb = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
const ok = (t = "ok") => new Response(t, { status: 200 });

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("POST only", { status: 405 });
  const raw = await req.text();
  if (!(await verifySignature(raw, req.headers.get("Stripe-Signature") || "", env("STRIPE_WEBHOOK_SECRET")))) return new Response("bad signature", { status: 400 });
  const ev = JSON.parse(raw);
  try {
    const { error: dup } = await sb.from("stripe_events").insert({ event_id: ev.id, type: ev.type });
    if (dup) return dup.code === "23505" ? ok("duplicate") : new Response("db", { status: 500 });   // already applied

    const o = ev.data.object;
    if (ev.type === "checkout.session.completed") {
      if (o.client_reference_id && o.customer) await sb.from("profiles").update({ stripe_customer_id: o.customer }).eq("user_id", o.client_reference_id);
      if (!isUKSession(o) && o.subscription) {
        // UK only at launch: cancel at once and refund the latest payment, then lock the account again.
        const key = env("STRIPE_SECRET_KEY");
        await stripe(key, "subscriptions/" + o.subscription, null, "DELETE");
        const ch = await stripe(key, "charges", { customer: o.customer, limit: 1 }, "GET");
        if (ch.data && ch.data[0] && !ch.data[0].refunded) await stripe(key, "refunds", { charge: ch.data[0].id });
        if (o.client_reference_id) await sb.from("profiles").update({ plan: "free", member_status: null, member_interval: null }).eq("user_id", o.client_reference_id);
        console.warn("non-UK sign-up refunded and cancelled", o.id);
      }
    } else if (ev.type === "charge.refunded") {
      // A full refund ends the membership now: cancel the customer's subscriptions and lock the account (partial refunds change nothing).
      if (o.customer && o.amount_refunded >= o.amount) {
        const key = env("STRIPE_SECRET_KEY");
        const subs = await stripe(key, "subscriptions", { customer: o.customer, status: "all", limit: 20 }, "GET");
        for (const x of subs.data || []) if (!["canceled", "incomplete_expired"].includes(x.status)) await stripe(key, "subscriptions/" + x.id, null, "DELETE");
        await sb.from("profiles").update({ plan: "free", member_status: null, member_interval: null }).eq("stripe_customer_id", o.customer);
      }
    } else if (/^customer\.subscription\.(created|updated|deleted)$/.test(ev.type)) {
      const patch = ev.type.endsWith("deleted") ? { plan: "free", member_status: null, member_interval: null } : subscriptionPatch(o);
      let q = sb.from("profiles").update(patch);
      q = o.metadata?.user_id ? q.eq("user_id", o.metadata.user_id) : q.eq("stripe_customer_id", o.customer);
      const { error } = await q;
      if (error) throw error;
    }
    return ok();
  } catch (e) {
    console.error(e);
    await sb.from("stripe_events").delete().eq("event_id", ev.id);   // let Stripe retry
    return new Response("error", { status: 500 });
  }
});
