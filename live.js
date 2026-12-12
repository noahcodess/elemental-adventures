/* Live weather for the website: reads the weather the Supabase weather-sync job stores
   every 15 minutes (National Weather Service, DeLand Municipal Airport) and hands it to
   the Elemental Core. If anything fails, the app keeps running on its weather model. */
(function(){
  const cfg=window.EA_CONFIG, Core=window.EA_CORE;
  if(!cfg||!Core||!window.fetch)return;
  const headers={apikey:cfg.supabaseKey,Authorization:"Bearer "+cfg.supabaseKey};
  async function get(path){const r=await fetch(cfg.supabaseUrl+"/rest/v1/"+path,{headers});if(!r.ok)throw new Error(r.status);return r.json()}
  async function pull(){
    try{
      const since=new Date(Date.now()-30*3600e3).toISOString();
      const [obs,fc]=await Promise.all([
        get("weather_obs?select=observed_at,temp_f,wind_mph,gust_mph,rain,lightning,cloud,fog,phrase,humidity,feels_f&observed_at=gte."+encodeURIComponent(since)+"&order=observed_at.asc"),
        get("weather_forecast?select=hour,temp_f,wind_mph,gust_mph,rain,lightning,cloud,pop,phrase,humidity,feels_f&order=hour.asc")
      ]);
      if(Core.feedRows(cfg.weatherSource,obs,fc)&&window.EA_APP)window.EA_APP.refresh();
    }catch(e){Core.feedError("offline")}
  }
  pull();setInterval(pull,(cfg.pollMinutes||5)*60e3);
  document.addEventListener("visibilitychange",()=>{if(!document.hidden)pull()});
})();
