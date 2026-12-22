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
| `live.js` + `config.js` | Pulls live weather from Supabase every 5 minutes. |
| `supabase/` | The database tables and the `weather-sync` function. |
| `brand/` | Full-size Elemental Adventures logos (transparent PNGs). |

## Live weather

A Supabase scheduled job runs `weather-sync` every 15 minutes. It reads the National Weather Service station at DeLand Municipal Airport (KDED) plus the hourly forecast and stores them in `weather_obs` and `weather_forecast`. The website reads those tables with the publishable key, which can only read. If live weather is unavailable, the app falls back to its built-in DeLand weather model.

## Editing

1. Edit `src/app.html`, `engine.js` or `data.js`.
2. Run `python3 tools/build_site.py` to rebuild `index.html`.
3. Commit and push. GitHub Pages updates in a minute or two.
