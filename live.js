/* Live weather for the website: reads the weather the Supabase weather-sync job stores
   every 15 minutes (National Weather Service: DeLand Municipal Airport for Jacksonville, Downtown
   Los Angeles for Elemental L.A.) and hands it to each resort's Elemental Core. If anything fails, the app keeps running on its weather model. */
(function(){
  const cfg=window.EA_CONFIG, Core=window.EA_CORE;
  if(!cfg||!Core||!window.fetch)return;
  const headers={apikey:cfg.supabaseKey,Authorization:"Bearer "+cfg.supabaseKey};
  async function get(path){const r=await fetch(cfg.supabaseUrl+"/rest/v1/"+path,{headers});if(!r.ok)throw new Error(r.status);return r.json()}
  async function pullSite(core,site){
    if(!core)return false;
    try{
      const since=new Date(Date.now()-30*3600e3).toISOString();
      const [obs,fc,al]=await Promise.all([
        get("weather_obs?select=observed_at,temp_f,wind_mph,gust_mph,rain,lightning,cloud,fog,phrase,humidity,feels_f&site=eq."+site+"&observed_at=gte."+encodeURIComponent(since)+"&order=observed_at.asc"),
        get("weather_forecast?select=hour,temp_f,wind_mph,gust_mph,rain,lightning,cloud,pop,phrase,humidity,feels_f&site=eq."+site+"&order=hour.asc"),
        get("weather_alerts?select=event,severity,headline,description,instruction,area,onset,ends&site=eq."+site+"&order=onset.asc").catch(()=>null)
      ]);
      const ok=core.feedRows(cfg.weatherSource,obs,fc);
      if(al&&core.feedAlerts)core.feedAlerts(al);
      return ok;
    }catch(e){core.feedError("offline");return false}
  }
  async function pull(){
    const r=await Promise.all([pullSite(Core,"deland"),pullSite(window.EA_CORE_LA,"la")]);
    if(r.some(Boolean)&&window.EA_APP)window.EA_APP.refresh();
  }
  pull();setInterval(pull,(cfg.pollMinutes||5)*60e3);
  document.addEventListener("visibilitychange",()=>{if(!document.hidden)pull()});
})();
