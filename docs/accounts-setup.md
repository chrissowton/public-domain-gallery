# Accounts: setup (about one hour, done once)

The code is on the `accounts` branch and does nothing until `app/account-config.js` has a project URL and key. Until then the site behaves exactly as before.

## 1. Supabase project
1. Create a free account at supabase.com and a new project. Choose the **London (eu-west-2)** region (it cannot be changed later). Pick a strong database password and keep it in a password manager.
2. SQL editor > New query > paste all of `supabase/schema.sql` > Run. (Run it again after updates: it adds the `favdirs` column for favourite folders and is safe to re-run.)
3. Project settings > API: copy the **Project URL** and the **anon public** key into `app/account-config.js`. (The anon key is meant to be public; the security rules in the SQL protect the data.)

## 2. Sign-in methods
- **Authentication > URL configuration:** Site URL `https://makeyourown.gallery/`. Redirect URLs: `https://makeyourown.gallery/**` (add `http://localhost:8000/**` if you test locally).
- **Google:** Google Cloud console > APIs and services > Credentials > OAuth client ID (web). Authorised redirect URI: the callback URL shown on Supabase's Google provider page. Paste the client ID and secret into Supabase > Authentication > Providers > Google.
- **Email (magic link):** Authentication > Emails > SMTP settings. Supabase's built-in sender allows only 2 emails an hour, so use your Hostinger mailbox: sender `chris@makeyourown.gallery`, host and port from Hostinger's email settings, with that mailbox's login.
- Authentication > Providers > Email: keep "Confirm email" on; magic links need no password.

## 3. Before going live
- Fill in the legal name and address in `app/privacy.html`, and the data region.
- Pay the ICO data protection fee (tier 1) and register.
- Test with two different Google accounts that one cannot see the other's data (Supabase > Table editor shows each row's `user_id`).
- Run **Deploy to Hostinger** by hand when ready.

## How it works
- `account.js` mirrors four localStorage keys (`gm-favs`, `gm-favgal`, `gm-gals`, `gm-studio`) to the `user_data` table. Newest change per item wins; deletions are remembered for 90 days.
- Each gallery has a `gid` (added by `index.html`) so it can be matched across devices.
- Free accounts sync their first 3 galleries; the rest stay in that browser. The limit is also enforced by a database trigger. Set a person's `profiles.plan` to `supporter` in the Table editor to raise it to 50.
- After pulling changes from the account the page reloads once to redraw.
- `scripts/test_account_sync.js` tests the merge rules (`node scripts/test_account_sync.js`).

## Member link names
See `docs/share-names-setup.md` (run `supabase/sharenames.sql`; a member can then choose `makeyourown.gallery/their-name`). What members get: `docs/member-guide.md`.
