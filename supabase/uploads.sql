-- makeyourown.gallery member uploads (Phase 1): run once in the Supabase SQL editor AFTER supabase/schema.sql.
-- Safe to re-run. Use a TEST Supabase project first.
--
-- Status of an upload:  pending (waiting for the owner) -> approved | rejected.  ('screening' is used only if the optional AI function is switched on.)
-- Phase 1: every upload is private to its member whatever its status, except 'rejected', which the member cannot use.

create table if not exists public.admins (
  user_id uuid primary key references auth.users on delete cascade
);
alter table public.admins enable row level security;
drop policy if exists "admin sees self" on public.admins;
create policy "admin sees self" on public.admins for select using (auth.uid() = user_id);
-- Add yourself once (replace the email):  insert into public.admins select id from auth.users where email = 'you@example.com';

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid())
$$;

create table if not exists public.bans (
  user_id uuid primary key references auth.users on delete cascade,
  reason text,
  created_at timestamptz not null default now()
);
alter table public.bans enable row level security;
drop policy if exists "admin manages bans" on public.bans;
create policy "admin manages bans" on public.bans for all using (public.is_admin()) with check (public.is_admin());

create table if not exists public.uploads (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid not null references auth.users on delete cascade,
  title         text not null default '' check (char_length(title) <= 80),
  status        text not null default 'pending' check (status in ('screening','pending','approved','rejected')),
  own_work_at   timestamptz not null,                    -- when the member ticked "this is my own work"
  terms_version text not null,
  phash         text,                                    -- 16 hex characters, filled in by the screening function
  created_at    timestamptz not null default now(),
  reviewed_at   timestamptz,
  review_note   text
);
alter table public.uploads add column if not exists w int check (w is null or w between 1 and 20000);
alter table public.uploads add column if not exists h int check (h is null or h between 1 and 20000);
alter table public.uploads add column if not exists artist text not null default '' check (char_length(artist) <= 60);
create index if not exists uploads_user_idx on public.uploads (user_id, created_at desc);
create index if not exists uploads_status_idx on public.uploads (status, created_at);
alter table public.uploads enable row level security;

-- The AI result lives in its own table so members never see it (they could learn to game it).
create table if not exists public.upload_screening (
  upload_id  uuid primary key references public.uploads on delete cascade,
  label      text not null check (label in ('approve','needs_look','reject')),
  reasons    jsonb not null default '[]'::jsonb,
  flags      jsonb not null default '{}'::jsonb,
  description text,
  model      text,
  created_at timestamptz not null default now()
);
alter table public.upload_screening enable row level security;
drop policy if exists "admin reads screening" on public.upload_screening;
create policy "admin reads screening" on public.upload_screening for select using (public.is_admin());

drop policy if exists "own uploads read"   on public.uploads;
drop policy if exists "own uploads insert" on public.uploads;
drop policy if exists "own uploads delete" on public.uploads;
drop policy if exists "admin uploads read" on public.uploads;
drop policy if exists "admin uploads update" on public.uploads;
create policy "own uploads read" on public.uploads for select using (auth.uid() = user_id);
create policy "own uploads insert" on public.uploads for insert with check (
  auth.uid() = user_id and status = 'pending' and phash is null and reviewed_at is null
  and not exists (select 1 from public.bans b where b.user_id = auth.uid())
);
create policy "own uploads delete" on public.uploads for delete using (auth.uid() = user_id);
create policy "admin uploads read" on public.uploads for select using (public.is_admin());
create policy "admin uploads update" on public.uploads for update using (public.is_admin()) with check (public.is_admin());
-- Members have no update policy: only the screening function (service role) and the owner can change status.

-- Limits you can change in the Supabase table editor (table upload_limits), no code change needed.
create table if not exists public.upload_limits (
  plan       text primary key check (plan in ('free','supporter')),
  max_images int not null check (max_images >= 0),   -- images a member may keep at once
  per_day    int not null check (per_day >= 0)       -- uploads per rolling 24 hours
);
insert into public.upload_limits values ('free', 10, 20), ('supporter', 100, 20) on conflict do nothing;
alter table public.upload_limits enable row level security;
drop policy if exists "limits readable" on public.upload_limits;
create policy "limits readable" on public.upload_limits for select using (auth.uid() is not null);
drop policy if exists "admin edits limits" on public.upload_limits;
create policy "admin edits limits" on public.upload_limits for all using (public.is_admin()) with check (public.is_admin());

-- Limits, enforced here so the page cannot bypass them.
create or replace function public.check_upload() returns trigger
language plpgsql security definer set search_path = public as $$
declare p text; lim int; n int; d int; dl int;
begin
  select plan into p from public.profiles where user_id = new.user_id;
  select max_images, per_day into lim, dl from public.upload_limits where plan = coalesce(p, 'free');
  lim := coalesce(lim, 10); dl := coalesce(dl, 20);
  select count(*) into n from public.uploads where user_id = new.user_id and status <> 'rejected';
  if n >= lim then raise exception 'Upload limit reached (% images on this plan)', lim using errcode = 'P0001'; end if;
  select count(*) into d from public.uploads where user_id = new.user_id and created_at > now() - interval '1 day';
  if d >= dl then raise exception 'Daily upload limit reached (% a day)', dl using errcode = 'P0001'; end if;
  return new;
end $$;
drop trigger if exists uploads_check on public.uploads;
create trigger uploads_check before insert on public.uploads for each row execute function public.check_upload();

-- Private bucket: JPEGs only (the page re-encodes every image), 1 MB each.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('uploads', 'uploads', false, 1048576, array['image/jpeg'])
on conflict (id) do update set public = false, file_size_limit = 1048576, allowed_mime_types = array['image/jpeg'];

-- Files live at <user id>/<upload id>.jpg and may only be added once the matching row exists.
drop policy if exists "uploads own read"   on storage.objects;
drop policy if exists "uploads own insert" on storage.objects;
drop policy if exists "uploads own delete" on storage.objects;
drop policy if exists "uploads admin read" on storage.objects;
create policy "uploads own read" on storage.objects for select using (bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text);
create policy "uploads own insert" on storage.objects for insert with check (
  bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text
  and exists (select 1 from public.uploads u where u.user_id = auth.uid() and u.status = 'pending'
              and name in (u.user_id::text || '/' || u.id::text || '.jpg', u.user_id::text || '/' || u.id::text || '_t.jpg'))
);
create policy "uploads own delete" on storage.objects for delete using (bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text);
create policy "uploads admin read" on storage.objects for select using (bucket_id = 'uploads' and public.is_admin());
drop policy if exists "uploads admin delete" on storage.objects;
create policy "uploads admin delete" on storage.objects for delete using (bucket_id = 'uploads' and public.is_admin());  -- rejecting an image deletes its file

-- Account deletion also removes the person's images (the page deletes the files first; this is the backstop).
create or replace function public.delete_my_account() returns void
language plpgsql security definer set search_path = public, auth, storage as $$
begin
  if auth.uid() is null then raise exception 'Not signed in'; end if;
  delete from storage.objects where bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text;
  delete from auth.users where id = auth.uid();
end $$;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
