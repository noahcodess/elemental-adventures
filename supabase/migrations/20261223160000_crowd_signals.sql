-- Real-world crowd signals for the crowd forecast, one row a day. Filled by the crowd-sync function.
create table if not exists public.crowd_signals (
  day date primary key,
  tsa integer,                      -- people screened at US airports that day (TSA)
  travel numeric,                   -- the week ending that day against the same week last year (1.02 = 2% more people flying)
  waits numeric,                    -- average posted wait across the big Orlando parks that day, in minutes
  wait_samples integer not null default 0,
  last_sample timestamptz,
  updated_at timestamptz not null default now()
);
alter table public.crowd_signals enable row level security;
create policy "Anyone can read crowd signals" on public.crowd_signals for select to anon, authenticated using (true);

-- travel: seven days of TSA counts against last year, averaging the same weekdays (364 days back) with the same dates,
-- so a holiday that moves to another weekday doesn't look like a jump.
create or replace function public.crowd_travel_refresh() returns void
language sql security invoker set search_path = '' as $$
  with w as (
    select a.day,
      (select avg(x.tsa) from public.crowd_signals x where x.day between a.day - 6 and a.day) as cur,
      (select count(x.tsa) from public.crowd_signals x where x.day between a.day - 6 and a.day) as n,
      (select avg(x.tsa) from public.crowd_signals x where x.day between a.day - 370 and a.day - 364) as wk,
      (select avg(x.tsa) from public.crowd_signals x where x.day between (a.day - 6 - interval '1 year')::date and (a.day - interval '1 year')::date) as dt
    from public.crowd_signals a where a.tsa is not null and a.day > current_date - 45)
  update public.crowd_signals s set travel = round(w.cur / ((w.wk + w.dt) / 2), 4)
  from w where w.day = s.day and w.n >= 6 and w.wk is not null and w.dt is not null;
$$;
revoke execute on function public.crowd_travel_refresh() from public, anon, authenticated;
grant execute on function public.crowd_travel_refresh() to service_role;
