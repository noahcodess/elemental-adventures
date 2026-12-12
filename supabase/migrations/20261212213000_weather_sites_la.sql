-- Weather for more than one resort: site = 'deland' (Jacksonville) or 'la' (Elemental L.A.)
alter table public.weather_obs add column if not exists site text not null default 'deland';
alter table public.weather_forecast add column if not exists site text not null default 'deland';
alter table public.weather_obs drop constraint if exists weather_obs_observed_at_key;
alter table public.weather_obs add constraint weather_obs_site_observed_at_key unique (site, observed_at);
alter table public.weather_forecast drop constraint if exists weather_forecast_pkey;
alter table public.weather_forecast add constraint weather_forecast_pkey primary key (site, hour);
create index if not exists weather_obs_site_time on public.weather_obs (site, observed_at desc);
