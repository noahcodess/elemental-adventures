-- Applied to the elemental-adventures Supabase project on 2026-12-14.
-- Active National Weather Service alerts (tornado, severe storm, flood, wind, heat...) for each resort.
create table if not exists public.weather_alerts (
  site text not null,
  id text not null,
  event text not null,
  severity text, urgency text, certainty text,
  headline text, description text, instruction text, area text,
  onset timestamptz, ends timestamptz, expires timestamptz,
  updated_at timestamptz not null default now(),
  primary key (site, id)
);
alter table public.weather_alerts enable row level security;
create policy "Anyone can read weather alerts" on public.weather_alerts for select to anon, authenticated using (true);
