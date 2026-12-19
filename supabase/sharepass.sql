-- makeyourown.gallery Share pass: run once in the Supabase SQL editor AFTER schema.sql, uploads.sql, membership.sql, ai_boards.sql and sharenames.sql.
-- Safe to re-run. Try it on a TEST Supabase project first.
--
-- A Share pass is a one-off £1.49 payment (Stripe, not a subscription) for ONE gallery. For 12 months from purchase it gives that gallery:
--   * a link name of your choosing (the same share_names system members use), kept live for the 12 months (plus the same 30-day grace members get);
--   * a small allowance of ✨ Add text writes (ai_cap per pass, 10 by default).
-- Nothing is switched on by running this file: the offer stays hidden until ai_limits.pass_enabled is set to 1 (docs/share-pass-setup.md).
--
-- Rules, all enforced here:
--   * Passes are only ever written by the stripe-webhook Edge Function (service role). The page cannot create or change one.
--   * One live pass per gallery. Buying again is allowed in the last 30 days before expiry and adds 12 months to the end date.
--   * At most pass_max_active live passes per person; banned people cannot buy; a person with 2 refunded passes cannot buy another.
--   * A refund or dispute revokes the pass at once (its link stops working).
--   * A member who also holds a pass uses the membership allowance first. If membership lapses, the pass keeps working for that one gallery.
--   * Deleting an account deletes its passes (on delete cascade).

-- Settings (edit in Table editor > ai_limits, no code change)
insert into public.ai_limits (key, value, note) values
  ('pass_enabled',    0,  '1 = Share pass is offered on the site. Keep 0 until the Stripe price and function secrets are set'),
  ('pass_ai',         10, 'Add text writes included with each Share pass (applies to passes bought from now on)'),
  ('pass_max_active', 20, 'Most live Share passes one person can hold at once')
on conflict (key) do nothing;

create table if not exists public.share_passes (
  id                    bigint generated always as identity primary key,
  user_id               uuid not null references auth.users on delete cascade,
  gid                   text not null check (char_length(gid) between 1 and 40),
  title                 text not null default '' check (char_length(title) <= 80),
  stripe_session        text unique,
  stripe_payment_intent text,
  amount                int,                                  -- pence paid
  ai_cap                int not null default 10,
  created_at            timestamptz not null default now(),
  expires_at            timestamptz not null,
  revoked_at            timestamptz                           -- refund or dispute
);
create index if not exists share_passes_user_gid on public.share_passes (user_id, gid);
create index if not exists share_passes_pi on public.share_passes (stripe_payment_intent);
alter table public.share_passes enable row level security;
drop policy if exists "own share passes read" on public.share_passes;
create policy "own share passes read" on public.share_passes for select using (auth.uid() = user_id);
drop policy if exists "admin share passes read" on public.share_passes;
create policy "admin share passes read" on public.share_passes for select using (public.is_admin());
-- No insert, update or delete policy: only the service role (the webhook) changes passes.

alter table public.ai_usage add column if not exists pass_id bigint references public.share_passes(id) on delete cascade;
create index if not exists ai_usage_pass on public.ai_usage (pass_id) where pass_id is not null;

-- ---------- helpers ----------
create or replace function public.share_pass_enabled() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select value from public.ai_limits where key = 'pass_enabled'), 0) = 1
$$;
revoke all on function public.share_pass_enabled() from public;
grant execute on function public.share_pass_enabled() to anon, authenticated;

-- Has this person a live (paid, not refunded, not expired) pass for this gallery? grace_days keeps links up a little after expiry.
create or replace function public.share_pass_live(uid uuid, p_gid text, grace_days int default 0) returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce(p_gid, '') <> '' and exists (select 1 from public.share_passes p
          where p.user_id = uid and p.gid = p_gid and p.revoked_at is null
            and p.expires_at > now() - make_interval(days => grace_days))
$$;
revoke all on function public.share_pass_live(uuid, text, int) from public, anon, authenticated;

-- For the page: is the offer on, and does the signed-in person hold a live pass for this gallery?
create or replace function public.share_pass_status(p_gid text) returns jsonb
language plpgsql stable security definer set search_path = public as $$
declare uid uuid := auth.uid(); en boolean := public.share_pass_enabled(); r jsonb;
begin
  if uid is null then return jsonb_build_object('enabled', en, 'pass', null); end if;
  select jsonb_build_object('expires_at', max(p.expires_at), 'ai_cap', sum(p.ai_cap), 'ai_used', sum(c.n))
    into r
    from public.share_passes p
    cross join lateral (select count(*)::int n from public.ai_usage u where u.pass_id = p.id and u.counted) c
   where p.user_id = uid and p.gid = left(coalesce(p_gid, ''), 40) and p.revoked_at is null and p.expires_at > now()
  having count(*) > 0;
  return jsonb_build_object('enabled', en, 'pass', r);
end $$;
revoke all on function public.share_pass_status(text) from public, anon;
grant execute on function public.share_pass_status(text) to authenticated;

-- For My account: every pass the person has bought.
create or replace function public.my_share_passes() returns jsonb
language sql stable security definer set search_path = public as $$
  select coalesce(jsonb_agg(jsonb_build_object('gid', p.gid, 'title', p.title, 'created_at', p.created_at, 'expires_at', p.expires_at, 'revoked', p.revoked_at is not null,
           'active', p.revoked_at is null and p.expires_at > now(), 'ai_cap', p.ai_cap,
           'ai_used', (select count(*) from public.ai_usage u where u.pass_id = p.id and u.counted)) order by p.expires_at desc), '[]'::jsonb)
    from public.share_passes p where p.user_id = auth.uid()
$$;
revoke all on function public.my_share_passes() from public, anon;
grant execute on function public.my_share_passes() to authenticated;

-- Server only: may this person start a pass checkout for this gallery? 'ok' or why not.
create or replace function public.share_pass_checkout_ok(p_user uuid, p_gid text) returns text
language plpgsql security definer set search_path = public as $$
declare mx int;
begin
  if not public.share_pass_enabled() then return 'off'; end if;
  if coalesce(p_gid, '') = '' or char_length(p_gid) > 40 then return 'badgid'; end if;
  if exists (select 1 from public.bans where user_id = p_user) then return 'banned'; end if;
  if exists (select 1 from public.profiles where user_id = p_user and plan = 'supporter') then return 'member'; end if;
  if (select count(*) from public.share_passes where user_id = p_user and revoked_at is not null) >= 2 then return 'blocked'; end if;
  select coalesce((select value from public.ai_limits where key = 'pass_max_active'), 20) into mx;
  if (select count(*) from public.share_passes where user_id = p_user and revoked_at is null and expires_at > now()) >= mx then return 'toomany'; end if;
  if exists (select 1 from public.share_passes where user_id = p_user and gid = p_gid and revoked_at is null and expires_at > now() + interval '30 days') then return 'already'; end if;
  return 'ok';
end $$;
revoke all on function public.share_pass_checkout_ok(uuid, text) from public, anon, authenticated;
grant execute on function public.share_pass_checkout_ok(uuid, text) to service_role;

-- Server only (webhook): record a paid pass. Safe to call twice for the same checkout session.
create or replace function public.grant_share_pass(p_user uuid, p_gid text, p_title text, p_session text, p_pi text, p_amount int) returns bigint
language plpgsql security definer set search_path = public as $$
declare existing bigint; start_at timestamptz; cap int; new_id bigint;
begin
  select id into existing from public.share_passes where stripe_session = p_session;
  if found then return existing; end if;
  select coalesce((select value from public.ai_limits where key = 'pass_ai'), 10) into cap;
  select greatest(now(), coalesce(max(expires_at), now())) into start_at
    from public.share_passes where user_id = p_user and gid = p_gid and revoked_at is null and expires_at > now();
  insert into public.share_passes (user_id, gid, title, stripe_session, stripe_payment_intent, amount, ai_cap, expires_at)
    values (p_user, left(p_gid, 40), left(coalesce(p_title, ''), 80), p_session, p_pi, p_amount, cap, start_at + interval '12 months')
    returning id into new_id;
  return new_id;
end $$;
revoke all on function public.grant_share_pass(uuid, text, text, text, text, int) from public, anon, authenticated;
grant execute on function public.grant_share_pass(uuid, text, text, text, text, int) to service_role;

-- Server only (webhook): a refund or dispute ends the pass(es) paid by that payment. Returns how many.
create or replace function public.revoke_share_pass(p_pi text) returns int
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  if coalesce(p_pi, '') = '' then return 0; end if;
  update public.share_passes set revoked_at = now() where stripe_payment_intent = p_pi and revoked_at is null;
  get diagnostics n = row_count;
  return n;
end $$;
revoke all on function public.revoke_share_pass(text) from public, anon, authenticated;
grant execute on function public.revoke_share_pass(text) to service_role;

-- ---------- link names: a pass is enough for that one gallery ----------
-- Same as sharenames.sql, except a name's owner needs EITHER membership OR a live pass for the gallery the name points at.
create or replace function public.share_name_sweep(p_name text) returns void
language sql security definer set search_path = public as $$
  delete from public.share_names s
   where s.name = p_name
     and ((s.released_at is not null and s.released_at < now() - interval '30 days')
       or (exists (select 1 from public.profiles p where p.user_id = s.user_id and p.plan <> 'supporter'
                    and coalesce(p.lapsed_at, '-infinity'::timestamptz) < now() - interval '90 days')
           and not public.share_pass_live(s.user_id, s.gid, 90)))
$$;
revoke all on function public.share_name_sweep(text) from public, anon, authenticated;

create or replace function public.claim_share_name(p_name text, p_gid text, p_title text, p_code text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); n text := lower(coalesce(p_name, '')); prob text; r public.share_names; cur public.share_names;
        v_gid text := left(coalesce(p_gid, ''), 40); active int;
begin
  if uid is null then return jsonb_build_object('ok', false, 'error', 'Sign in first.'); end if;
  if exists (select 1 from public.bans where user_id = uid) then
    return jsonb_build_object('ok', false, 'error', 'Choosing a link name is not available for this account.');
  end if;
  if not exists (select 1 from public.profiles where user_id = uid and plan = 'supporter') and not public.share_pass_live(uid, v_gid, 0) then
    return jsonb_build_object('ok', false, 'error', 'Choosing a link name needs membership or a Share pass for this gallery.');
  end if;
  if p_code is null or p_code !~ '^g-[zu][a-z2-7]+$' or char_length(p_code) > 60000 then
    return jsonb_build_object('ok', false, 'error', 'That gallery could not be kept under a link name (it may be too large). Try fewer rooms or paintings.');
  end if;
  prob := public.share_name_problem(n);
  if prob = 'invalid' then return jsonb_build_object('ok', false, 'error', 'Use 3 to 30 letters, numbers and single hyphens, with at least one letter.'); end if;
  if prob = 'reserved' then return jsonb_build_object('ok', false, 'error', 'That name is not available. Please choose another.'); end if;
  if (select count(*) from public.share_name_log where user_id = uid and at > now() - interval '24 hours') >= 20 then
    return jsonb_build_object('ok', false, 'error', 'You have changed link names a lot today. Please try again tomorrow.');
  end if;
  perform public.share_name_sweep(n);
  select * into r from public.share_names where name = n;
  if found and (r.user_id <> uid or r.blocked) then
    return jsonb_build_object('ok', false, 'error', 'That name is taken. Please choose another.');
  end if;
  if v_gid <> '' then
    select * into cur from public.share_names where user_id = uid and share_names.gid = v_gid and released_at is null;
    if found and cur.name <> n then
      update public.share_names set released_at = now(), code = null, updated_at = now() where name = cur.name;
    end if;
  end if;
  select count(*) into active from public.share_names where user_id = uid and released_at is null and name <> n;
  if active >= public.share_name_max() then
    return jsonb_build_object('ok', false, 'error', 'You already have ' || public.share_name_max() || ' link names. Release one first.');
  end if;
  if r.name is not null then
    update public.share_names set gid = v_gid, title = left(coalesce(p_title, ''), 80), code = p_code, released_at = null, updated_at = now() where name = n;
  else
    insert into public.share_names (name, user_id, gid, title, code) values (n, uid, v_gid, left(coalesce(p_title, ''), 80), p_code);
  end if;
  insert into public.share_name_log (user_id) values (uid);
  return jsonb_build_object('ok', true, 'name', n);
end $$;
revoke all on function public.claim_share_name(text, text, text, text) from public, anon;
grant execute on function public.claim_share_name(text, text, text, text) to authenticated;

-- Visitors: the packed gallery for a name, or null. Live while the owner is a member (or within 30 days of lapsing),
-- or the gallery has a live pass (or one that ended less than 30 days ago). Banned owners never resolve.
create or replace function public.get_share_code(p_name text) returns text
language sql stable security definer set search_path = public as $$
  select s.code from public.share_names s
   where s.name = lower(coalesce(p_name, '')) and s.released_at is null and not s.blocked and s.code is not null
     and not exists (select 1 from public.bans b where b.user_id = s.user_id)
     and (public.share_owner_live(s.user_id) or public.share_pass_live(s.user_id, s.gid, 30))
$$;
revoke all on function public.get_share_code(text) from public;
grant execute on function public.get_share_code(text) to anon, authenticated;

-- ---------- Add text with a pass ----------
-- Called by write-board only after the member route (ai_board_reserve) said no. Same safety stops: feature switch, per-minute, site per day.
create or replace function public.ai_board_reserve_pass(p_user uuid, p_gid text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare lim jsonb; pid bigint; cap int; used int; new_id bigint; any_live boolean;
  dstart timestamptz := date_trunc('day', now() at time zone 'utc') at time zone 'utc';
begin
  perform pg_advisory_xact_lock(hashtext('ai_board_site'));
  select coalesce(jsonb_object_agg(key, value), '{}'::jsonb) into lim from public.ai_limits;
  if coalesce((lim->>'enabled')::int, 1) = 0 then return jsonb_build_object('ok', false, 'code', 'off'); end if;
  if coalesce(p_gid, '') = '' or exists (select 1 from public.bans where user_id = p_user) then return jsonb_build_object('ok', false, 'code', 'nopass'); end if;
  any_live := public.share_pass_live(p_user, left(p_gid, 40), 0);
  if not any_live then return jsonb_build_object('ok', false, 'code', 'nopass'); end if;

  if (select count(*) from public.ai_usage where user_id = p_user and counted and created_at > now() - interval '1 minute')
       >= coalesce((lim->>'per_minute')::int, 3) then
    return jsonb_build_object('ok', false, 'code', 'minute');
  end if;

  select p.id, p.ai_cap, c.n into pid, cap, used
    from public.share_passes p
    cross join lateral (select count(*)::int n from public.ai_usage u where u.pass_id = p.id and u.counted) c
   where p.user_id = p_user and p.gid = left(p_gid, 40) and p.revoked_at is null and p.expires_at > now() and c.n < p.ai_cap
   order by p.expires_at limit 1;
  if pid is null then return jsonb_build_object('ok', false, 'code', 'pass_ai'); end if;

  if (select count(*) from public.ai_usage where counted and created_at >= dstart) >= coalesce((lim->>'site_per_day')::int, 500) then
    return jsonb_build_object('ok', false, 'code', 'site');
  end if;

  insert into public.ai_usage (user_id, pass_id) values (p_user, pid) returning id into new_id;
  return jsonb_build_object('ok', true, 'id', new_id, 'plan', 'pass', 'limit', cap, 'used', used + 1);
end $$;
revoke all on function public.ai_board_reserve_pass(uuid, text) from public, anon, authenticated;
grant execute on function public.ai_board_reserve_pass(uuid, text) to service_role;
