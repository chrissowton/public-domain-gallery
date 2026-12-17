# Member uploads: setup (Phase 1, private uploads, manual review, no running costs)

Nothing here is live until you do these steps. **Try it on a separate test Supabase project first**, then repeat on the live one. Everything below uses Supabase's free plan.

## 1. Database and storage (the only required step)
1. Supabase > SQL editor > New query: paste all of `supabase/uploads.sql` > Run (after `supabase/schema.sql`, which is already run).
2. Make yourself the reviewer: run `insert into public.admins select id from auth.users where email = 'YOU@EXAMPLE.COM';` (sign in on the site once first so your account exists).
3. Check: Storage shows a private bucket called `uploads`.

> **If you already ran `supabase/uploads.sql` before:** run the file again (it is safe to re-run). The designer update adds width, height and artist columns and lets thumbnails be stored.

## 2. Try it
- Sign in > My account > Pictures uploaded to your account (or Account > My uploads). Upload a picture with the tick box ticked. It is private to you.
- Open `/review.html` while signed in as the admin. Approve or Reject each one. Rejecting deletes the file, so rejected images never use storage. "Reject and ban member" also deletes all that member's files.
- Test with two different accounts that neither can see the other's images.

## Limits (change them without code)
Supabase > Table editor > `upload_limits`: `max_images` (kept at once) and `per_day` for `free` and `supporter`. Starting values: free 10 and 20 a day, supporter 100 and 20 a day. Files are JPEG only, shrunk to 1800 pixels in the browser, 1 MB maximum. Watch Storage in the Supabase dashboard; the free plan has 1 GB (roughly 2,000 to 3,000 images). Pro is about $25 a month if you ever need more.

## Optional later: the AI pre-screen (costs money)
`supabase/functions/screen-upload` is included but **not used by the page**. To switch it on you would deploy it, set `ANTHROPIC_API_KEY` (with a spend limit) and call it after upload. On `claude-haiku-5-5` it costs under 0.1p an image. `scripts/make_library_hashes.py` builds the library fingerprints it uses to spot copies of our own paintings.

## Not in this build
Sharing links, the public report button and takedown link, teacher accounts, and using an uploaded image inside the 3D gallery designer. `app/upload-terms.html` and the privacy wording are drafts that need a lawyer.

## Hanging uploads in galleries
Approved uploads appear in the gallery designer under Show > My uploads (and in the Upload a picture button's list) and can be hung like any painting. They are loaded through links that expire after 6 hours, only while the member is signed in. A link to a gallery does **not** include uploads: other people see an empty space. Making uploads shareable is a later phase and needs the member's consent and legal review.
