# Member link names: setup (do once, about 10 minutes)

Everyone can share a gallery by link: the gallery is packed into the link itself, so nothing is stored. **Members** (`profiles.plan = 'supporter'`) can also choose the end of the address, for example `https://makeyourown.gallery/your-name`. The packed gallery is stored in Supabase under that name, and the page looks it up when someone opens the link.

Nothing changes for anyone until step 1 is done: until then members simply see the "choose your own link name" box fail to save. Try it on a test Supabase project first.

## 1. Database
Supabase > SQL editor > New query > paste all of `supabase/sharenames.sql` > Run. Run it after `schema.sql` and `uploads.sql`. It is safe to run again.

## 2. Hosting (Hostinger)
`app/.htaccess` now has two rewrite rules, so a one-word path that is not a real file or folder (`/your-name`) opens `index.html`. They are deployed with the site: run **Deploy to Hostinger** by hand when you are ready to release. After the deploy, check that an ordinary page still works (for example `/privacy.html`) and that `/anything-unknown` shows the gallery site with a "link is not available" message.
GitHub Pages cannot do this rewrite, so name links work on makeyourown.gallery only (the long `#g-...` links work everywhere).

## 3. Try it
1. Make two test accounts and set one `profiles.plan` to `supporter` (Table editor).
2. As the member: Design a gallery > Share > "Your own link name", type a name, Use this name. Open the new link in a private window: the gallery opens.
3. As the other (free) account: the Share window shows the teaser and no box.
4. Change the plan back to `free`: links keep working for 30 days, then stop (test by editing `profiles.lapsed_at` to 31 days ago).

## The rules (all enforced in the database)
- 3 to 30 characters: a-z, 0-9, single hyphens, not at the start or end, at least one letter. Names are lower case.
- A name is unique and belongs to one gallery of one member. A gallery has one name; choosing another releases the old one.
- Up to 10 names at once per member (`share_name_max()` in the SQL); 20 changes per rolling 24 hours.
- **Reserved or refused:** site folders and pages, common words like `admin` and `help`, big museums and galleries (`louvre`, `tate`, `moma`...), anything containing `makeyourown`, and a short list of offensive fragments (also caught with number-for-letter swaps such as `sh1t`). Edit the lists in Table editor > `share_name_terms` (`exact` = the whole name, `contains` = anywhere in it). Add anything that gets abused.
- **Membership lapses:** links keep working for 30 days, then pause. The member keeps the names and the links come back if they rejoin. After 90 days the names are released for anyone.
- **Letting go of a name** (release, or switching the gallery to another name): the link stops at once and the name is held for that member alone for 30 days, so a link they already sent cannot be taken over, then it is free.
- Bans (`bans` table) switch every link of that member off.

## Day to day
- Take a link down: Table editor > `share_names`, set `blocked` to true on the row. Set it back to false to restore.
- Who owns a name: `share_names.user_id`, matched to `auth.users`.
- The stored gallery is a snapshot. Members press Save in the Share window to update it after changing the gallery.
- Deleting an account deletes its names at once.
