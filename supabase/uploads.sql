-- makeyourown.gallery member uploads (Phase 1): run once in the Supabase SQL editor AFTER supabase/schema.sql.
-- Safe to re-run. Use a TEST Supabase project first.
--
-- Status of an upload:  screening -> pending (screened, waiting for the owner) -> approved | rejected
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
  status        text not null default 'screening' check (status in ('screening','pending','approved','rejected')),
  own_work_at   timestamptz not null,                    -- when the member ticked "this is my own work"
  terms_version text not null,
  phash         text,                                    -- 16 hex characters, filled in by the screening function
  created_at    timestamptz not null default now(),
  reviewed_at   timestamptz,
  review_note   text
);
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
  auth.uid() = user_id and status = 'screening' and phash is null and reviewed_at is null
  and not exists (select 1 from public.bans b where b.user_id = auth.uid())
);
create policy "own uploads delete" on public.uploads for delete using (auth.uid() = user_id);
create policy "admin uploads read" on public.uploads for select using (public.is_admin());
create policy "admin uploads update" on public.uploads for update using (public.is_admin()) with check (public.is_admin());
-- Members have no update policy: only the screening function (service role) and the owner can change status.

-- Limits, enforced here so the page cannot bypass them: images kept per plan, and uploads per rolling day.
create or replace function public.check_upload() returns trigger
language plpgsql security definer set search_path = public as $$
declare p text; lim int; n int; d int;
begin
  select plan into p from public.profiles where user_id = new.user_id;
  lim := case when coalesce(p, 'free') = 'supporter' then 100 else 10 end;
  select count(*) into n from public.uploads where user_id = new.user_id and status <> 'rejected';
  if n >= lim then raise exception 'Upload limit reached (% images on this plan)', lim using errcode = 'P0001'; end if;
  select count(*) into d from public.uploads where user_id = new.user_id and created_at > now() - interval '1 day';
  if d >= 20 then raise exception 'Daily upload limit reached (20 a day)' using errcode = 'P0001'; end if;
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
  and exists (select 1 from public.uploads u where u.user_id = auth.uid() and u.status = 'screening'
              and name = u.user_id::text || '/' || u.id::text || '.jpg')
);
create policy "uploads own delete" on storage.objects for delete using (bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text);
create policy "uploads admin read" on storage.objects for select using (bucket_id = 'uploads' and public.is_admin());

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
