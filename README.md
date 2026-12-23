# Elemental Adventures

The resort app for Elemental Adventures, a fictional theme park company: live wait times, delays, shows, hotels, weather and a crowd calendar for Elemental Jacksonville Resort (Elemental Lands and Elemental BETA).

**Website:** https://noahcodess.github.io/elemental-adventures/

## How it fits together

| File | What it does |
|---|---|
| `index.html` | The website. Built from `src/app.html`, don't edit it by hand. |
| `src/app.html` | The app's screens and styles (also published as the Claude artifact). |
| `engine.js` | **Elemental Core**: the simulation behind every number (calendar, weather, guests, delays, shows, waits). All tuning numbers are at the top. |
| `data.js` | Rides, shows and hotels, with descriptions from the Notion lore. |
| `stadium.js` | The ESPN Stadium schedule. Change it with `node tools/stadium.mjs`; the every-3-weeks update follows `tools/STADIUM_ROUTINE.md`. |
| `signals.js` | Saved real-world crowd numbers and published travel forecasts. The Claude app runs on this copy; the website adds live numbers on top. |
| `live.js` + `config.js` | Pulls live weather and crowd numbers from Supabase every 5 minutes. |
| `supabase/` | The database tables and the `weather-sync` and `crowd-sync` functions. |
| `brand/` | Full-size Elemental Adventures logos (transparent PNGs). |

## Live weather

A Supabase scheduled job runs `weather-sync` every 15 minutes. It reads the National Weather Service station at DeLand Municipal Airport (KDED) plus the hourly forecast and stores them in `weather_obs` and `weather_forecast`. The website reads those tables with the publishable key, which can only read. If live weather is unavailable, the app falls back to its built-in DeLand weather model.

## Crowds (Jacksonville)

Every day gets a demand number: the season, trips for holidays and school breaks, and the day of the week, then moved by real life. `crowd-sync` runs every 30 minutes and stores two things in `crowd_signals`: the average posted wait at seven big Orlando parks (from [Queue-Times.com](https://queue-times.com/), averaged from 10 AM to 8 PM) and TSA's daily airport counts against the same week a year earlier. Published travel forecasts go in `signals.js` by hand (`outlook`).

- **Days lock.** A day only uses numbers from the days before it, so today and the past never change. Days ahead keep moving, the nearest ones the most.
- **Hours and showtimes** follow the plan without live numbers, so they don't jump around.
- **Park limits** are in `TUNING.parks`: `full` is a comfortable full day, `holiday` is the stretched limit on the biggest holiday weeks. Past it, entry is limited and some people go to the Harbor or Celestial Park.
- **What's an estimate:** the season curve, holiday sizes and park limits were fitted by hand to 2025 and 2026 Orlando data. The feed only starts moving the forecast once it has a day with 8 or more readings.
- L.A. still uses the older calendar.

## Editing

1. Edit `src/app.html`, `engine.js` or `data.js`.
2. Run `python3 tools/build_site.py` to rebuild `index.html`.
3. Commit and push. GitHub Pages updates in a minute or two.
