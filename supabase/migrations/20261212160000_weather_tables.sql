-- Applied to the elemental-adventures Supabase project on 2026-12-12.
create extension if not exists pg_cron;
create extension if not exists pg_net with schema extensions;

create table if not exists public.weather_obs (
  id bigint generated always as identity primary key,
  observed_at timestamptz not null unique,
  station text not null,
  temp_f numeric, wind_mph numeric, gust_mph numeric,
  rain smallint not null default 0,          -- 0 none, 1 light, 2 moderate, 3 heavy
  lightning boolean not null default false,
  cloud numeric, fog boolean not null default false,
  phrase text, fetched_at timestamptz not null default now()
);
create table if not exists public.weather_forecast (
  hour timestamptz primary key,
  temp_f numeric, wind_mph numeric, gust_mph numeric,
  rain smallint not null default 0, lightning boolean not null default false,
  cloud numeric, pop smallint, phrase text, updated_at timestamptz not null default now()
);
alter table public.weather_obs enable row level security;
alter table public.weather_forecast enable row level security;
create policy "Anyone can read weather observations" on public.weather_obs for select to anon, authenticated using (true);
create policy "Anyone can read the forecast" on public.weather_forecast for select to anon, authenticated using (true);
create index if not exists weather_obs_observed_at_idx on public.weather_obs (observed_at desc);

-- Scheduled separately with cron.schedule('weather-sync-every-15-min', '*/15 * * * *', ...)
-- calling https://ixbyvrwrjdxsdxjjrhzj.supabase.co/functions/v1/weather-sync

-- 2026-12-12: humidity and feels-like for the weather screen
alter table public.weather_obs add column if not exists humidity numeric, add column if not exists feels_f numeric;
alter table public.weather_forecast add column if not exists humidity numeric, add column if not exists feels_f numeric;
