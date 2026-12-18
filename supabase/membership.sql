-- makeyourown.gallery membership (Stripe): run once in the Supabase SQL editor AFTER schema.sql. Safe to re-run.
-- The page never writes these columns: only the stripe-webhook Edge Function (service role) does.
alter table public.profiles add column if not exists stripe_customer_id text unique;
alter table public.profiles add column if not exists member_until      timestamptz;   -- end of the paid period
alter table public.profiles add column if not exists member_interval   text check (member_interval in ('month','year'));
alter table public.profiles add column if not exists member_status     text;          -- active | past_due | cancelling

-- Webhook retries: an event id is applied once.
create table if not exists public.stripe_events (
  event_id    text primary key,
  type        text,
  received_at timestamptz not null default now()
);
alter table public.stripe_events enable row level security;   -- no policies: only the service role can touch it
