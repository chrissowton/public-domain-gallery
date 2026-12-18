-- "Write a board for me": fair-use limits and usage log. Safe to re-run. Run after schema.sql and uploads.sql.
-- All the numbers live in ONE table (ai_limits). Change them in Supabase > Table editor > ai_limits, no code change.

create table if not exists public.ai_limits (
  key   text primary key,
  value int  not null check (value >= 0),
  note  text
);
insert into public.ai_limits (key, value, note) values
  ('enabled',             1,   '1 = feature on, 0 = switched off for everyone straight away'),
  ('free_per_month',      0,   'Writes a free account can make each calendar month (UTC); 0 = members only'),
  ('supporter_per_month', 300, 'Writes a supporter can make each calendar month (UTC)'),
  ('per_minute',          3,   'Most writes one person can make in any one minute'),
  ('site_per_day',        500, 'Most writes across the whole site each day (UTC): the safety stop on cost')
on conflict (key) do nothing;
alter table public.ai_limits enable row level security;
drop policy if exists "ai limits readable" on public.ai_limits;
create policy "ai limits readable" on public.ai_limits for select using (auth.uid() is not null);
drop policy if exists "admin edits ai limits" on public.ai_limits;
create policy "admin edits ai limits" on public.ai_limits for all using (public.is_admin()) with check (public.is_admin());

-- One row per write. Only the server function adds rows. A write that fails is marked counted = false so it is not charged to the member.
create table if not exists public.ai_usage (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references auth.users(id) on delete cascade,
  created_at timestamptz not null default now(),
  counted    boolean not null default true
);
create index if not exists ai_usage_user_time on public.ai_usage (user_id, created_at);
create index if not exists ai_usage_time on public.ai_usage (created_at);
alter table public.ai_usage enable row level security;
drop policy if exists "own ai usage" on public.ai_usage;
create policy "own ai usage" on public.ai_usage for select using (user_id = auth.uid());
drop policy if exists "admin ai usage" on public.ai_usage;
create policy "admin ai usage" on public.ai_usage for select using (public.is_admin());

-- Checks every limit and records the write in one step (locked, so two quick clicks cannot slip past). Server only.
create or replace function public.ai_board_reserve(p_user uuid) returns jsonb
language plpgsql security definer set search_path = public as $$
declare
  lim  jsonb;
  pl   text;
  cap  int;
  used int;
  new_id bigint;
  mstart timestamptz := date_trunc('month', now() at time zone 'utc') at time zone 'utc';
  dstart timestamptz := date_trunc('day',   now() at time zone 'utc') at time zone 'utc';
begin
  perform pg_advisory_xact_lock(hashtext('ai_board_site'));
  select coalesce(jsonb_object_agg(key, value), '{}'::jsonb) into lim from public.ai_limits;
  if coalesce((lim->>'enabled')::int, 1) = 0 then return jsonb_build_object('ok', false, 'code', 'off'); end if;

  select plan into pl from public.profiles where user_id = p_user;
  pl := coalesce(pl, 'free');
  cap := coalesce((lim->>(case when pl = 'supporter' then 'supporter_per_month' else 'free_per_month' end))::int, 0);

  if (select count(*) from public.ai_usage where user_id = p_user and counted and created_at > now() - interval '1 minute')
       >= coalesce((lim->>'per_minute')::int, 3) then
    return jsonb_build_object('ok', false, 'code', 'minute');
  end if;

  select count(*) into used from public.ai_usage where user_id = p_user and counted and created_at >= mstart;
  if used >= cap then
    return jsonb_build_object('ok', false, 'code', 'month', 'plan', pl, 'limit', cap, 'used', used);
  end if;

  if (select count(*) from public.ai_usage where counted and created_at >= dstart) >= coalesce((lim->>'site_per_day')::int, 500) then
    return jsonb_build_object('ok', false, 'code', 'site');
  end if;

  insert into public.ai_usage (user_id) values (p_user) returning id into new_id;
  return jsonb_build_object('ok', true, 'id', new_id, 'plan', pl, 'limit', cap, 'used', used + 1);
end $$;

create or replace function public.ai_board_refund(p_id bigint) returns void
language sql security definer set search_path = public as $$
  update public.ai_usage set counted = false where id = p_id;
$$;

revoke all on function public.ai_board_reserve(uuid) from public, anon, authenticated;
revoke all on function public.ai_board_refund(bigint) from public, anon, authenticated;
grant execute on function public.ai_board_reserve(uuid) to service_role;
grant execute on function public.ai_board_refund(bigint) to service_role;
