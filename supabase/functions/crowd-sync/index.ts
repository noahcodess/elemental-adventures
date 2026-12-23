// crowd-sync: the real numbers behind the crowd forecast. Runs every 30 minutes from pg_cron.
//  1) Orlando park waits: the average posted wait across seven big Orlando parks (live data from Queue-Times.com),
//     averaged through the day from 10 AM to 8 PM. Only the average is kept, never a park or a ride.
//  2) Air travel: TSA's daily checkpoint counts, compared with the same week a year earlier.
import { createClient } from "npm:@supabase/supabase-js@2";

const UA = "Mozilla/5.0 (compatible; elemental-adventures/1.0; +https://github.com/noahcodess/elemental-adventures)";
const PARKS = [6, 5, 7, 8, 65, 64, 334];
const DAY = 86400e3;
const iso = (t: number) => new Date(t).toISOString().slice(0, 10);
function eastern() {
  const p: Record<string, string> = {};
  new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23" })
    .formatToParts(new Date()).forEach((x) => (p[x.type] = x.value));
  return { day: `${p.year}-${p.month}-${p.day}`, h: +p.hour + +p.minute / 60, year: +p.year };
}

async function parkWaits() {
  const per: number[] = [];
  for (const id of PARKS) {
    try {
      const r = await fetch(`https://queue-times.com/parks/${id}/queue_times.json`, { headers: { "User-Agent": UA } });
      if (!r.ok) continue;
      const j = await r.json(), rides = [...(j.rides || []), ...(j.lands || []).flatMap((l: any) => l.rides || [])];
      const w = rides.filter((x: any) => x.is_open && x.wait_time > 0 && !/single rider/i.test(x.name || "")).map((x: any) => +x.wait_time);
      if (w.length >= 5) per.push(w.reduce((a: number, b: number) => a + b, 0) / w.length);
    } catch (_) { /* one park missing is fine */ }
  }
  return per.length >= 4 ? { avg: per.reduce((a, b) => a + b, 0) / per.length, parks: per.length } : null;
}

async function tsaPage(url: string) {
  const r = await fetch(url, { headers: { "User-Agent": UA, Accept: "text/html" } });
  if (!r.ok) throw new Error(`TSA ${r.status}`);
  const text = (await r.text()).replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ");
  const out: Record<string, number> = {};
  for (const m of text.matchAll(/(\d{1,2})\/(\d{1,2})\/(20\d\d)\s+([\d,]{6,})/g)) out[`${m[3]}-${m[1].padStart(2, "0")}-${m[2].padStart(2, "0")}`] = +m[4].replace(/,/g, "");
  return out;
}

Deno.serve(async () => {
  const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const now = eastern(), out: any = { day: now.day };
  if (now.h >= 10 && now.h < 20) {
    try {
      const { data: row } = await db.from("crowd_signals").select("waits,wait_samples,last_sample").eq("day", now.day).maybeSingle();
      if (!row?.last_sample || Date.now() - Date.parse(row.last_sample) > 20 * 60e3) {   // at most one reading every 20 minutes
        const w = await parkWaits();
        if (w) {
          const n = row?.wait_samples || 0, avg = ((+(row?.waits || 0)) * n + w.avg) / (n + 1);
          const { error } = await db.from("crowd_signals").upsert({ day: now.day, waits: +avg.toFixed(2), wait_samples: n + 1, last_sample: new Date().toISOString(), updated_at: new Date().toISOString() });
          if (error) throw error;
          out.waits = { reading: +w.avg.toFixed(1), parks: w.parks, dayAverage: +avg.toFixed(1), samples: n + 1 };
        }
      } else out.waits = "recent";
    } catch (e) { out.waitsError = String(e); }
  }
  try {
    const { data: last } = await db.from("crowd_signals").select("day").not("tsa", "is", null).order("day", { ascending: false }).limit(1);
    const newest = last?.[0]?.day as string | undefined;
    if (!newest || Date.parse(now.day) - Date.parse(newest) >= 2 * DAY || now.h >= 9 && newest < iso(Date.parse(now.day) - DAY)) {
      const all = await tsaPage("https://www.tsa.gov/travel/passenger-volumes");
      const { count } = await db.from("crowd_signals").select("day", { count: "exact", head: true }).lt("day", `${now.year}-01-01`).not("tsa", "is", null);
      if (!count) for (const y of [now.year - 1]) { try { Object.assign(all, await tsaPage(`https://www.tsa.gov/travel/passenger-volumes/${y}`)); } catch (e) { out.tsaPrev = String(e); } }
      const days = Object.keys(all).sort();
      if (days.length) {
        const rows = days.map((day) => ({ day, tsa: all[day] }));
        for (let i = 0; i < rows.length; i += 400) { const { error } = await db.from("crowd_signals").upsert(rows.slice(i, i + 400), { onConflict: "day" }); if (error) throw error; }
      }
      out.tsa = { rows: days.length, newest: days[days.length - 1] };
    }
    const { error } = await db.rpc("crowd_travel_refresh"); if (error) throw error;
  } catch (e) { out.tsaError = String(e); }
  return new Response(JSON.stringify(out), { headers: { "Content-Type": "application/json" } });
});
