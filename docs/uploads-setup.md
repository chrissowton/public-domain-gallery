# Member uploads: setup (Phase 1, private uploads + review)

Nothing here is live until you do these steps. **Try it on a separate test Supabase project first**, then repeat on the live one.

## 1. Database and storage
1. Supabase > SQL editor > New query: paste all of `supabase/uploads.sql` > Run (after `supabase/schema.sql`, which is already run).
2. Make yourself the reviewer: run `insert into public.admins select id from auth.users where email = 'YOU@EXAMPLE.COM';` (sign in on the site once first so your account exists).
3. Check: Storage shows a private bucket called `uploads`.

## 2. Screening function
1. Anthropic Console: create an API key and set a monthly spend limit (suggested $20).
2. Install the Supabase CLI, then from the repo: `supabase functions deploy screen-upload --project-ref YOUR_REF`.
3. Set the secrets:
   `supabase secrets set ANTHROPIC_API_KEY=... SITE_URL=https://makeyourown.gallery ADMIN_EMAIL=you@example.com --project-ref YOUR_REF`
   Optional email: `RESEND_API_KEY=...` and `MAIL_FROM=uploads@makeyourown.gallery` (the sender domain must be verified in Resend). `SCREEN_MODEL` defaults to `claude-sonnet-5-5`; `claude-haiku-5-5` is about 20 times cheaper.
4. Library fingerprints (so a member uploading a painting we already have is flagged): with `library/img` checked out, run `python3 scripts/make_library_hashes.py` and commit `app/library-hashes.json`. Re-run when paintings are added. Without it that one check is skipped.

## 3. Try it
- Sign in on the site > Account > My uploads. Upload a picture with the tick box ticked. It is private to you.
- Open `/review.html` while signed in as the admin. Flagged images come first; "Approve all the AI recommends approving" clears the easy ones in one click.
- Test with two different accounts that neither can see the other's images (Storage and Table editor show `user_id`).

## How it behaves
- Status: `screening` > `pending` > `approved` or `rejected`. In this version every upload is private to its member regardless; sharing is Phase 2. A rejected image disappears from the member's list.
- The AI label is advisory. Adult content is labelled Reject; anything uncertain, a library or duplicate match, a watermark, a child's face or a famous work is labelled Needs a look. Failures and refusals also become Needs a look.
- Limits (database trigger): free 10 images, supporter 100 (`profiles.plan`), 20 uploads a day. Files are JPEG only, 1 MB each.
- Email: only for Needs a look and Reject results. Approve-labelled images wait quietly on the review page.
- Ban: bans the member (they cannot upload again) and rejects all their uploads.

## Not in this build
Sharing links, the public report button and takedown link, teacher accounts, and using an uploaded image inside the 3D gallery designer. `app/upload-terms.html` and the privacy wording are drafts that need a lawyer.
