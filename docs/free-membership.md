# Free membership: trial codes, codewords and grants

Three ways to give membership without Stripe. All of it is run from the Supabase SQL editor; nothing here is visible on the site until `supabase/redeem.sql` has been run.

## Setup (once)
1. Supabase > SQL editor > paste all of `supabase/redeem.sql` > Run. Safe to re-run. Run it after `schema.sql`, `membership.sql` and `sharenames.sql`.
2. Deploy the changed checkout function: `supabase functions deploy create-checkout`.
3. Publish the site (the redeem box is in the **Become a member** dialog and in **My account > Membership**).
4. Optional but recommended: run the expiry sweep daily so the database (not only the page) drops lapsed trials. Supabase > Database > Extensions > enable `pg_cron`, then run:
   `select cron.schedule('sync-free-members', '15 3 * * *', 'select public.sync_comps()');`
   (Without it, the page still treats an ended trial as free; only the server-side limits and member link names lag until the person next redeems or you run `select public.sync_comps();`.)

## 1. One shared trial code, good for 50 people (3 months each)
```sql
select * from public.create_codes(1, 'trial', 3, 'trial-2026-12', 'GOGOGOGH', 50);
```
Anyone who types `GOGOGOGH` (any case, spaces and hyphens ignored) gets 3 months of free membership, starting when they redeem it. After 50 people have used it, it stops working. Each person can have only one trial, and their email must be confirmed. Optional extra argument `redeem_by` (e.g. `..., 50, '2027-03-01')`) makes it stop working on a date.

Prefer 50 separate single-use codes you can hand out one by one? `select * from public.create_codes(50, 'trial', 3, 'friends-2026-12');` returns 50 codes like `GALL-7QK2-MD4X-RT9P` (use Download CSV in the results panel to export).

## 2. A codeword for permanent free membership
```sql
select * from public.create_codes(1, 'permanent', null, 'permanent-free', 'FREEDAKAHLO', 20);
```
Anyone who types `FREEDAKAHLO` gets free membership with no end date, up to 20 people (20 is a placeholder; change the number in the line above before running). Revoke it any time with `select public.revoke_code('FREEDAKAHLO', true);`.

## 3. Grant by email (permanent or for N months)
```sql
select public.grant_member('you@example.com');                    -- permanent
select public.grant_member('friend@example.com', 12, 'beta');     -- 12 months
```
Works even if the person has no account yet: it applies the first time that email signs in with a confirmed address.

## See and revoke
```sql
select * from public.admin_codes;            -- every code: available / used up / revoked, and who redeemed it
select * from public.admin_free_members;     -- everyone on a free grant: running or ended, and whether they also pay
select * from public.admin_pending_grants;  -- grants waiting for someone to sign up
select public.revoke_code('GALL7QK2MD4XRT9P');          -- stop the code being used
select public.revoke_code('GALL7QK2MD4XRT9P', true);    -- ...and end membership of whoever already used it
select public.revoke_member('friend@example.com');      -- end that person's free membership
```

## How it works with Stripe
A free grant is stored separately (`profiles.comp_until`), never in the columns the Stripe webhook writes. A database trigger makes the final plan: while a grant is running the plan is `supporter` no matter what Stripe sends (cancel, refund, failed payment cannot wipe it); when it ends or is revoked the plan returns to `free` unless Stripe says a paid period is still running. A trial holder can subscribe at any time; the grant just runs in the background. People you switched on by hand in the table (no grant, no Stripe) are left alone.

## Abuse limits
- Email must be confirmed; 5 wrong codes in 15 minutes (20 a day) pauses further tries; codes are ~59 bits, so guessing is hopeless.
- One trial per account; a trial code is refused for people who already have free membership or are paying.
- Not covered: someone making a new account with another email to get a second trial. Keep batches small and use `redeem_by`.

Nothing is emailed or sent by this; you pass codes out yourself.
