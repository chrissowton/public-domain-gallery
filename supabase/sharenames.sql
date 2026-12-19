-- makeyourown.gallery member link names: run once in the Supabase SQL editor AFTER supabase/schema.sql and supabase/uploads.sql.
-- Safe to re-run. Try it on a TEST Supabase project first.
--
-- Everyone can share a gallery by link (the gallery is packed into the link itself). Members (profiles.plan = 'supporter')
-- can also pick the end of the web address:  https://makeyourown.gallery/your-name
-- The packed gallery is stored here under that name; the page looks it up by name (see app/index.html and app/sharenames.js).
--
-- Rules, all enforced here so the page cannot bypass them:
--   * 3 to 30 characters: a-z, 0-9 and single hyphens, never at the start or end, at least one letter.
--   * Unique. A name belongs to one gallery of one member.
--   * Reserved words, site folders and institution names (kind 'exact') and offensive or impersonating fragments
--     (kind 'contains', checked after turning 0 1 3 4 5 7 8 into o i e a s t b) are refused. Edit table share_name_terms to change the lists.
--   * Up to 10 names at once per member; 20 changes per rolling 24 hours (claim, change, release).
--   * Only members can claim or change a name. If membership lapses (plan leaves 'supporter') links keep working for 30 days,
--     then stop working. The member keeps the name and gets the links back if they rejoin. 90 days after the lapse the names are released.
--   * A name a member lets go of, or replaces with another, is held for 30 days for that member alone (so a link already sent
--     cannot be taken over by someone else), then it is free.
--   * Banned members (table bans) and rows with blocked = true never resolve. To take a link down: set blocked = true in the Table editor.

alter table public.profiles add column if not exists lapsed_at timestamptz;

create or replace function public.profile_plan_changed() returns trigger
language plpgsql as $$
begin
  if old.plan = 'supporter' and new.plan <> 'supporter' then new.lapsed_at := now();
  elsif new.plan = 'supporter' then new.lapsed_at := null;
  end if;
  return new;
end $$;
drop trigger if exists profile_plan_changed on public.profiles;
create trigger profile_plan_changed before update of plan on public.profiles
  for each row execute function public.profile_plan_changed();

create table if not exists public.share_names (
  name        text primary key check (name ~ '^[a-z0-9]+(-[a-z0-9]+)*$' and char_length(name) between 3 and 30),
  user_id     uuid not null references auth.users on delete cascade,
  gid         text not null default '' check (char_length(gid) <= 40),    -- which of the member's galleries (same gid as in the page)
  title       text not null default '' check (char_length(title) <= 80),
  code        text check (code is null or (char_length(code) <= 60000 and code ~ '^g-[zu][a-z2-7]+$')),   -- the packed gallery; null once released
  blocked     boolean not null default false,
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  released_at timestamptz
);
create index if not exists share_names_user_idx on public.share_names (user_id);
create unique index if not exists share_names_gid_idx on public.share_names (user_id, gid) where released_at is null and gid <> '';
alter table public.share_names enable row level security;
drop policy if exists "own share names read" on public.share_names;
create policy "own share names read" on public.share_names for select using (auth.uid() = user_id);
-- No insert, update or delete policy: members change names only through the functions below.

create table if not exists public.share_name_log (
  user_id uuid not null references auth.users on delete cascade,
  at      timestamptz not null default now()
);
create index if not exists share_name_log_idx on public.share_name_log (user_id, at desc);
alter table public.share_name_log enable row level security;

create table if not exists public.share_name_terms (
  term text not null,
  kind text not null check (kind in ('exact', 'contains')),
  primary key (term, kind)
);
alter table public.share_name_terms enable row level security;

-- Starting lists. Add or delete rows in the Table editor at any time.
insert into public.share_name_terms (term, kind) values
 -- site folders, files and routes (a real file always wins over a link name, but keep them clear)
 ('img','exact'),('models','exact'),('music','exact'),('fonts','exact'),('env','exact'),('textures','exact'),('designer','exact'),('tp','exact'),
 ('sculpt','exact'),('cut','exact'),('library','exact'),('index','exact'),('privacy','exact'),('review','exact'),('uploads','exact'),('upload-terms','exact'),
 ('account','exact'),('notes','exact'),('intros','exact'),('tags','exact'),('galleries','exact'),('collections','exact'),('version','exact'),
 ('www','exact'),('api','exact'),('app','exact'),('admin','exact'),('administrator','exact'),('root','exact'),('help','exact'),('support','exact'),
 ('contact','exact'),('about','exact'),('terms','exact'),('login','exact'),('logout','exact'),('signin','exact'),('signup','exact'),('sign-in','exact'),
 ('sign-up','exact'),('auth','exact'),('new','exact'),('share','exact'),('shared','exact'),('gallery','exact'),('gallery-maker','exact'),
 ('browse','exact'),('visit','exact'),('design','exact'),('designer','exact'),('games','exact'),('members','exact'),('member','exact'),
 ('membership','exact'),('supporter','exact'),('supporters','exact'),('donate','exact'),('pricing','exact'),('shop','exact'),('blog','exact'),
 ('news','exact'),('mail','exact'),('email','exact'),('test','exact'),('demo','exact'),('example','exact'),('official','exact'),('staff','exact'),
 ('team','exact'),('security','exact'),('abuse','exact'),('report','exact'),('takedown','exact'),('legal','exact'),('status','exact'),
 ('static','exact'),('assets','exact'),('cdn','exact'),('null','exact'),('undefined','exact'),('robots','exact'),('sitemap','exact'),('favicon','exact'),
 -- well-known museums and galleries (names that would pass for the real institution)
 ('louvre','exact'),('tate','exact'),('tate-modern','exact'),('tate-britain','exact'),('uffizi','exact'),('prado','exact'),('met','exact'),
 ('metmuseum','exact'),('moma','exact'),('rijksmuseum','exact'),('rijks','exact'),('hermitage','exact'),('orsay','exact'),('musee-dorsay','exact'),
 ('guggenheim','exact'),('getty','exact'),('frick','exact'),('national-gallery','exact'),('nationalgallery','exact'),('british-museum','exact'),
 ('britishmuseum','exact'),('vam','exact'),('smithsonian','exact'),('vatican','exact'),('van-gogh-museum','exact'),('vangoghmuseum','exact'),
 ('royal-academy','exact'),('royalacademy','exact'),('nga','exact'),('mauritshuis','exact'),('pompidou','exact'),('centre-pompidou','exact'),
 -- impersonation: anything that claims to be the site itself
 ('makeyourown','contains'),('makeyourowngallery','contains'),
 -- offensive fragments (kept to words with no common innocent use inside other words)
 ('fuck','contains'),('shit','contains'),('cunt','contains'),('nigg','contains'),('fagg','contains'),('whore','contains'),('slut','contains'),
 ('porn','contains'),('rapist','contains'),('hitler','contains'),('nazi','contains'),('paedo','contains'),('pedophil','contains'),
 ('kkk','contains'),('jihad','contains'),('bastard','contains'),('twat','contains'),('wank','contains'),('dildo','contains'),('cocksuck','contains')
on conflict do nothing;

create or replace function public.share_name_max() returns int language sql immutable as $$ select 10 $$;

-- Is this member allowed to have working links right now? Supporter, or lapsed less than 30 days ago, and not banned.
create or replace function public.share_owner_live(uid uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.profiles p
                  where p.user_id = uid
                    and (p.plan = 'supporter' or (p.lapsed_at is not null and p.lapsed_at > now() - interval '30 days')))
     and not exists (select 1 from public.bans b where b.user_id = uid)
$$;

-- null when the name is acceptable, otherwise 'invalid' or 'reserved'.
create or replace function public.share_name_problem(p_name text) returns text
language plpgsql stable security definer set search_path = public as $$
declare n text := lower(coalesce(p_name, '')); flat text;
begin
  if n !~ '^[a-z0-9]+(-[a-z0-9]+)*$' or char_length(n) not between 3 and 30 or n !~ '[a-z]' then return 'invalid'; end if;
  if exists (select 1 from public.share_name_terms where kind = 'exact' and term = n) then return 'reserved'; end if;
  flat := replace(n, '-', '');
  if exists (select 1 from public.share_name_terms t where t.kind = 'contains'
              and (position(t.term in flat) > 0 or position(t.term in translate(flat, '0134578', 'oieastb')) > 0)) then return 'reserved'; end if;
  return null;
end $$;

-- Free up a name nobody can use any more: held 30 days after release, or owner lapsed for over 90 days.
create or replace function public.share_name_sweep(p_name text) returns void
language sql security definer set search_path = public as $$
  delete from public.share_names s
   where s.name = p_name
     and ((s.released_at is not null and s.released_at < now() - interval '30 days')
       or exists (select 1 from public.profiles p where p.user_id = s.user_id and p.plan <> 'supporter'
                   and coalesce(p.lapsed_at, '-infinity'::timestamptz) < now() - interval '90 days'))
$$;
revoke all on function public.share_name_sweep(text) from public, anon, authenticated;

-- For the page while typing: 'ok' | 'mine' | 'invalid' | 'reserved' | 'taken'
create or replace function public.share_name_status(p_name text) returns text
language plpgsql security definer set search_path = public as $$
declare n text := lower(coalesce(p_name, '')); prob text; r public.share_names;
begin
  if auth.uid() is null then return 'invalid'; end if;
  prob := public.share_name_problem(n);
  if prob is not null then return prob; end if;
  perform public.share_name_sweep(n);
  select * into r from public.share_names where name = n;
  if not found then return 'ok'; end if;
  if r.user_id = auth.uid() and not r.blocked then return 'mine'; end if;
  return 'taken';
end $$;

-- Claim a name for a gallery, or change which name a gallery has, or refresh the gallery stored under a name you own.
-- Returns {"ok":true,"name":...} or {"ok":false,"error":"text to show"}.
create or replace function public.claim_share_name(p_name text, p_gid text, p_title text, p_code text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); n text := lower(coalesce(p_name, '')); prob text; r public.share_names; cur public.share_names;
        v_gid text := left(coalesce(p_gid, ''), 40); active int;
begin
  if uid is null then return jsonb_build_object('ok', false, 'error', 'Sign in first.'); end if;
  if not exists (select 1 from public.profiles where user_id = uid and plan = 'supporter')
     or exists (select 1 from public.bans where user_id = uid) then
    return jsonb_build_object('ok', false, 'error', 'Choosing a link name is a members-only extra.');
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
  -- a gallery has one name: the old one is held for 30 days for this member alone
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

-- Let a name go. The link stops working at once; the name is held for you for 30 days, then it is free.
create or replace function public.release_share_name(p_name text) returns boolean
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); n int;
begin
  if uid is null then return false; end if;
  update public.share_names set released_at = now(), code = null, updated_at = now()
   where name = lower(p_name) and user_id = uid and released_at is null;
  get diagnostics n = row_count;
  if n > 0 then insert into public.share_name_log (user_id) values (uid); end if;
  return n > 0;
end $$;

-- Public: the packed gallery for a name, or null. Works for visitors who are not signed in.
create or replace function public.get_share_code(p_name text) returns text
language sql stable security definer set search_path = public as $$
  select s.code from public.share_names s
   where s.name = lower(coalesce(p_name, '')) and s.released_at is null and not s.blocked
     and s.code is not null and public.share_owner_live(s.user_id)
$$;

revoke all on function public.share_name_status(text), public.claim_share_name(text, text, text, text), public.release_share_name(text) from public, anon;
grant execute on function public.share_name_status(text), public.claim_share_name(text, text, text, text), public.release_share_name(text) to authenticated;
revoke all on function public.get_share_code(text) from public;
grant execute on function public.get_share_code(text) to anon, authenticated;
revoke all on function public.share_name_problem(text), public.share_owner_live(uuid) from public, anon, authenticated;
