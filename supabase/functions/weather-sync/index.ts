// weather-sync: pulls National Weather Service conditions for each Elemental resort and stores
// them for the app (site = "deland" for Jacksonville, "la" for Elemental L.A.), plus active NWS alerts. Runs every 15 minutes from pg_cron.
import { createClient } from "npm:@supabase/supabase-js@2";

const UA = "(elemental-adventures app, github.com/noahcodess/elemental-adventures)";
const SITES = [
  { site: "deland", lat: 29.028, lon: -81.303, station: "KDED" },   // DeLand Municipal Airport, Florida
  { site: "la", lat: 34.0522, lon: -118.2437, station: "KCQT" },    // Downtown Los Angeles (USC)
];

const c2f = (c: number | null | undefined) => (c == null ? null : Math.round((c * 9) / 5 + 32));
const kmh2mph = (k: number | null | undefined) => (k == null ? null : Math.round(k * 0.621371));

async function nws(url: string) {
  const r = await fetch(url, { headers: { "User-Agent": UA, Accept: "application/geo+json" } });
  if (!r.ok) throw new Error(`${url} -> ${r.status}`);
  return r.json();
}

// Rain: 0 none, 1 light, 2 moderate, 3 heavy. Thunder heard at the station counts as lightning.
function readObservation(p: any) {
  let rain = 0, lightning = false;
  for (const w of p.presentWeather || []) {
    const kind = String(w.weather || "").toLowerCase(), inten = String(w.intensity || "").toLowerCase();
    if (kind.includes("thunder")) lightning = true;
    if (/rain|drizzle|shower|thunder|snow|ice|hail/.test(kind)) rain = Math.max(rain, inten === "heavy" ? 3 : inten === "light" ? 1 : 2);
  }
  const txt = String(p.textDescription || "").toLowerCase();
  if (txt.includes("thunder")) lightning = true;
  if (!rain && /rain|drizzle|shower|snow/.test(txt)) rain = txt.includes("heavy") ? 3 : txt.includes("light") ? 1 : 2;
  const mm = p.precipitationLastHour?.value;
  if (mm != null) { const inch = mm / 25.4; if (inch >= 0.3) rain = Math.max(rain, 3); else if (inch >= 0.1) rain = Math.max(rain, 2); }
  if (lightning) rain = Math.max(rain, 2);
  const amt: Record<string, number> = { CLR: 0, SKC: 0, FEW: 0.2, SCT: 0.45, BKN: 0.75, OVC: 1, VV: 1 };
  let cloud = 0; for (const l of p.cloudLayers || []) cloud = Math.max(cloud, amt[l.amount] ?? 0);
  return { rain, lightning, cloud, fog: /fog|mist/.test(txt) };
}

function readForecast(p: any) {
  const f = String(p.shortForecast || ""), low = f.toLowerCase(), pop = p.probabilityOfPrecipitation?.value ?? 0;
  let rain = 0, lightning = false;
  if (low.includes("thunder")) { lightning = pop >= 50; if (pop >= 40) rain = 2; }
  else if (/rain|shower|drizzle|snow/.test(low) && pop >= 50) rain = low.includes("heavy") ? 3 : /light|slight|chance/.test(low) ? 1 : 2;
  const cloud = /mostly cloudy/.test(low) ? 0.75 : /cloudy|overcast/.test(low) ? 0.95 : /partly/.test(low) ? 0.5 : /mostly sunny|mostly clear/.test(low) ? 0.25 : 0.1;
  const speeds = String(p.windSpeed || "").match(/\d+/g)?.map(Number) || [];
  const wind = speeds.length ? Math.max(...speeds) : null;
  return { temp_f: p.temperature, wind_mph: wind, gust_mph: wind == null ? null : Math.round(wind * 1.5), rain, lightning, cloud, pop, phrase: f, humidity: p.relativeHumidity?.value ?? null, feels_f: null };
}

async function syncSite(db: any, S: { site: string; lat: number; lon: number; station: string }) {
  const point = await nws(`https://api.weather.gov/points/${S.lat},${S.lon}`);
  // Always read the resort's own station; only fall back to the nearest listed one if it can't be reached.
  let station = S.station, obs: any;
  try { obs = await nws(`https://api.weather.gov/stations/${station}/observations?limit=8`); }
  catch (_) {
    const stations = await nws(point.properties.observationStations);
    station = (stations.features || [])[0].properties.stationIdentifier;
    obs = await nws(`https://api.weather.gov/stations/${station}/observations?limit=8`);
  }
  const obsRows = (obs.features || []).map((f: any) => {
    const p = f.properties, r = readObservation(p);
    return { site: S.site, observed_at: p.timestamp, station, temp_f: c2f(p.temperature?.value), wind_mph: kmh2mph(p.windSpeed?.value), gust_mph: kmh2mph(p.windGust?.value) ?? kmh2mph(p.windSpeed?.value), rain: r.rain, lightning: r.lightning, cloud: r.cloud, fog: r.fog, phrase: p.textDescription || null,
      humidity: p.relativeHumidity?.value == null ? null : Math.round(p.relativeHumidity.value), feels_f: c2f(p.heatIndex?.value ?? p.windChill?.value ?? p.temperature?.value) };
  }).filter((r: any) => r.temp_f != null);
  if (obsRows.length) { const { error } = await db.from("weather_obs").upsert(obsRows, { onConflict: "site,observed_at" }); if (error) throw error; }

  const fc = await nws(point.properties.forecastHourly);
  const fcRows = (fc.properties?.periods || []).slice(0, 48).map((p: any) => ({ site: S.site, hour: p.startTime, ...readForecast(p), updated_at: new Date().toISOString() }));
  if (fcRows.length) { const { error } = await db.from("weather_forecast").upsert(fcRows, { onConflict: "site,hour" }); if (error) throw error; }
  // Active alerts for the resort's exact location (tornado, severe thunderstorm, flood, wind, heat...).
  const al = await nws(`https://api.weather.gov/alerts/active?point=${S.lat},${S.lon}`);
  const clip = (t: any, n: number) => (t == null ? null : String(t).replace(/\s+/g, " ").trim().slice(0, n));
  const stamp = new Date().toISOString();
  const alRows = (al.features || []).map((f: any) => {
    const p = f.properties;
    return { site: S.site, id: String(p.id || f.id), event: p.event, severity: p.severity, urgency: p.urgency, certainty: p.certainty,
      headline: clip(p.headline, 300), description: clip(p.description, 1200), instruction: clip(p.instruction, 600), area: clip(p.areaDesc, 300),
      onset: p.onset || p.effective || null, ends: p.ends || p.expires || null, expires: p.expires || null, updated_at: stamp };
  });
  // Upsert what's active now, then drop anything for this site that wasn't in this pull (expired or cancelled).
  if (alRows.length) { const { error } = await db.from("weather_alerts").upsert(alRows, { onConflict: "site,id" }); if (error) throw error; }
  { const { error } = await db.from("weather_alerts").delete().eq("site", S.site).lt("updated_at", stamp); if (error) throw error; }
  return { site: S.site, station, observations: obsRows.length, forecastHours: fcRows.length, alerts: alRows.map((a: any) => a.event), latest: obsRows[0] || null };
}

Deno.serve(async () => {
  const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const results: any[] = [];
  for (const S of SITES) {
    try { results.push(await syncSite(db, S)); } catch (e) { results.push({ site: S.site, ok: false, error: String(e) }); }
  }
  await db.from("weather_forecast").delete().lt("hour", new Date(Date.now() - 2 * 3600e3).toISOString());
  await db.from("weather_obs").delete().lt("observed_at", new Date(Date.now() - 14 * 86400e3).toISOString());
  const ok = results.every((r) => r.ok !== false);
  return new Response(JSON.stringify({ ok, results }), { status: ok ? 200 : 500, headers: { "Content-Type": "application/json" } });
});
