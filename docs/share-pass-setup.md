# Share pass: setup (one-off £1.49 per gallery)

A Share pass is a one-off Stripe payment (not a subscription) for ONE gallery. For 12 months it gives that gallery a link name (the same system as members' link names) and 10 ✨ Add text writes. Nothing is visible on the site until the last step (`pass_enabled = 1`), so you can do the steps in order and deploy the page first.

## What it does
- First time someone who is not a member presses **Share** on a gallery, a pop-up offers the pass (and membership, £1.99/month or £19.99/year, as the alternative). Once per gallery per browser, remembered in `localStorage` (`gm-sp-seen:<gallery id>`). Members and holders of a live pass never see it. The Share window always shows a "Get a Share pass" button for non-members.
- With a pass: the Share window lets that gallery claim a link name; ✨ Add text works for that gallery until its 10 writes are used.
- Why 10 writes: a gallery has a handful of rooms, so one board per room plus a few rewrites fits. Each write costs a fraction of a penny (Haiku), against £1.49 less about 25p Stripe fees, so the worst case per pass is pennies. The site-wide daily cap (500) and per-minute cap still apply. Change it in `ai_limits.pass_ai` (affects passes bought after the change).
- Link life: 12 months from purchase, then the same 30-day grace members get; the name is released 90 days after expiry. Buying again in the last 30 days adds 12 months to the end date.
- Interaction with membership: members never buy one (checkout refuses). A pass holder who joins uses the membership allowance first (the pass is then a spare); if membership lapses, that gallery's link keeps working until the pass ends. A lapsed pass behaves like a lapsed membership.
- Refunds: a full refund (or a dispute) revokes the pass at once and the link stops. A refunded pass never touches membership.
- Account deletion: passes and their usage rows are deleted with the account (`on delete cascade`). There is no Stripe subscription to cancel.
- Abuse limits: UK billing address only (non-UK payments are refunded automatically), one live pass per gallery, at most 20 live passes per person (`pass_max_active`), banned accounts cannot buy, two refunded passes block further purchases, 10 link names per person as for members, and the existing Add text limits (per minute, site per day, kill switch `enabled`).

## 1. Stripe product
Stripe Dashboard > Product catalogue > Add product: **Share pass**, one-off price **£1.49 GBP**. Copy the price id (`price_...`). Use test mode first.

## 2. SQL
Supabase > SQL editor > paste all of `supabase/sharepass.sql` > Run. Needs `schema.sql`, `uploads.sql`, `membership.sql`, `ai_boards.sql` and `sharenames.sql` already run. Safe to re-run. It adds the `share_passes` table, the three `pass_*` rows in `ai_limits` (with `pass_enabled` = 0), and replaces `claim_share_name`, `get_share_code` and `share_name_sweep` so a live pass counts like membership for that one gallery.

## 3. Secret and function deploys
```
supabase link --project-ref yjhbxieajolftawomvac
supabase secrets set STRIPE_PRICE_PASS=price_...
supabase functions deploy create-checkout
supabase functions deploy stripe-webhook --no-verify-jwt
supabase functions deploy write-board
```
Membership checkout is unchanged (the same function; the pass is a separate branch). Deploy the SQL BEFORE the functions.

## 4. Stripe webhook events
Stripe Dashboard > Developers > Webhooks > your existing endpoint > add these events to the ones already there: `checkout.session.async_payment_succeeded` and `charge.dispute.created` (`checkout.session.completed` and `charge.refunded` are already sent). No new endpoint or secret.

## 5. Publish the page
Merge the PR so `app/sharepass.js` and the other app changes deploy. With `pass_enabled = 0` nothing shows.

## 6. Switch it on
Supabase > Table editor > `ai_limits` > set `pass_enabled` to **1**. Set it back to 0 to hide the offer at once (existing passes keep working).

## 7. Try it (test mode first)
1. Signed in as a non-member, open a gallery, press Share: the pop-up appears once. Tick the UK box, pay with card `4242 4242 4242 4242` and a GB billing address.
2. Back on the site you get "Share pass ready". Press Share, choose a link name, open `makeyourown.gallery/<name>` in a private window.
3. In a room, ✨ Add text works 10 times, then says the pass has used its writes (`ai_usage.pass_id` shows each one).
4. Refund the payment in Stripe: the link stops and My account shows the pass as refunded.
5. A non-UK address is refunded automatically and grants nothing.
Check the table `share_passes` (user, gallery id, expiry, `revoked_at`).

## Wording
`app/about.html` (Membership section) has a Share pass paragraph that only appears when `pass_enabled` is 1. The privacy notice and terms are not changed here; a lawyer should look at the pass wording (digital service, 14-day cancellation right waived by starting at once, VAT).
