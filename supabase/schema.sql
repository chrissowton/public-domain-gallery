-- makeyourown.gallery accounts: run once in the Supabase SQL editor (Project > SQL editor > New query).
-- Safe to re-run: every statement is idempotent.

create table if not exists public.profiles (
  user_id    uuid primary key references auth.users on delete cascade,
  plan       text not null default 'free' check (plan in ('free','supporter')),
  created_at timestamptz not null default now()
);

-- One row per person. Each column is a map  key -> {"v": value, "t": ms, "d": 1 when deleted}.
create table if not exists public.user_data (
  user_id    uuid primary key references auth.users on delete cascade,
  favs       jsonb not null default '{}'::jsonb,   -- favourite paintings
  favgal     jsonb not null default '{}'::jsonb,   -- favourite galleries
  gals       jsonb not null default '{}'::jsonb,   -- the person's own galleries
  studio     jsonb not null default '{}'::jsonb,   -- the person's own notes on paintings
  favdirs    jsonb not null default '{}'::jsonb,   -- favourite folders: id -> {v:{name, ids, o}}
  updated_at timestamptz not null default now()
);

-- For databases created before folders existed (safe to re-run):
alter table public.user_data add column if not exists favdirs jsonb not null default '{}'::jsonb;

alter table public.profiles  enable row level security;
alter table public.user_data enable row level security;

drop policy if exists "own profile read" on public.profiles;
create policy "own profile read" on public.profiles for select using (auth.uid() = user_id);
-- No insert/update policy on profiles: people cannot change their own plan.

drop policy if exists "own data read"   on public.user_data;
drop policy if exists "own data insert" on public.user_data;
drop policy if exists "own data update" on public.user_data;
drop policy if exists "own data delete" on public.user_data;
create policy "own data read"   on public.user_data for select using (auth.uid() = user_id);
create policy "own data insert" on public.user_data for insert with check (auth.uid() = user_id);
create policy "own data update" on public.user_data for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
create policy "own data delete" on public.user_data for delete using (auth.uid() = user_id);

-- Create a profile for every new sign-up.
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (user_id) values (new.id) on conflict do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();
insert into public.profiles (user_id) select id from auth.users on conflict do nothing;

-- Limits enforced on the server, so the page cannot bypass them: gallery count by plan, and total size.
create or replace function public.check_user_data() returns trigger
language plpgsql security definer set search_path = public as $$
declare p text; lim int; n int; nf int;
begin
  select plan into p from public.profiles where user_id = new.user_id;
  lim := case when coalesce(p, 'free') = 'supporter' then 50 else 3 end;
  select count(*) into n from jsonb_each(new.gals) e where coalesce((e.value ->> 'd')::int, 0) = 0;
  if n > lim then raise exception 'Gallery limit reached (% allowed on this plan)', lim using errcode = 'P0001'; end if;
  -- favourite folders: 3 on the free plan, unlimited for supporters
  select count(*) into nf from jsonb_each(new.favdirs) e where coalesce((e.value ->> 'd')::int, 0) = 0;
  if coalesce(p, 'free') <> 'supporter' and nf > 3 then
    raise exception 'Folder limit reached (3 allowed on the free plan)' using errcode = 'P0001';
  end if;
  if pg_column_size(new.favs) + pg_column_size(new.favgal) + pg_column_size(new.gals) + pg_column_size(new.studio) + pg_column_size(new.favdirs) > 2000000 then
    raise exception 'Saved data is too large' using errcode = 'P0001';
  end if;
  new.updated_at := now();
  return new;
end $$;
drop trigger if exists user_data_check on public.user_data;
create trigger user_data_check before insert or update on public.user_data
  for each row execute function public.check_user_data();

-- "Delete my account" in the page: removes the person's auth user; everything else cascades.
create or replace function public.delete_my_account() returns void
language plpgsql security definer set search_path = public, auth as $$
begin
  if auth.uid() is null then raise exception 'Not signed in'; end if;
  delete from auth.users where id = auth.uid();
end $$;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
