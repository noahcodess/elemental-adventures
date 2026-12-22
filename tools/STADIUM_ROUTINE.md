# ESPN Stadium: the every-3-weeks update

This is the playbook for the scheduled task that keeps the ESPN Stadium schedule full. It wakes up every Saturday, but only does the work every third one.

## The steps

1. **Check if it's due.** `node tools/stadium.mjs status`. If it says NOT DUE, stop right there. Change nothing. If a run was missed, the next Saturday picks it up on its own.
2. **Recheck what's booked.** Open the source for each real event in the next 3 months, and any further out that you have room for. If it moved, change the date. If it's canceled, remove it. If it's sold out or renamed, fix the text.
3. **Is there room?** If big events are already booked with no month empty out to the 9-month line, skip the new research. Just fill the league (step 5) and finish.
4. **Research new real events.** Aim for 2 to 5 new big ones, spread out, for the open weeks out to the 9-month line. See "What fits" below. Write them to a file and run `node tools/stadium.mjs add new.json`. Adding an event on a Field Day date bumps the game off by itself.
   Add field-crew days around anything that changes the floor: `node tools/stadium.mjs block blocks.json`.
5. **Fill in Field Day.** `node tools/stadium.mjs league YYYY-MM-DD` with the 9-month line (August 21 at the latest for the 2027 season). It leaves booked days alone. The league season rests in late August and September, after the Cup Final.
6. **Check the rules.** `node tools/stadium.mjs check` must pass. Never commit a schedule that fails.
7. **Stamp it.** `node tools/stadium.mjs done YYYY-MM-DD` with today's date. This sets the next run.
8. **Build and test.** `python3 tools/build_site.py`, then `node tools/smoke.mjs`.
9. **Push.** Commit to `main` with a short message. The website updates in a minute or two.
10. **Update the artifact.** Slug `6b111853-6dbf-4594-8bfe-cc5723837fbb`. Only `stadium.js` changed, so send only that file, on top of the live version.
11. **Notion, only if the lore changed.** New dates do not go in Notion. A new yearly tradition, team or rule does, as one or two lines under ESPN Stadium on the Jacksonville page (`362ce0938bf780b69d91c89dc585f498`). Never open any other Notion page and never use Notion search.
12. **Add one line to the log** at the bottom of this file, before the commit in step 9.

## The rules (the tool enforces most of these)

- The stadium holds 50,000. One event a day. Never more than 14 days with nothing on.
- Book up to 9 months ahead, never past 10. Real stadiums this size sell about 6 to 8 months out; the biggest ones reach about 11.
- **Most big events run more than one day.** Concerts are usually 3 nights, Friday to Sunday. Monster trucks, tournaments and anything else that takes days to set up should get 2 or 3 days too. Give each day its own entry with the same `run`, plus `day` and `of` (add `"night":1` if they're nights).
- **Book names people know.** Check how big the artist is. Relatively big is the goal (think Morgan Wallen, Kenny Chesney, Jonas Brothers, Imagine Dragons), not the very biggest stars like Drake, and not acts most families haven't heard of. Mix the styles so it isn't all country.
- **Check that they're free.** An artist can only be booked on dates they aren't playing somewhere else, and only if a stadium show in Florida is something they'd really do.
- Concerts stay at or under a quarter of the big event days.
- **Yearly traditions, always booked:** Fourth of July Parade and Fireworks (plus a warm-up on July 3), Team Water vs. Team Fire on the first Sunday of August, Christmas Eve Parade, New Year's Eve Light Show, Memorial Day Tribute, First Responders Night on September 11. New holiday parades and light shows are welcome.
- **Tournaments:** local lacrosse, football and soccer tournaments play their finals here over 2 or 3 days, every month or two.
- **Field Day comes last.** It moves for everything else. Aim for 4 or 5 games a month from February to August. Fewer is fine when a month is packed.
- Cool months: weekday 6 PM games plus 1 PM matinees on Thursdays and weekends. The matinees pull people out of the parks at their busiest hours.
- May to September: evenings only. Afternoons are too hot and that's when lightning hits.
- Never invent a real event. Every one needs the real name, date, place and a source link, because the app shows them. If a date isn't announced, wait for the next run and leave a lead below.
- Never guess at hurricanes. Storm closures come only from the live weather data.
- Never name a real theme park ride or restaurant, and leave out the hotels under construction.

## What fits

Real events that happen in or near Florida or on the East Coast, and could believably be held at or moved to a 50,000-seat stadium in DeLand: bowl games and college kickoffs, spring football, high school finals, MLS, NWSL and national team soccer, rugby, lacrosse, flag football, Monster Jam, Supercross, show jumping, rodeo, drum corps and marching band finals, Banana Ball, air and skydiving shows, holiday events, and a few concerts.

Good places to look: camping world stadium, Hard Rock Stadium, EverBank Stadium and Daytona event calendars; floridacitrussports, orlandocitysc, orlandostorm / theufl, pll, mlr, ussoccer, monsterjam, supercrosslive, supermotocross, dci, bands of america, thesavannahbananas, fhsaa, usef, world equestrian center Ocala, gohatters (Stetson, DeLand).

**Floor changes and field-crew days**

| Event | Before | After |
|---|---|---|
| Dirt (trucks, bikes) | 4 to 5 days | 5 days for dirt out, grass in |
| Sand (horses, rodeo) | 4 days | 4 to 5 days |
| Concert stage | 2 to 3 days | 2 days |
| Ball diamond | 3 days | 3 days |

Put two dirt or sand events close together when you can, so the grass is only torn out once.

## An event

```json
{"id":"monster-jam-27","d":"2027-03-27","t":17,"len":3,"gates":4.5,"k":"trucks","type":"real","name":"Monster Jam","att":39000,
 "desc":"Two or three short, fun sentences.",
 "real":{"name":"...","when":"...","where":"...","url":"https://..."}}
```

`t` is the start in 24-hour time (17.5 is 5:30 PM). `len` is hours. `att` is the crowd, 50,000 at most. `k` picks the art: football, classic, flag, states, soccer, womens, miami, kickball, bananas, ultimate, lacrosse, rugby, trucks, moto, horses, concert, band, sky, fireworks, cup, guests, practice, states, and the simple stand-ins parade, lights, tribute, tlax, tfoot, tsoccer. `type` is `real`, `invited`, `original` (Elemental's own) or `league`. Use `invited` for a real star booked for a show that isn't really happening. It needs a `fake` line saying plainly that Elemental made it up, because the website is public. If a real event gets extra made-up days, say so in `real.note`. The page shows the start and end time, so make `len` realistic: soccer about 2 hours, football 3 to 3.5, concerts 3.5 to 4. `free` means free for hotel guests.

Every image has words on its screen, so check the art still makes sense for a new event (`football` says Water vs Fire, `classic` says Game Day, `states` says State Finals, `miami` says Orlando and Miami, `fireworks` says Happy 4th, `band` says Finals).

## Leads to check

- UFL Orlando Storm: 2027 schedule wasn't out yet
- PLL: 2027 tour dates weren't announced
- Bands of America Florida Regional: 2027 date and place TBD
- SuperMotocross playoffs (Sept 11, 18, 25, 2027): places announced in January
- Gold Cup (June 17 to July 11, 2027): draw is April 8
- Hondo Rodeo Fest: three days in Tampa in late February. A great fit for 2028
- U2 plays Miami August 13 and 14, 2027, the same weekend as the Field Day Cup semifinals
- Father's Day lacrosse in Palm Coast: 2027 dates not announced
- Stetson football: 2027 schedule not posted

## Log

- 2026-12-21: First schedule. 84 dates through Sept 25, 2027.
- 2026-12-22: Stadium grew to 50,000. Added parades, light shows, tournaments and 3-night concerts. Field Day dropped to 4 or 5 a month. 92 dates.
