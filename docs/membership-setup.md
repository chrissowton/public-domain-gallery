# Membership (Stripe): setup

Nothing here is live until `window.GM_MEMBERSHIP = { on: true }` in `app/account-config.js`. Until then the site behaves exactly as before. Do these steps in order. They use Stripe **live** mode with your existing company account, so the end-to-end check at the bottom is one real £1.99 payment that you then refund.

## 1. Database
Supabase > SQL editor > paste all of `supabase/membership.sql` > Run. Safe to re-run.

## 2. Secrets
Supabase > Edge Functions > Secrets (or `supabase secrets set`):
- `STRIPE_SECRET_KEY`: Stripe > Developers > API keys > a **restricted** key is best (write access to Customers, Checkout Sessions and Customer portal sessions). Never paste it in chat or the repo.
- `STRIPE_PRICE_MONTH` = `price_1Uo40PPYyHW4NC5r2y41vWu8`
- `STRIPE_PRICE_YEAR` = `price_1Uo40tPYyHW4NC5rJWhr0f1q`
- `STRIPE_WEBHOOK_SECRET`: from step 4.
- Optional `SITE_URL` (default `https://makeyourown.gallery`).

## 3. Deploy the functions
```
supabase functions deploy create-checkout
supabase functions deploy create-portal
supabase functions deploy stripe-webhook --no-verify-jwt
```
The webhook has no sign-in: Stripe's signature on the body is its check.

## 4. Stripe webhook
Developers > Webhooks > Add endpoint: `https://<project-ref>.supabase.co/functions/v1/stripe-webhook`, events `checkout.session.completed`, `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted`. Copy the signing secret into `STRIPE_WEBHOOK_SECRET`. Because your Stripe account serves another project, give this endpoint only these events; other projects' events won't reach it.

## 5. Customer portal
Settings > Billing > Customer portal: allow cancelling (at end of period), switching monthly/yearly, updating the card, invoice history. These settings are shared by the whole Stripe account.

## 6. Switch on
Set `on: true`, merge, and run Deploy to Hostinger.

## Check it end to end
1. Sign in with a test email, open Visit galleries: 20 galleries show a padlock, 14 are open.
2. Tap a locked one > Join > choose monthly > pay £1.99 with a real card.
3. You return to the site and the padlocks vanish within a few seconds. In Supabase `profiles` shows `plan = supporter` and a `member_until` date.
4. Account menu > Manage membership > cancel. The status becomes `cancelling`; access stays to the end of the period.
5. Refund the payment in Stripe. (A full refund does not cancel automatically yet: cancel the subscription as well.)

## What is not built yet
- **Delete my account** doesn't yet cancel the Stripe subscription. A deleted member would keep being billed, so do not launch without this.
- **Refund handling:** refunding does not lock the account by itself.
- **Locks are light:** the galleries' data is still in the public `galleries.json`, as agreed. Room presets in the designer still list locked galleries' rooms.
- **UK only:** the Join dialog needs a tick ("I live in the UK"), the payment page says so, and the webhook cancels and refunds any checkout whose billing country is not GB. Stripe can't restrict the country box itself, so a non-UK buyer is charged and then refunded within seconds. Test this with a non-UK billing address on a real card or ask a friend abroad.
- **Terms of membership** and the privacy-notice update aren't written.
- **The four large galleries** (Atlas, East and West, Paint Ink and Gold, The Human Comedy) are open to everyone until decided.
- Webhook events can in theory arrive out of order; the period-end date limits the damage.

Tests: `node scripts/test_stripe_lib.mjs` (signature check and plan rules).
