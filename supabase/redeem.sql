-- makeyourown.gallery free membership: redeem codes, 3-month trials and permanent grants.
-- Run once in the Supabase SQL editor AFTER schema.sql, membership.sql and sharenames.sql. Safe to re-run.
-- Everything the page can do is the two functions at the bottom (redeem_code, claim_grants). The admin functions
-- (create_codes, grant_member, revoke_member, revoke_code, sync_comps) and the views can only be run from the SQL editor.
--
-- How it fits with Stripe: the Stripe webhook keeps writing plan / member_until / member_status exactly as before.
-- A free grant lives in its own columns (comp_until, comp_kind, comp_code) that the webhook never touches. A trigger on
-- profiles then decides the final plan:
--   * a grant is running            -> plan = 'supporter', whatever Stripe just wrote (a cancel or refund cannot wipe a grant);
--   * a grant has ended / is revoked -> plan goes back to 'free' unless Stripe says a paid period is still running;
--   * no grant ever                 -> the trigger does nothing, so people switched on by hand stay as they are.
-- A permanent grant is comp_until = 9999-12-31.

create extension if not exists pgcrypto with schema extensions;

alter table public.profiles add column if not exists comp_until timestamptz;
alter table public.profiles add column if not exists comp_kind  text check (comp_kind in ('trial','permanent'));
alter table public.profiles add column if not exists comp_code  text;

-- ---------- tables (no policies: only the service role / SQL editor / security-definer functions touch them) ----------
create table if not exists public.redeem_codes (
  code        text primary key check (code = upper(code)),        -- stored without spaces or hyphens
  kind        text not null check (kind in ('trial','permanent')),
  months      int  check (months is null or months between 1 and 60),   -- trial length; null for permanent
  max_uses    int  not null default 1 check (max_uses >= 1),
  used_count  int  not null default 0,
  redeem_by   timestamptz,                                         -- code stops working after this date (null = never)
  batch       text,
  note        text,
  created_at  timestamptz not null default now(),
  revoked_at  timestamptz
);
create table if not exists public.redemptions (
  id          bigserial primary key,
  code        text not null,
  user_id     uuid not null references auth.users on delete cascade,
  kind        text not null,
  granted_until timestamptz not null,
  redeemed_at timestamptz not null default now(),
  unique (code, user_id)
);
create table if not exists public.redeem_attempts (
  id        bigserial primary key,
  user_id   uuid not null references auth.users on delete cascade,
  at        timestamptz not null default now(),
  ok        boolean not null
);
create index if not exists redeem_attempts_user_at on public.redeem_attempts (user_id, at desc);
-- Grants made by email for people who have not signed up yet. Applied the first time that (confirmed) email signs in.
create table if not exists public.member_grants (
  email       text primary key check (email = lower(email)),
  months      int check (months is null or months between 0 and 120),   -- null = permanent; 0 = revoked
  note        text,
  created_at  timestamptz not null default now(),
  applied_at  timestamptz
);
alter table public.redeem_codes    enable row level security;
alter table public.redemptions     enable row level security;
alter table public.redeem_attempts enable row level security;
alter table public.member_grants   enable row level security;
revoke all on public.redeem_codes, public.redemptions, public.redeem_attempts, public.member_grants from anon, authenticated;

-- ---------- the trigger that keeps grants and Stripe from fighting ----------
-- Named so it sorts before profile_plan_changed (sharenames.sql), which then sees the final plan.
create or replace function public.profile_comp_apply() returns trigger
language plpgsql as $$
declare stripe_live boolean;
begin
  if new.comp_until is null then return new; end if;
  stripe_live := new.member_status in ('active','past_due','cancelling') and coalesce(new.member_until, '-infinity') > now();
  if new.comp_until > now() then
    new.plan := 'supporter';
  elsif new.plan = 'supporter' and not stripe_live then
    new.plan := 'free';
  end if;
  return new;
end $$;
drop trigger if exists a_profile_comp_apply on public.profiles;
create trigger a_profile_comp_apply before insert or update on public.profiles
  for each row execute function public.profile_comp_apply();

-- ---------- admin: generate codes ----------
-- select * from public.create_codes(50, 'trial', 3, 'friends-dec-2026');     50 single-use 3-month trial codes
-- select * from public.create_codes(1, 'permanent', null, 'family', 'FAMILY-2026', 10);   one reusable codeword, 10 uses, never expires
-- Returns the codes in a readable form (GALL-ABCD-EFGH-JKMN); the SQL editor's Results > Download CSV exports the list.
create or replace function public.create_codes(n int, p_kind text, p_months int default 3, p_batch text default null,
                                               p_word text default null, p_max_uses int default 1, p_redeem_by timestamptz default null)
returns table (code text, kind text, months int, max_uses int, batch text)
language plpgsql security definer set search_path = public, extensions as $$
declare alphabet constant text := 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';   -- no 0 O 1 I L
        c text; b bytea; i int;
begin
  if p_kind not in ('trial','permanent') then raise exception 'kind must be trial or permanent'; end if;
  if p_kind = 'trial' and (p_months is null or p_months < 1) then raise exception 'a trial needs months'; end if;
  if n < 1 or n > 500 then raise exception 'n must be 1 to 500'; end if;
  if p_word is not null then
    c := upper(regexp_replace(p_word, '[^A-Za-z0-9]', '', 'g'));
    if char_length(c) < 6 then raise exception 'a codeword needs at least 6 letters or numbers'; end if;
    insert into redeem_codes (code, kind, months, max_uses, redeem_by, batch)
      values (c, p_kind, case when p_kind = 'trial' then p_months end, p_max_uses, p_redeem_by, p_batch);
    return query select c, p_kind, case when p_kind = 'trial' then p_months end, p_max_uses, p_batch;
    return;
  end if;
  for k in 1..n loop
    loop
      b := gen_random_bytes(12); c := '';
      for i in 0..11 loop c := c || substr(alphabet, (get_byte(b, i) % 31) + 1, 1); end loop;
      c := 'GALL' || c;   -- GALL + 12 random characters (about 59 bits)
      exit when not exists (select 1 from redeem_codes r where r.code = c);
    end loop;
    insert into redeem_codes (code, kind, months, max_uses, redeem_by, batch)
      values (c, p_kind, case when p_kind = 'trial' then p_months end, p_max_uses, p_redeem_by, p_batch);
    return query select substr(c,1,4) || '-' || substr(c,5,4) || '-' || substr(c,9,4) || '-' || substr(c,13,4), p_kind,
                        case when p_kind = 'trial' then p_months end, p_max_uses, p_batch;
  end loop;
end $$;

-- ---------- admin: grant / revoke by email ----------
-- select public.grant_member('friend@example.com');              permanent
-- select public.grant_member('friend@example.com', 12, 'beta tester');   12 months
-- Works for someone who has not signed up yet too: the grant is applied when that email first signs in.
create or replace function public.grant_member(p_email text, p_months int default null, p_note text default null) returns text
language plpgsql security definer set search_path = public as $$
declare e text := lower(trim(p_email)); uid uuid; til timestamptz;
begin
  til := case when p_months is null then timestamptz '9999-12-31 00:00+00' else now() + make_interval(months => p_months) end;
  select id into uid from auth.users where lower(email) = e limit 1;
  if uid is null then
    insert into member_grants (email, months, note) values (e, p_months, p_note)
      on conflict (email) do update set months = excluded.months, note = excluded.note, applied_at = null;
    return 'saved: ' || e || ' has no account yet; the grant applies when they sign in';
  end if;
  insert into profiles (user_id) values (uid) on conflict do nothing;
  update profiles set comp_until = greatest(coalesce(comp_until, '-infinity'), til),
                      comp_kind = case when p_months is null then 'permanent' else coalesce(comp_kind, 'trial') end,
                      comp_code = 'grant:' || coalesce(p_note, 'admin')
    where user_id = uid;
  insert into member_grants (email, months, note, applied_at) values (e, p_months, p_note, now())
    on conflict (email) do update set months = excluded.months, note = excluded.note, applied_at = now();
  return 'granted: ' || e || case when p_months is null then ' (permanent)' else ' until ' || til::date end;
end $$;

create or replace function public.revoke_member(p_email text) returns text
language plpgsql security definer set search_path = public as $$
declare e text := lower(trim(p_email)); n int;
begin
  delete from member_grants where email = e and applied_at is null;
  update profiles set comp_until = now() where comp_until is not null and comp_until > now()
    and user_id in (select id from auth.users where lower(email) = e);
  get diagnostics n = row_count;
  update member_grants set months = 0 where email = e;   -- keeps the audit row; months = 0 is never re-applied
  return case when n > 0 then 'revoked: ' || e || ' (a paid Stripe membership, if any, is untouched)' else 'nothing to revoke for ' || e end;
end $$;

-- Stop a code (and optionally end the memberships it gave).
-- select public.revoke_code('GALLABCD1234');            stops anyone else using it
-- select public.revoke_code('GALLABCD1234', true);      also ends the membership of people who already redeemed it
create or replace function public.revoke_code(p_code text, p_end_memberships boolean default false) returns text
language plpgsql security definer set search_path = public as $$
declare c text := upper(regexp_replace(p_code, '[^A-Za-z0-9]', '', 'g')); n int := 0;
begin
  update redeem_codes set revoked_at = coalesce(revoked_at, now()) where code = c;
  if not found then return 'no such code'; end if;
  if p_end_memberships then
    update profiles set comp_until = now() where comp_code = c and comp_until > now();
    get diagnostics n = row_count;
  end if;
  return 'revoked ' || c || '; memberships ended: ' || n;
end $$;

-- Downgrade people whose free period has run out. The page already treats an ended grant as free, but plan = 'supporter' is
-- also read by the database (limits, member link names), so run this daily. Redeeming also calls it.
create or replace function public.sync_comps() returns int
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  update profiles set comp_until = comp_until where comp_until is not null and comp_until <= now() and plan = 'supporter';
  get diagnostics n = row_count;
  return n;
end $$;

-- ---------- what a signed-in person can call ----------
-- redeem_code(text) -> {ok, kind, until, error, code}. Needs a confirmed email. One trial per account for ever.
-- 5 wrong tries in 15 minutes, or 20 in a day, stops further tries for a while.
create or replace function public.redeem_code(p_code text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); c text; r redeem_codes%rowtype; prof profiles%rowtype; til timestamptz; confirmed timestamptz; fails int;
begin
  if uid is null then return jsonb_build_object('ok', false, 'code', 'signin', 'error', 'Please sign in first.'); end if;
  select email_confirmed_at into confirmed from auth.users where id = uid;
  if confirmed is null then return jsonb_build_object('ok', false, 'code', 'confirm', 'error', 'Please confirm your email address first (check your inbox), then try again.'); end if;
  select count(*) into fails from redeem_attempts where user_id = uid and not ok and at > now() - interval '15 minutes';
  if fails >= 5 then return jsonb_build_object('ok', false, 'code', 'slow', 'error', 'Too many tries. Please wait 15 minutes and try again.'); end if;
  select count(*) into fails from redeem_attempts where user_id = uid and not ok and at > now() - interval '1 day';
  if fails >= 20 then return jsonb_build_object('ok', false, 'code', 'slow', 'error', 'Too many tries today. Please try again tomorrow.'); end if;

  c := upper(regexp_replace(coalesce(p_code, ''), '[^A-Za-z0-9]', '', 'g'));
  select * into r from redeem_codes where code = c for update;
  if not found or r.revoked_at is not null or (r.redeem_by is not null and r.redeem_by < now()) or r.used_count >= r.max_uses then
    insert into redeem_attempts (user_id, ok) values (uid, false);
    return jsonb_build_object('ok', false, 'code', 'invalid', 'error', 'That code is not valid, or has already been used.');
  end if;
  if exists (select 1 from redemptions where code = c and user_id = uid) then
    return jsonb_build_object('ok', false, 'code', 'again', 'error', 'You have already used this code.');
  end if;

  insert into profiles (user_id) values (uid) on conflict do nothing;
  select * into prof from profiles where user_id = uid for update;
  if r.kind = 'trial' then
    if exists (select 1 from redemptions where user_id = uid and kind = 'trial') then
      return jsonb_build_object('ok', false, 'code', 'trial_used', 'error', 'Free trials are one per account, and you have had yours.');
    end if;
    if prof.comp_until is not null and prof.comp_until > now() then
      return jsonb_build_object('ok', false, 'code', 'already', 'error', 'You already have free membership.');
    end if;
    if prof.member_status in ('active','past_due','cancelling') and coalesce(prof.member_until, '-infinity') > now() then
      return jsonb_build_object('ok', false, 'code', 'paying', 'error', 'You are already a paying member, so you do not need a trial code.');
    end if;
    til := now() + make_interval(months => r.months);
  else
    til := timestamptz '9999-12-31 00:00+00';
  end if;

  update redeem_codes set used_count = used_count + 1 where code = c;
  insert into redemptions (code, user_id, kind, granted_until) values (c, uid, r.kind, til);
  insert into redeem_attempts (user_id, ok) values (uid, true);
  update profiles set comp_until = til, comp_kind = r.kind, comp_code = c where user_id = uid;
  perform sync_comps();
  return jsonb_build_object('ok', true, 'kind', r.kind, 'until', til);
end $$;

-- claim_grants() -> applies a grant made by email (grant_member) to the signed-in person. Called by the page on sign-in.
create or replace function public.claim_grants() returns jsonb
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); e text; confirmed timestamptz; g member_grants%rowtype; til timestamptz;
begin
  if uid is null then return jsonb_build_object('ok', false); end if;
  select lower(email), email_confirmed_at into e, confirmed from auth.users where id = uid;
  if e is null or confirmed is null then return jsonb_build_object('ok', false); end if;
  select * into g from member_grants where email = e and applied_at is null and coalesce(months, 1) > 0;
  if not found then return jsonb_build_object('ok', false); end if;
  til := case when g.months is null then timestamptz '9999-12-31 00:00+00' else now() + make_interval(months => g.months) end;
  insert into profiles (user_id) values (uid) on conflict do nothing;
  update profiles set comp_until = greatest(coalesce(comp_until, '-infinity'), til),
                      comp_kind = case when g.months is null then 'permanent' else coalesce(comp_kind, 'trial') end,
                      comp_code = 'grant:' || coalesce(g.note, 'admin')
    where user_id = uid;
  update member_grants set applied_at = now() where email = e;
  return jsonb_build_object('ok', true);
end $$;

revoke all on function public.create_codes(int, text, int, text, text, int, timestamptz), public.grant_member(text, int, text),
  public.revoke_member(text), public.revoke_code(text, boolean), public.sync_comps() from public, anon, authenticated;
revoke all on function public.redeem_code(text), public.claim_grants() from public, anon;
grant execute on function public.redeem_code(text), public.claim_grants() to authenticated;

-- ---------- admin views (SQL editor > select * from ...) ----------
create or replace view public.admin_codes as
  select c.code, c.kind, c.months, c.batch, c.note, c.max_uses, c.used_count,
         case when c.revoked_at is not null then 'revoked'
              when c.redeem_by is not null and c.redeem_by < now() then 'expired'
              when c.used_count >= c.max_uses then 'used up' else 'available' end as status,
         c.redeem_by, c.created_at,
         (select string_agg(u.email || ' (until ' || r.granted_until::date || ')', ', ')
            from public.redemptions r join auth.users u on u.id = r.user_id where r.code = c.code) as redeemed_by
  from public.redeem_codes c order by c.created_at desc, c.code;
create or replace view public.admin_free_members as
  select u.email, p.comp_kind as kind, p.comp_code as source, p.comp_until,
         case when p.comp_until > now() then 'running' else 'ended' end as state, p.plan,
         (p.member_status is not null) as also_pays_stripe
  from public.profiles p join auth.users u on u.id = p.user_id where p.comp_until is not null order by p.comp_until desc;
create or replace view public.admin_pending_grants as
  select email, coalesce(months::text || ' months', 'permanent') as free_for, note, created_at from public.member_grants where applied_at is null and coalesce(months, 1) > 0;
revoke all on public.admin_codes, public.admin_free_members, public.admin_pending_grants from public, anon, authenticated;
