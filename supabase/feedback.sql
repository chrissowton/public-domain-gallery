-- makeyourown.gallery: gallery favourite counts + About-page contact form.
-- Run once in the Supabase SQL editor AFTER schema.sql and uploads.sql (needs public.is_admin()). Safe to re-run.

-- ---------- favourite counts for the ready-made galleries ----------
-- One row per (account, gallery title). Only signed-in people count, so one person = one vote and a bot cannot inflate a count
-- without making accounts. People who are not signed in still keep favourites in their browser; they are just not counted.
create table if not exists public.gallery_favs (
  user_id    uuid not null references auth.users on delete cascade,
  gkey       text not null check (char_length(gkey) between 1 and 120),
  created_at timestamptz not null default now(),
  primary key (user_id, gkey)
);
create index if not exists gallery_favs_gkey on public.gallery_favs (gkey);
alter table public.gallery_favs enable row level security;
-- No policies: the page only uses the functions below.

-- Make my favourites exactly this list (called when I favourite or unfavourite, and once after sign-in).
create or replace function public.sync_gallery_favs(keys text[]) returns void
language plpgsql security definer set search_path = public as $$
declare k text[];
begin
  if auth.uid() is null then raise exception 'Not signed in'; end if;
  select coalesce(array_agg(distinct left(x, 120)), '{}') into k from unnest(coalesce(keys, '{}')) x where x <> '';
  k := k[1:200];
  delete from public.gallery_favs where user_id = auth.uid() and not (gkey = any(k));
  insert into public.gallery_favs (user_id, gkey) select auth.uid(), x from unnest(k) x on conflict do nothing;
end $$;
revoke all on function public.sync_gallery_favs(text[]) from public, anon;
grant execute on function public.sync_gallery_favs(text[]) to authenticated;

-- Public counts: gallery title -> number of people who favourited it.
create or replace function public.gallery_fav_counts() returns table (gkey text, n bigint)
language sql stable security definer set search_path = public as $$
  select gkey, count(*) from public.gallery_favs group by gkey
$$;
revoke all on function public.gallery_fav_counts() from public;
grant execute on function public.gallery_fav_counts() to anon, authenticated;

-- ---------- contact form ----------
create table if not exists public.contact_messages (
  id         bigint generated always as identity primary key,
  kind       text not null default 'contact' check (kind in ('contact','review')),
  name       text not null default '' check (char_length(name) <= 80),
  email      text not null check (char_length(email) between 5 and 200),
  message    text not null check (char_length(message) between 5 and 3000),
  user_id    uuid references auth.users on delete set null,
  created_at timestamptz not null default now(),
  handled_at timestamptz
);
create index if not exists contact_messages_created on public.contact_messages (created_at desc);
alter table public.contact_messages enable row level security;
drop policy if exists "admin reads contact" on public.contact_messages;
create policy "admin reads contact" on public.contact_messages for select using (public.is_admin());
drop policy if exists "admin updates contact" on public.contact_messages;
create policy "admin updates contact" on public.contact_messages for update using (public.is_admin()) with check (public.is_admin());
drop policy if exists "admin deletes contact" on public.contact_messages;
create policy "admin deletes contact" on public.contact_messages for delete using (public.is_admin());
-- No insert policy: messages arrive only through submit_contact().

-- Spam protection, all enforced here: a hidden "website" field that people leave empty (bots fill it), a minimum time on the form,
-- length and email-shape checks, no more than 3 messages an hour per email address and 40 an hour in total.
-- Returns 'ok', or a short reason. Bot-looking submissions return 'ok' but are not saved.
create or replace function public.submit_contact(p_kind text, p_name text, p_email text, p_message text, p_hp text, p_ms int) returns text
language plpgsql security definer set search_path = public as $$
declare em text := lower(trim(coalesce(p_email, ''))); msg text := trim(coalesce(p_message, ''));
begin
  if coalesce(p_hp, '') <> '' or coalesce(p_ms, 0) < 3000 then return 'ok'; end if;
  if em !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' or char_length(em) > 200 then return 'Please check your email address.'; end if;
  if char_length(msg) < 5 then return 'Please write a little more.'; end if;
  if char_length(msg) > 3000 then return 'That message is too long (3000 characters at most).'; end if;
  if (select count(*) from public.contact_messages where email = em and created_at > now() - interval '1 hour') >= 3
     or (select count(*) from public.contact_messages where created_at > now() - interval '1 hour') >= 40 then
    return 'Lots of messages have come in just now. Please try again later.';
  end if;
  insert into public.contact_messages (kind, name, email, message, user_id)
    values (case when p_kind = 'review' then 'review' else 'contact' end, left(trim(coalesce(p_name, '')), 80), em, msg, auth.uid());
  return 'ok';
end $$;
revoke all on function public.submit_contact(text, text, text, text, text, int) from public;
grant execute on function public.submit_contact(text, text, text, text, text, int) to anon, authenticated;
