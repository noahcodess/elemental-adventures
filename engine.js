/* ════════════════════════════════════════════════════════════════════
   ELEMENTAL CORE
   The simulation that runs the Elemental Adventures app. Every number a
   guest sees (waits, delays, closures, showtimes, weather, crowds) comes
   from here. It is seeded, so every viewer sees the same thing at the
   same moment, and it needs no server.

    1  Tuning         every knob in one place
    2  Utilities      seeded randomness, resort clock, formatting
    3  Calendar       the crowd forecast: season, trips and real travel and park numbers (1–10)
    4  Park hours     opening times, early entry, Horror Nights
    5  Weather        live AccuWeather feed, with a DeLand weather model behind it
    6  Guests         how many people come, leave and come back
    7  Operations     weather limits, delays, all-day breakdowns, maintenance
    8  Shows          daily showtimes, short show delays, dark days
    9  Waits          posted wait for any ride at any 15-minute window
   10  Ride status    the single answer the app asks for
   11  Public API     window.EA_CORE
   ════════════════════════════════════════════════════════════════════ */
(function(){
"use strict";
const D0=window.EA_DATA||{rides:[],shows:[],hotels:[],resorts:{},comingSoon:[]};
/* Each resort runs its own copy of the core: its own clock and time zone, calendar, weather and
   caches. Jacksonville → window.EA_CORE, Elemental L.A. → window.EA_CORE_LA. */
function makeCore(KEY,D){
const RES=D.resorts[KEY];
const JAX=RES.id==="jacksonville",SOCAL=RES.weather==="socal";

/* ── 1 TUNING ─────────────────────────────────────────────────────── */
const TUNING={
  // Guests. Annual attendance is about avg × 365. For scale, in 2024 Magic Kingdom drew 17.8M
  // (~49k a day) and Universal Studios Florida 9.5M (~26k a day), per TEA/AECOM.
  // full = a full day the park is comfortable with. holiday = what it lets in on the busiest holiday weeks, a little more than it
  // probably should. After that entry is limited: day tickets stop, resort hotel guests still get in, and everyone else is sent to
  // the Harbor, Celestial Park or another day.
  parks:{ lands:{avg:44500,full:62000,holiday:70000}, beta:{avg:31000,full:40000,holiday:45000}, universe:{avg:24000,cap:44000} },
  attendanceByScore:[[1,.5],[3,.72],[5,.95],[7,1.25],[8,1.45],[9,1.7],[10,2.0]],
  // Jacksonville's population model: lines grow faster than linearly with people, so the top end is flatter
  attendancePop:[[1,.66],[2,.745],[3,.825],[4,.91],[5,.99],[6,1.065],[7,1.145],[8,1.25],[9,1.38],[10,1.52]],
  // Delays
  delaysPerDay:1.5, maxDelays:2, thirdDelayChance:.07, morningFaultShare:.3,
  // All-day breakdowns
  severeChance:.05, repeatNextDay:.12,
  // Weather rules
  lightningHoldSlots:2,      // outdoor rides stay closed 30 min after the last strike
  liveRefreshMin:15,         // AccuWeather current conditions
  liveHourlyRefreshMin:30,   // AccuWeather hourly forecast
  locationKey:RES.accuKey||"332322"   // AccuWeather key: DeLand, FL (Jacksonville) or Downtown L.A.
};

/* ── 2 UTILITIES ──────────────────────────────────────────────────── */
function hash(str){let h=1779033703^str.length;for(let i=0;i<str.length;i++){h=Math.imul(h^str.charCodeAt(i),3432918353);h=h<<13|h>>>19}return h>>>0}
function rng(seed){let a=hash(seed);return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const rnd=s=>rng(s)();
function dowOf(y,m,d){return new Date(Date.UTC(y,m-1,d)).getUTCDay()}
function shift(y,m,d,n){const t=new Date(Date.UTC(y,m-1,d+n));return {y:t.getUTCFullYear(),m:t.getUTCMonth()+1,d:t.getUTCDate()}}
const keyOf=o=>o.y*10000+o.m*100+o.d;
const dayIndex=o=>Math.floor(Date.UTC(o.y,o.m-1,o.d)/864e5);
function fromIndex(i){const t=new Date(i*864e5);return {y:t.getUTCFullYear(),m:t.getUTCMonth()+1,d:t.getUTCDate()}}
function clockIn(tz){
  const d=new Date();let p=null;
  try{p={};new Intl.DateTimeFormat("en-US",{timeZone:tz,year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric",second:"numeric",hourCycle:"h23"}).formatToParts(d).forEach(x=>p[x.type]=x.value)}catch(e){p=null}
  const y=p?+p.year:d.getFullYear(),m=p?+p.month:d.getMonth()+1,day=p?+p.day:d.getDate();
  const H=p?(+p.hour%24):d.getHours(),M=p?+p.minute:d.getMinutes(),S=p?+p.second:d.getSeconds();
  return {y,m,d:day,dow:dowOf(y,m,day),H,M,S,h:H+M/60+S/3600,key:y*10000+m*100+day,ms:d.getTime()};
}
const C=()=>clockIn(RES.tz);
const DOW=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],DOW1=["S","M","T","W","T","F","S"];
const MON=["January","February","March","April","May","June","July","August","September","October","November","December"];
function fmtTime(h){h=((h%24)+24)%24;let H=Math.floor(h),M=Math.round((h-H)*60);if(M===60){H=(H+1)%24;M=0}return ((H%12)||12)+":"+String(M).padStart(2,"0")+" "+(H>=12?"PM":"AM")}
function fmtShort(h){return fmtTime(h).replace(":00 "," ")}
function minsSince(start,c){c=c||C();const m=(c.h-start)*60;return Math.max(5,Math.round(m/5)*5)+" min"}
function dayName(i){const o=fromIndex(i);return DOW[dowOf(o.y,o.m,o.d)].slice(0,3)+", "+MON[o.m-1].slice(0,3)+" "+o.d}
const interp=(pts,x)=>{if(x<=pts[0][0])return pts[0][1];for(let i=1;i<pts.length;i++)if(x<=pts[i][0]){const a=pts[i-1],b=pts[i];return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])}return pts[pts.length-1][1]};
const slotOf=h=>Math.max(0,Math.min(95,Math.floor(h*4)));

/* ── 3 CALENDAR ───────────────────────────────────────────────────── */
function nthDow(y,m,wd,n){if(n>0){let d=1;while(dowOf(y,m,d)!==wd)d++;return d+7*(n-1)}let d=new Date(Date.UTC(y,m,0)).getUTCDate();while(dowOf(y,m,d)!==wd)d--;return d}
function easter(y){const a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,mm=Math.floor((a+11*h+22*l)/451);return {m:Math.floor((h+l-7*mm+114)/31),d:((h+l-7*mm+114)%31)+1}}
/* ── The crowd forecast (Jacksonville) ───────────────────────────────
   Every day has a demand number, x: how many people want to be here, where 1 is an average day.
     x = the season (a smooth curve through the year)
       + trips people take because of a holiday or a school break
       + the day of the week
       × real life: how many people are actually flying (TSA) and how busy Orlando's big parks actually are.
   The season and the holidays were fitted to real years (2025 and 2026 Orlando wait times by month and by day, Orlando hotel
   occupancy, TSA counts). The real-life part comes from the crowd-sync feed. A day's number is locked once the day starts, because
   it only uses data from the days before it; days ahead keep moving, and the nearest ones move the most.
   The 1 to 10 score is just x on a scale people can read. x keeps going past 10 when more people want in than the parks can hold. */
const X_SCORE=[[.56,1],[.66,2],[.77,3],[.885,4],[1,5],[1.115,6],[1.24,7],[1.37,8],[1.51,9],[1.66,10]];
const SCORE_X=X_SCORE.map(p=>[p[1],p[0]]);
// Season, by month (1st of the month to the 1st of the next, blended), before any holiday or weekend
const SEASON=[0,.905,1.005,.985,.955,.880,.840,.865,.775,.655,.800,.855,.835];
const DOW_X=[.035,.015,-.035,-.05,-.03,.045,.085];   // Sunday to Saturday: Saturday leads, Friday is close behind
function seasonX(m,d,dim){const mid=(d-.5)/dim-.5,o=mid<0?(m===1?12:m-1):(m===12?1:m+1),t=Math.abs(mid);return SEASON[m]*(1-t)+SEASON[o]*t}
const tripCache={};
// Extra trips by date: {key: [[how much, name], ...]}
function tripsFor(y){if(tripCache[y])return tripCache[y];const T={};
  const put=(o,v,name)=>{const k=keyOf(o);(T[k]=T[k]||[]).push([v,name])};
  const around=(m,d,from,vals,name)=>vals.forEach((v,i)=>{if(v)put(shift(y,m,d,from+i),v,name)});
  const range=(a,b,f,name)=>{for(let i=dayIndex(a),n=dayIndex(b);i<=n;i++){const v=f(i);if(v)put(fromIndex(i),v,name)}};
  // Christmas and New Year's. Schools let out the weekend before, the real wave lands two or three days ahead of Christmas,
  // it dips on Christmas Eve, and the days between the 27th and New Year's Eve are the busiest of the year.
  const winter=(Y,part)=>{   // Y is the December's year
    if(part==="dec"){const xm=dayIndex({y:Y,m:12,d:25}),out=xm-(((dowOf(Y,12,22)+1)%7)+3);   // the Saturday on or before the 22nd
      for(let i=out;i<=xm+6;i++){const n=i-xm,k=i-out,v=n>=0?[.44,.60,.72,.86,.93,.93,.92][n]:n===-1?.44:n===-2?.56:n===-3?.60:n===-4?.56:k<2?.24:.34;put(fromIndex(i),v,n<-1?"Winter break begins":n===6?"New Year's Eve":n===0?"Christmas Day":"Christmas week")}}
    else{const mon=1+((8-dowOf(y,1,1))%7);   // back to school from the first Monday after New Year's Day
      put({y,m:1,d:1},.60,"New Year's Day");
      for(let d=2;d<=12;d++){const k=d-mon;const v=k<0?(d===2?.66:k===-1?.42:.56):[.26,.17,.11,.08,.06][k]||0;if(v)put({y,m:1,d},v,k<0?"Winter break":"Last days of winter break")}}};
  winter(y-1,"jan");winter(y,"dec");
  const mlk=nthDow(y,1,1,3),pres=nthDow(y,2,1,3),mem=nthDow(y,5,1,-1),lab=nthDow(y,9,1,1),col=nthDow(y,10,1,2),thx=nthDow(y,11,4,4),E=easter(y);
  around(1,mlk,-3,[.16,.34,.38,.30,.08],"MLK Day weekend");
  around(2,pres,-3,[.18,.34,.38,.38],"Presidents' Day weekend");around(2,pres,1,[.36,.28,.24,.22,.16],"Winter break week");
  {const mg=shift(y,E.m,E.d,-47);if(keyOf(mg)<y*10000+200+pres-3||keyOf(mg)>y*10000+200+pres+5)around(mg.m,mg.d,-1,[.05,.07,.06,.05,.05],"Winter break week")}
  // Spring break: a wave through March that peaks in the third week, and a second one around Easter (the week after is just as busy)
  const spring={};for(let d=5;d<=44;d++){const o=shift(y,3,d,0),v=.27*Math.exp(-Math.pow((d-17.5)/7,2));spring[keyOf(o)]=[v,"Spring break season"]}
  for(let n=-9;n<=13;n++){const o=shift(y,E.m,E.d,n),k=keyOf(o),v=n<-7?.1:n<0?.25:n===0?.08:n<=5?.29:n<=7?.18:.1-.015*(n-7),was=spring[k]?spring[k][0]:0;
    spring[k]=[n===0?Math.min(.16,.08+was*.5):1-(1-v)*(1-was*.6),n===0?"Easter Sunday":n<8?"Easter week":"Late spring break"]}
  for(const k in spring)if(spring[k][0]>.02)(T[k]=T[k]||[]).push(spring[k]);
  around(2,14,0,[.06],"Valentine's Day");around(5,5,0,[.06],"Cinco de Mayo in Fiesta Plaza");
  around(5,mem,-3,[.08,.17,.17,.11],"Memorial Day weekend");
  // Summer: long and spread out, so no single week is packed. It builds through June and drains as schools go back in August
  range({y,m:5,d:24},{y,m:8,d:31},i=>{const o=fromIndex(i),t=o.m===5?.03:o.m===6?.04+.14*Math.min(1,o.d/22):o.m===7?.20:Math.max(0,.17-.17*(o.d-1)/18);return t>.015?t:0},"Summer break");
  around(6,19,0,[.07],"Juneteenth");{const w=dowOf(y,6,19);if(w===5)around(6,20,0,[.07,.05],"Juneteenth weekend");if(w===1)around(6,17,0,[.07,.07],"Juneteenth weekend")}
  around(7,4,-3,[.08,.13,.18,.24,.14,.08],"Independence Day week");
  around(9,lab,-3,[.10,.22,.25,.16],"Labor Day weekend");
  around(10,col,-4,[.10,.18,.28,.29,.27,.22,.20,.17,.15,.12],"Fall break");
  around(10,31,0,[.09],"Halloween");
  // Veterans Day and the first full week of November, when New Jersey schools close
  {const f=nthDow(y,11,4,1);around(11,f,-1,[.08,.20,.23,.24,.18],"Fall travel");around(11,11,-1,[.10,0,.08],"Fall travel");around(11,11,0,[.25],"Veterans Day")}
  around(11,thx,-6,[.14,.24,.32,.44,.44],"Thanksgiving week");around(11,thx,-1,[.36,.30,.42,.36],"Thanksgiving");around(11,thx,3,[.10],"Thanksgiving weekend");
  range({y,m:12,d:4},{y,m:12,d:18},i=>{const w=dowOf(...Object.values(fromIndex(i)));return w===5||w===6||w===0?.07:.025},"Holiday decorations are up");
  // days people stay home or watch the game
  around(2,nthDow(y,2,0,2),0,[-.09],"Super Bowl Sunday");around(5,nthDow(y,5,0,2),0,[-.08],"Mother's Day");around(6,nthDow(y,6,0,3),0,[-.04],"Father's Day");
  return tripCache[y]=T}
// What we'd expect with no live data. Schedules made weeks ahead (park hours, show counts, staffing) use this one.
const planCache={},LONG_SEASON=/^(Summer break|Holiday decorations|Fall break|Fall travel)/;
function crowdPlan(y,m,d){const key=y*10000+m*100+d;if(planCache[key])return planCache[key];
  const dow=dowOf(y,m,d),dim=new Date(Date.UTC(y,m,0)).getUTCDate(),trips=tripsFor(y)[key]||[];
  let up=0,down=0,top=null,tw=0;for(const [v,name] of trips){if(v>=0)up=1-(1-Math.min(.98,up))*(1-Math.min(.98,v));else down+=v;const w=Math.abs(v)*(LONG_SEASON.test(name)?.25:1);if(!top||w>tw){tw=w;top=[Math.abs(v),name]}}   // a real holiday names the day, not the long season around it
  let x=seasonX(m,d,dim)+up+down+DOW_X[dow]*(up>.3?.35:1);   // on a big holiday week the day of the week hardly matters
  const horror=horrorNight(y,m,d)&&(dow===5||dow===6);if(horror)x+=.06;
  x+=(rnd("cw|"+key)-.5)*.05;                                 // no two Tuesdays are the same
  const hol=!!top&&top[0]>=.07&&!/summer break|decorations|super bowl|mother|father/i.test(top[1]);
  let reason=top&&top[0]>=.05?top[1]:null;
  if(!reason)reason=horror?"Horror Nights weekend":x<.80?"One of the quietest weeks of the year":MON[m-1]+" average";
  else if(horror)reason+=" · Horror Nights weekend";
  return planCache[key]={x,trip:up,hol,reason,score:interp(X_SCORE,x)}}

/* ── Real life ──
   SIG.rows: one row a day from crowd-sync. travel = the last week's airport counts against a year earlier;
   waits = the average posted wait across Orlando's big parks. SIG.outlook = published holiday travel forecasts. */
const SIG={rows:{},days:[],outlook:[],version:0,at:null,live:false};
// The average wait those parks post at each crowd score (2025 and 2026 crowd reports), before the feed's own scale
const REAL_WAIT=[[1,15],[2,19],[3,23],[4,26],[5,29],[6,34],[7,40],[8,46],[9,52],[10,60]];
const WAIT_SCALE=.76,TRAVEL_NORM=.985;   // the feed counts every open ride, little ones too, so it reads lower than those reports; flying ran about 1.5% under 2025 this year
const pulseCache={};
function feedSignals(d,live){if(!d||!Array.isArray(d.rows))return false;const rows=Object.assign({},SIG.rows);
  d.rows.forEach(r=>{const day=r.day||r[0],t=r.day?r.travel:r[1],w=r.day?r.waits:r[2],n=r.day?r.wait_samples:r[3];const [y,m,dd]=String(day).split("-").map(Number);
    rows[dayIndex({y,m,d:dd})]={t:t==null?null:+t,w:w==null?null:+w,n:n==null?20:+n}});
  if(d.outlook)SIG.outlook=d.outlook;{const t=d.at?Date.parse(d.at):0;if(t&&t>=(SIG.at||0))SIG.at=t}SIG.live=!!live||SIG.live;
  if(JSON.stringify(rows)===JSON.stringify(SIG.rows))return false;
  SIG.rows=rows;SIG.days=Object.keys(rows).map(Number).sort((a,b)=>a-b);SIG.version++;
  [pulseCache,crowdCache,dineCache,lwCache,hwCache,seatCache].forEach(c=>{for(const k in c)delete c[k]});   // days ahead may have moved
  return true}
// What the app says about it: how flying and Orlando's parks look right now, and what that does to the next week
function signalInfo(c){const di=dayIndex(c),T=SIG.days.filter(k=>SIG.rows[k].t!=null&&k<=di),Wd=SIG.days.filter(k=>SIG.rows[k].w!=null&&k<=di),o={at:SIG.at,live:SIG.live};
  if(T.length){const k=T[T.length-1],p=T.find(x=>x>=k-7);o.travel=SIG.rows[k].t-1;o.travelDay=k;o.travelTrend=p!=null&&p<k?SIG.rows[k].t-SIG.rows[p].t:0}
  if(Wd.length){const k=Wd[Wd.length-1];o.wait=SIG.rows[k].w;o.waitDay=k;o.waitVs=SIG.rows[k].w/expectedWait(k)-1}
  SIG.outlook.forEach(x=>{if(c.key<=x.b)o.outlook=x});
  let m=0,n=0;for(let i=di+1;i<=di+7;i++){const q=fromIndex(i),z=crowdFor(q.y,q.m,q.d);m+=z.x-crowdPlan(q.y,q.m,q.d).x;n++}o.nudge=m/n/.13;return o}   // about .13 of demand is one point on the scale
function expectedWait(di){const o=fromIndex(di);return interp(REAL_WAIT,crowdPlan(o.y,o.m,o.d).score)*WAIT_SCALE}
// How much real life moves a day: only looks at days before it, so a day never changes once it starts
function pulseFor(di){if(di in pulseCache)return pulseCache[di];
  const o=fromIndex(di),key=keyOf(o);let travel=0,parks=0,out=0,days=0;
  const back=(from,ok)=>{const a=[];for(let i=SIG.days.length-1;i>=0;i--){const k=SIG.days[i];if(k<=from&&ok(SIG.rows[k]))a.push(k);if(a.length>=28)break}return a};
  const T=back(di-5,r=>r.t!=null);if(T.length){const lead=di-T[0];travel=(SIG.rows[T[0]].t-TRAVEL_NORM)*.8*Math.exp(-Math.max(0,lead-5)/45)}   // TSA can post holiday weekends days late, so wait five days to be sure
  const Wd=back(di-1,r=>r.w!=null&&r.n>=8);   // a full enough day of readings
  if(Wd.length){const ratio=Wd.map(k=>SIG.rows[k].w/expectedWait(k)),med=ratio.slice().sort((a,b)=>a-b)[Math.floor(ratio.length/2)];
    const norm=(10+med*ratio.length)/(10+ratio.length);          // the feed settles on its own normal as days come in
    let a=0,b=0;ratio.slice(0,6).forEach((q,i)=>{const w=Math.pow(.62,i);a+=(q/norm-1)*w;b+=w});
    days=ratio.length;parks=a/b*.38*Math.min(1,days/3)*Math.exp(-Math.max(0,di-Wd[0]-1)/9)}
  SIG.outlook.forEach(k=>{if(key>=k.a&&key<=k.b)out+=k.f-1});
  const lim=(v,m)=>Math.max(-m,Math.min(m,v)),f=1+lim(lim(travel,.06)+lim(parks,.10)+lim(out,.05),.13);
  return pulseCache[di]={f,travel:lim(travel,.06),parks:lim(parks,.10),outlook:out,days}}
/* Elemental L.A. calendar: Southern California patterns (summer and the holidays lead, California
   spring breaks run late March into April, September to mid-October and January are quiet) plus a
   first-years boost because Elemental Universe is brand new (opened early 2026). */
const BASE_LA=[0,4,4,5.5,6,4.5,6.5,7,6,4,4.5,5,6];
const yearCache={};
function eventsLA(y){if(yearCache[y])return yearCache[y];
  const ev=[],K=(m,d)=>y*10000+m*100+d,add=(a,b,s,name,kind)=>ev.push({a,b,s,name,kind:kind||"holiday"});
  const span=(m,d,from,to,s,name,kind)=>add(keyOf(shift(y,m,d,from)),keyOf(shift(y,m,d,to)),s,name,kind);
  add(K(6,12),K(8,16),7.5,"Summer break","season");add(K(10,1),K(10,31),6,"Halloween season","season");add(K(11,20),K(12,19),7,"Holiday season","season");
  [[1,7,2,12],[2,24,3,14],[4,26,5,20],[8,24,9,30],[12,1,12,6]].forEach(q=>add(K(q[0],q[1]),K(q[2],q[3]),0,"Quiet window","quiet"));
  add(K(1,1),K(1,1),9.5,"New Year's Day");add(K(1,2),K(1,4),8,"Winter break");add(K(7,1),K(7,6),9.5,"Independence Day week");
  add(K(12,20),K(12,23),8.5,"Winter break begins");add(K(12,24),K(12,30),10,"Christmas week");add(K(12,31),K(12,31),10,"New Year's Eve");
  const monday=(m,n,s,name)=>{const d=nthDow(y,m,1,n);span(m,d,-2,0,s,name+" weekend");span(m,d,-3,-3,Math.max(6.5,s-1.5),name+" weekend starts")};
  monday(1,3,8,"MLK Day");monday(2,3,8.5,"Presidents' Day");monday(5,-1,8.5,"Memorial Day");monday(9,1,7,"Labor Day");
  {const t=nthDow(y,11,4,4);span(11,t,-6,-2,7.5,"Thanksgiving week");span(11,t,-1,2,9,"Thanksgiving");span(11,t,3,3,7.5,"Thanksgiving weekend")}
  {const e=easter(y);add(K(3,21),K(4,19),8,"California spring breaks","season");span(e.m,e.d,-8,1,9,"Easter week")}
  span(2,nthDow(y,2,0,2),0,0,-1,"Super Bowl Sunday","adj");
  return yearCache[y]=ev;
}
const crowdCache={};
function crowdFor(y,m,d){
  const key=y*10000+m*100+d;if(crowdCache[key])return crowdCache[key];
  if(JAX){const p=crowdPlan(y,m,d),pu=pulseFor(dayIndex({y,m,d})),x=p.x*pu.f,s=interp(X_SCORE,x);
    return crowdCache[key]={score:s,x,plan:p.score,trip:p.trip,pulse:pu,reason:p.reason,hol:p.hol,label:crowdLabel(s),color:crowdColor(s)}}
  const dow=dowOf(y,m,d),ev=eventsLA(y);
  let hol=null,season=null,quiet=false,adj=0,adjName=null;
  for(const e of ev){if(key<e.a||key>e.b)continue;
    if(e.kind==="holiday"){if(!hol||e.s>hol.s)hol=e}
    else if(e.kind==="season"){if(!season||e.s>season.s)season=e}
    else if(e.kind==="quiet")quiet=true;
    else if(e.kind==="adj"){adj+=e.s;if(!adjName||Math.abs(e.s)>=.8)adjName=e.name}}
  let s,reason;
  if(hol){s=hol.s;reason=hol.name}
  else if(quiet){s=dow===5||dow===6||dow===0?4:3;reason="One of the quietest weeks of the year"}
  else if(season){s=season.s;reason=season.name}
  else{s=BASE_LA[m];reason=MON[m-1]+" average"}
  if(!quiet){const mod=[.7,.5,-.5,-.5,-.3,1,.4][dow];s+=s>=9.5?mod*.3:mod}
  s+=y<=2026?.6:y===2027?.25:0;   // Elemental Universe is new: a first-years boost
  s+=adj;if(adjName&&(!hol||Math.abs(adj)>=.8))reason=hol&&adjName!==hol.name?hol.name+" · "+adjName:adjName;
  s=Math.max(1,Math.min(10,s));
  if(!hol&&!quiet&&dow===5&&!adjName)reason+=" · Fridays are the busiest day";
  return crowdCache[key]={score:s,reason,hol:!!hol,label:crowdLabel(s),color:crowdColor(s)};
}
// Park hours, show times and staffing are set weeks ahead, so they follow the plan and don't move with the live numbers
function planOf(y,m,d){return JAX?crowdPlan(y,m,d):crowdFor(y,m,d)}
function crowdLabel(s){return s<2.5?"Very quiet":s<3.8?"Quiet":s<5.2?"Moderate":s<6.6?"Busy":s<8.1?"Very busy":s<9.3?"Packed":"Peak crowds"}
function crowdColor(s){return s<3.8?"var(--w1)":s<5.2?"var(--w2)":s<6.6?"var(--w3)":s<8.1?"var(--w4)":"var(--w5)"}


/* ── 4 PARK HOURS ─────────────────────────────────────────────────── */
function horrorNight(y,m,d){const dow=dowOf(y,m,d),key=y*10000+m*100+d,start=y*10000+900+nthDow(y,9,5,1),end=y*10000+1101;
  if(key<start||key>end)return false;if(key>=y*10000+1023)return true;if(m===10)return dow>=3||dow===0;return dow>=4||dow===0}
/* Jacksonville hours. Most days don't change: Elemental Lands has 8 AM early entry, opens at 9 and closes at 10 PM Friday to
   Sunday and 9 PM the rest of the week. Elemental BETA opens at 9 with no early entry and closes at 9 PM, or 8 PM in winter
   (a late-November day to a mid-March day, different each year).
   Busy days stretch it, the way Orlando's parks do, using the crowd plan made weeks ahead (never the live numbers, so posted
   hours don't move): Lands stays open to 10 PM on busy weekdays, and opens an hour earlier and closes at 11 PM on the few
   biggest days of the year. BETA gets an extra hour on busy winter days and 10 PM on the busiest days. New Year's Eve is the
   one midnight close, for both parks. Elements Unite never starts later than 10 PM, however late the park is open. */
const SHOW_LATEST=22;
function jaxHours(id,y,m,d){const p=crowdPlan(y,m,d).score,dow=dowOf(y,m,d),nye=m===12&&d===31,lands=id==="lands";
  const usual=lands?(dow===5||dow===6||dow===0?22:21):betaWinter(y,m,d)?20:21;
  let close=usual,open=9;
  if(nye)close=24;
  else if(lands){if(p>=9.3)close=23;else if(p>=6.7)close=22}
  else if(p>=8.1)close=22;else if(p>=6.4)close=21;
  if(lands&&p>=9.3&&!nye)open=8;
  close=Math.max(usual,close);
  return {open,close,usual,note:nye?"nye":close>usual&&close>=22?"late":!lands&&close===20?"winter":null,early:open<9}}
function betaWinter(y,m,d){const k=keyOf({y,m,d});
  if(m>=11){const R=rng("betawinter|"+y),st=y*10000+1100+18+Math.floor(R()*10);return k>=st}
  if(m<=3){const R=rng("betaspring|"+y),en=y*10000+300+10+Math.floor(R()*10);return k<en}
  return false}
/* Weather closures, from real data only (no invented storms):
   • Announced closures in data.js (closures: [{date, closed | closeAt | openAt, why}]) for anything Elemental has
     announced, like a hurricane schedule posted a day or two ahead.
   • Today, from the live feed: a National Weather Service hurricane warning plus the live wind forecast. Like
     Orlando's parks, the resort closes about 3 hours before tropical-storm-force gusts (45+ mph) arrive (never
     before noon), stays closed if they arrive before noon, and opens late (about 3 hours after the worst passes)
     if the storm went through overnight. Resort hotels stay open and guests shelter in place.
   • Today, from the live feed: a flash flood warning with 2.5+ hours of downpour floods the walkways about an hour
     in; Elemental's newer drainage clears them about 2 hours after the heavy rain stops. */
const clCache={};
function closureFor(y,m,d){if(!JAX)return null;const key=y*10000+m*100+d,di=dayIndex({y,m,d}),live=liveActive(di),ck=key+"|"+(live?LIVE.version:"s");if(ck in clCache)return clCache[ck];let out=null;
  const ann=(D.closures||[]).find(x=>Number(String(x.date).replace(/-/g,""))===key);
  if(ann)out=Object.assign({all:ann.parksOnly?false:true,kind:ann.kind||"announced",why:ann.why||"Closed"},ann);
  else if(live&&LIVE_ALERTS.list){const al=alertsFor(di),W=wxDay(di);
    if(al.some(x=>/hurricane warning/i.test(x.event))){let first=-1,last=-1;for(let s=0;s<96;s++)if(W[s]&&W[s].gust>=45){if(first<0)first=s;last=s}
      if(first>=0){const a=first/4,b=(last+1)/4;
        if(b<=10)out={openAt:Math.max(9,Math.ceil(b+3)),all:true,kind:"hurricane",why:"Opening late after the hurricane"};
        else if(a<12)out={closed:true,all:true,kind:"hurricane",why:"Closed for the hurricane"};
        else out={closeAt:Math.max(12,Math.floor(a-3)),all:true,kind:"hurricane",why:"Closing early for the hurricane"}}}
    if(!out&&al.some(x=>/flash flood warning/i.test(x.event))){let run=0,st=0,best=null;for(let s=0;s<96;s++){if(W[s]&&W[s].rain>=3){if(!run)st=s;run++;if(run>=10&&(!best||run>best.n))best={s0:st,s1:s+1,n:run}}else run=0}
      if(best)out={flood:true,floodAt:Math.ceil((best.s0/4+1)*4)/4,drained:Math.ceil((best.s1/4+2)*4)/4,kind:"flood",why:"Flooding"}}}
  return clCache[ck]=out}
// Everything at the resort outside the parks (Harbor, Celestial Park, Vallée Reserve, the Launch Zone) shut at hour h?
function resortShutAt(c,h){const cl=closureFor(c.y,c.m,c.d);if(!cl||!cl.all)return false;if(cl.closed)return !(cl.harborFrom&&h>=cl.harborFrom);if(cl.closeAt!=null)return h>=cl.closeAt;if(cl.openAt!=null)return h<cl.openAt;return false}
function hoursFor(park,y,m,d){
  const dow=dowOf(y,m,d),c=crowdFor(y,m,d).score;
  let close=(dow===5||dow===6||dow===0)?22:21,note=null;
  const J=JAX?jaxHours(park.id,y,m,d):null;
  if(J){close=J.close;note=J.note}
  else{if(c>=9.5)close+=1;if(m===12&&d===31)close=24}
  const doy=Math.round((Date.UTC(y,m-1,d)-Date.UTC(y,0,0))/864e5),dst=keyOf({y,m,d})>=y*10000+300+nthDow(y,3,0,2)&&keyOf({y,m,d})<y*10000+1100+nthDow(y,11,0,1);
  const H={ee:park.earlyEntry?(J?J.open-1:8):null,open:J?J.open:9,close,usual:J?J.usual:close,note,horror:JAX&&park.id==="lands"&&horrorNight(y,m,d),doy,dst},cl=JAX?closureFor(y,m,d):null;
  if(cl){H.why=cl.why;H.closure=cl.kind;
    if(cl.closed){H.closed=true;H.ee=null;H.open=9;H.close=9}
    else if(cl.closeAt!=null){if(cl.closeAt<H.close){H.close=Math.max(H.open,cl.closeAt);H.early=true}}
    else if(cl.openAt!=null){H.open=Math.max(H.open,cl.openAt);H.ee=null;H.late=true}
    else if(cl.flood&&cl.floodAt<H.close&&cl.drained>(H.ee||H.open)){
      if(cl.floodAt<=(H.ee||H.open)){H.open=Math.max(H.open,cl.drained);H.ee=null;H.late=true;H.why="Opening late after flooding"}       // flooded overnight or in the morning
      else if(cl.drained>=H.close-1.25){H.close=cl.floodAt;H.early=true;H.why="Closed early for flooding"}                             // too late in the day to reopen
      else{H.gap=[cl.floodAt,cl.drained];H.why="Closed for flooding until about "+fmtShort(cl.drained)}}                               // closed until it drains, then reopens
    if(!H.closed&&!H.early&&!H.late&&!H.gap){delete H.why;delete H.closure}}
  return H;
}

/* ── Time of day: families leave at dinner, thrill lines hold later on weekends ── */
/* Sunset at DeLand by date (local clock, daylight saving from mid March to early November).
   Kids and family rides empty out after dark as families head to dinner, shows and hotels. */
function sunsetOf(hours){const doy=hours.doy||172,dst=hours.dst;return (SOCAL?17.96+1.18*Math.sin(2*Math.PI*(doy-80)/365):18.49+.93*Math.sin(2*Math.PI*(doy-80)/365))+(dst?1:0)}
function todMult(r,h,hours,dow){
  const wk=dow===5||dow===6||dow===0,c=hours.close;let k;
  if(r.kind==="family"){const ss=sunsetOf(hours);k=[[8,.5],[9,.6],[10,.73],[11,.85],[12,.96],[12.5,1],[Math.min(16.5,ss-1),1],[ss-.5,.92],[ss+.5,.68],[ss+1.5,.5],[ss+2.5,.42],[Math.max(c,ss+2.6),.38]]}
  else if(wk)k=[[8,.5],[9,.6],[10,.73],[11,.85],[12,.96],[12.5,1],[17.5,1],[19,.86],[20,.68],[c-1,.52],[c,.44]];
  else k=[[8,.5],[9,.6],[10,.73],[11,.85],[12,.96],[12.5,1],[16.5,1],[18.5,.78],[19.5,.63],[c-1,.52],[c,.44]];
  k=k.filter((p,i)=>i===0||p[0]>k[i-1][0]);
  if(h<=k[0][0])return k[0][1];
  for(let i=1;i<k.length;i++){if(h<=k[i][0]){const a=k[i-1],b=k[i],t=(h-a[0])/(b[0]-a[0]),e=t*t*(3-2*t);return a[1]+(b[1]-a[1])*e}}
  return k[k.length-1][1];
}


/* ── 5 WEATHER ────────────────────────────────────────────────────────
   Weather lives in 96 fifteen-minute slots per day: temp (°F), rain (0 none, 1 light,
   2 moderate, 3 heavy), lt (lightning), gust and wind (mph), cloud (0–1), fog.
   Today comes from the live AccuWeather feed when the viewer has it connected;
   otherwise, and for every other day, from the DeLand weather model below. */
function stormFor(res,y,m,d){if(res.weather!=="florida")return null;const R=rng("storm|"+res.id+"|"+(y*10000+m*100+d));
  if(R()>[0,.03,.03,.06,.08,.18,.42,.45,.42,.32,.08,.03,.03][m])return null;const start=13.25+R()*3.25;return {start,end:start+(45+R()*50)/60}}
const NORM={hi:[0,70,73,78,83,88,91,92,92,89,84,77,72],lo:[0,47,49,53,58,65,71,73,73,71,64,55,49]};
function dayNoise(tag,di){const f=di/4,i=Math.floor(f),t=f-i,e=t*t*(3-2*t),a=rnd(tag+i)*2-1,b=rnd(tag+(i+1))*2-1;return a+(b-a)*e}
function coldSnap(di,m){ // a few real cold snaps each winter (highs in the 40s and 50s)
  if(![12,1,2].includes(m))return 0;const lead=[0,1,2].map(k=>rnd("snap|"+(di-k))<.04?1:0);return lead[0]?16:lead[1]?12:lead[2]?6:0}
/* Some fronts bring a hard freeze: clear, calm nights after the front pass drop well below 32°F. DeLand averages a
   few freezing nights a year (some winters none, a cold one a dozen or more). Extra cooling on the lows only. */
function hardFreeze(di,m){if(![12,1,2].includes(m))return 0;
  const hard=k=>rnd("snap|"+(di-k))<.04&&rnd("hard|"+(di-k))<.5;return hard(1)?11:hard(2)?6:0}
const simCache={};
/* Downtown Los Angeles: mild all year, almost no summer rain, a handful of winter storms,
   "June gloom" mornings of low cloud and mist, and Santa Ana wind days in fall and winter that
   blow hot, dry and gusty. Thunder is rare. */
const NORM_LA={hi:[0,68,69,70,73,75,79,84,85,83,79,73,68],lo:[0,48,50,52,55,59,62,65,66,65,60,52,47]};
function simDayLA(di){
  const o=fromIndex(di),m=o.m,R=rng("wxla|"+di),anom=dayNoise("wxla|",di)*4;
  const gloom=R()<[0,.05,.05,.1,.25,.5,.7,.4,.2,.1,.05,.05,.05][m],ana=!gloom&&R()<[0,.07,.06,.03,.01,0,0,0,0,.02,.08,.09,.08][m];
  const wet=!ana&&R()<[0,.2,.2,.16,.07,.02,0,.005,.005,.01,.05,.1,.17][m];
  const hi=NORM_LA.hi[m]+anom+(ana?9:0)-(gloom?3:0)-(wet?6:0),lo=NORM_LA.lo[m]+anom*.7+(ana?4:0);
  let rs=0,re=0,rint=1,lt=false;if(wet){rs=R()*16+3;re=rs+2+R()*7;rint=R()<.18?3:R()<.55?2:1;lt=R()<.08}
  const burnOff=gloom?10+R()*2.5:0,slots=[];
  for(let s=0;s<96;s++){const h=s/4+.125;
    const f=h>=6.5&&h<=15?.5-.5*Math.cos(Math.PI*(h-6.5)/8.5):.5+.5*Math.cos(Math.PI*((h<6.5?h+24:h)-15)/15.5);
    const breeze=h>=12&&h<=18?10+R()*8:4+R()*6;let gust=ana&&h>=6&&h<=20?32+R()*16:breeze,rain=0,cloud=R()*.25,fog=false;
    if(gloom&&h<burnOff){cloud=1;fog=h>4&&h<burnOff-1.2}
    if(wet&&h>=rs-1&&h<re+1){cloud=1}if(wet&&h>=rs&&h<re){rain=rint;gust=Math.max(gust,18+R()*10)}
    slots.push({temp:Math.round(lo+(hi-lo)*f),rain,lt:wet&&lt&&h>=rs&&h<rs+.75,gust:Math.round(gust),wind:Math.round(gust*.6),cloud:Math.min(1,cloud),fog})}
  return slots;
}
function simDay(di){
  if(simCache[di])return simCache[di];
  if(SOCAL)return simCache[di]=simDayLA(di);
  const o=fromIndex(di),m=o.m,R=rng("wx|"+di),anom=dayNoise("wxa|",di)*5,snap=coldSnap(di,m),hi=NORM.hi[m]+anom-snap,lo=NORM.lo[m]+anom*.8-snap-hardFreeze(di,m),ev=[];
  const storm=stormFor(RES,o.y,o.m,o.d);
  if(storm){ev.push({a:storm.start-.33,b:storm.start,rain:1});ev.push({a:storm.start,b:storm.end,rain:3,lt:true,gust:28+R()*18,cool:9});ev.push({a:storm.end,b:storm.end+.5,rain:1,cool:9})}
  if(!storm&&R()<[0,.12,.12,.1,.06,0,0,0,0,0,.05,.1,.12][m]){const t=7+R()*11,d=1+R()*1.5,lt=R()<.25?t+.2:null;
    ev.push({a:t-.3,b:t,rain:1,gust:18});ev.push({a:t,b:t+d,rain:2,gust:24+R()*12,ltA:lt,ltB:lt?lt+.25+R()*.3:null,cool:6});ev.push({a:t+d,b:t+d+4,gust:22+R()*10,cool:9,breeze:1})}
  if(!storm&&R()<[0,.06,.05,.06,.07,.15,.12,.1,.1,.12,.12,.08,.06][m]){const t=10.5+R()*8;ev.push({a:t,b:t+(20+R()*30)/60,rain:R()<.6?1:2})}
  const fogEnd=R()<[0,.2,.15,.1,.04,0,0,0,0,.02,.08,.15,.2][m]?8.75+R()*1.75:0;
  if(m>=8&&m<=10&&R()<.015){for(let t=9;t<21;t+=2+R()*1.5)ev.push({a:t,b:t+.4+R()*.5,rain:2,gust:38+R()*10});ev.push({a:0,b:24,gust:36+R()*8,breeze:1})}
  const cloudBase=R()*.5+(m>=6&&m<=9?.1:0),slots=[];
  for(let s=0;s<96;s++){const h=s/4+.125;
    const f=h>=6.5&&h<=15?.5-.5*Math.cos(Math.PI*(h-6.5)/8.5):.5+.5*Math.cos(Math.PI*((h<6.5?h+24:h)-15)/15.5);
    let rain=0,lt=false,gust=8+R()*9,cloud=cloudBase+(storm&&h>11?Math.min(.6,(h-11)*.2):0),cool=0;
    ev.forEach(e=>{if(h>=e.a&&h<e.b){rain=Math.max(rain,e.rain||0);if(e.lt||(e.ltA&&h>=e.ltA&&h<e.ltB))lt=true;if(e.gust)gust=Math.max(gust,e.gust*(.85+R()*.3));if(!e.breeze)cloud=1}
      if(e.cool&&h>=e.a)cool=Math.max(cool,e.cool*Math.min(1,(h-e.a)*1.5))});
    slots.push({temp:Math.round(lo+(hi-lo)*f-cool),rain,lt,gust:Math.round(gust),wind:Math.round(gust*.6),cloud:Math.min(1,cloud),fog:!!(fogEnd&&h<fogEnd&&h>4)});
  }
  return simCache[di]=slots;
}

const LIVE={current:null,currentAt:null,hourly:null,error:null,version:0,source:null,obsLog:null};
function logKey(di){return "ea_wxlog_"+(JAX?"":KEY+"_")+di}
function readLog(di){let log={};try{log=JSON.parse(localStorage.getItem(logKey(di))||"{}")}catch(e){}
  if(LIVE.obsLog&&LIVE.obsLog.di===di)Object.assign(log,LIVE.obsLog.slots);return log}
function writeLog(di,log){try{localStorage.setItem(logKey(di),JSON.stringify(log))}catch(e){}}
const THUNDER=[15,16,17,41,42],SHOWERS=[12,13,14,39,40],WINTRY=[19,20,21,22,23,24,25,26,29,43,44];
const CLOUDY=[6,7,8,38],PARTLY=[3,4,35,36],FOGGY=[11];
function fromAccu(icon,temp,gust,rainIn,tProb,cloudPct,precip,feels,hum){ // one AccuWeather reading → one weather slot
  let rain=0;if(rainIn>=.3)rain=3;else if(rainIn>=.1)rain=2;else if(rainIn>0||SHOWERS.includes(icon)||WINTRY.includes(icon)||icon===18)rain=Math.max(1,icon===18?2:1);
  if(precip===false&&rainIn===0&&!SHOWERS.includes(icon)&&icon!==18&&!THUNDER.includes(icon))rain=0;
  const lt=THUNDER.includes(icon)||(tProb!=null&&tProb>=60);
  const cloud=cloudPct!=null?cloudPct/100:CLOUDY.includes(icon)?.9:PARTLY.includes(icon)?.5:.1;
  return {temp:Math.round(temp),rain:lt?Math.max(rain,2):rain,lt,gust:Math.round(gust||0),wind:Math.round((gust||0)*.6),cloud,fog:FOGGY.includes(icon),live:1,feels:feels==null?null:Math.round(feels),hum:hum==null?null:Math.round(hum)};
}
function num(v){const n=parseFloat(String(v==null?"":v));return isNaN(n)?0:n}
function feedLive(kind,payload){
  if(typeof payload==="string"){try{payload=JSON.parse(payload)}catch(e){return false}}
  if(!payload)return false;
  const c=C(),di=dayIndex(c);
  if(kind==="current"&&payload.currentConditions){
    const x=payload.currentConditions,e=x.extended||{},ps=e.precipSummary||{};
    const w=fromAccu(x.iconCode,x.temperatureValue,num(e.gusts),num(ps.pastHour),null,num(e.cloudCover),null,x.realFeelValue,e.humidityValue);
    w.phrase=x.phrase;LIVE.current=w;LIVE.currentAt=c.ms;LIVE.source="AccuWeather";
    const log=readLog(di),k=slotOf(c.h),was=log[k];log[k]=was?Object.assign({},w,{lt:w.lt||was.lt,rain:Math.max(w.rain||0,was.rain||0)}):w;writeLog(di,log);
    if(w.lt)noteStrike(Date.now());
  }else if(kind==="hourly"&&Array.isArray(payload.hourlyForecast)){
    const fmt=new Intl.DateTimeFormat("en-US",{timeZone:RES.tz,year:"numeric",month:"numeric",day:"numeric",hour:"numeric",hourCycle:"h23"});
    LIVE.hourly=payload.hourlyForecast.map(h=>{const e=h.extended||{},q={};fmt.formatToParts(new Date(h.epoch*1000)).forEach(x=>q[x.type]=x.value);
      const w=fromAccu(h.icon,h.temperatureValue,e.gustsValue,e.rainValue,num(e.thunderstormProbability),e.cloudCoverValue,h.hasPrecip,h.realFeelValue,num(e.humidity));
      w.phrase=h.phrase;w.hour=(+q.hour)%24;w.di=dayIndex({y:+q.year,m:+q.month,d:+q.day});return w});
  }else return false;
  LIVE.error=null;LIVE.version++;delete wxCache[di];return true;
}
function feedError(code){LIVE.error=code||"unavailable"}
/* Website feed: rows from Supabase (weather_obs / weather_forecast), filled every 15 minutes
   from the National Weather Service by the weather-sync function. */
const tzParts=(ms)=>{const q={};new Intl.DateTimeFormat("en-US",{timeZone:RES.tz,year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric",hourCycle:"h23"}).formatToParts(new Date(ms)).forEach(x=>q[x.type]=x.value);
  return {di:dayIndex({y:+q.year,m:+q.month,d:+q.day}),h:(+q.hour%24)+(+q.minute)/60}};
function rowToSlot(r){const n=v=>v==null?null:+v;return {temp:Math.round(n(r.temp_f)??70),rain:+r.rain||0,lt:!!r.lightning,gust:Math.round(n(r.gust_mph)??n(r.wind_mph)??0),wind:Math.round(n(r.wind_mph)??0),cloud:r.cloud==null?.3:+r.cloud,fog:!!r.fog,live:1,phrase:r.phrase||"",feels:n(r.feels_f)==null?null:Math.round(n(r.feels_f)),hum:n(r.humidity)==null?null:Math.round(n(r.humidity))}}
function feedRows(source,obs,forecast){
  const di=dayIndex(C());obs=(obs||[]).slice().sort((a,b)=>Date.parse(a.observed_at)-Date.parse(b.observed_at));
  if(!obs.length)return false;
  const slots={};
  obs.forEach((r,i)=>{const t=tzParts(Date.parse(r.observed_at));if(t.di!==di)return;const s0=slotOf(t.h),next=obs[i+1]?tzParts(Date.parse(obs[i+1].observed_at)):null;
    const s1=Math.max(s0+1,next&&next.di===di?Math.min(slotOf(next.h),s0+5):s0+4),w=rowToSlot(r);if(w.lt)noteStrike(Date.parse(r.observed_at));
    for(let s=s0;s<s1&&s<96;s++){const was=slots[s];slots[s]=was&&s===s0?Object.assign({},w,{lt:w.lt||was.lt,rain:Math.max(w.rain,was.rain)}):w}});
  const last=obs[obs.length-1];
  LIVE.current=rowToSlot(last);LIVE.currentAt=Date.parse(last.observed_at);LIVE.obsLog={di,slots};LIVE.source=source;
  // A forecast hour is a chance, not a certainty: "60% showers and thunderstorms" mostly means a dry hour with
  // storms around. Only likely hours count as rain, and only very likely thunder hours count as lightning.
  LIVE.hourly=(forecast||[]).map(r=>{const t=tzParts(Date.parse(r.hour)),w=rowToSlot(r),pop=+r.pop||0,ph=String(r.phrase||"").toLowerCase(),wet=/rain|shower|drizzle|thunder|storm/.test(ph);
    w.pop=pop;w.rain=!wet?0:pop>=80?(ph.includes("heavy")?3:2):pop>=60?1:0;w.lt=ph.includes("thunder")&&pop>=85;if(w.rain&&w.cloud<.75)w.cloud=.8;
    return Object.assign(w,{di:t.di,hour:Math.floor(t.h)})});
  LIVE.error=null;LIVE.version++;return true;
}
function liveActive(di){return !!LIVE.current&&di===dayIndex(C())&&(Date.now()-LIVE.currentAt)<150*60e3}
const wxCache={};
function wxDay(di){ // the weather for any day: live today when available, the model otherwise
  if(!liveActive(di))return simDay(di);
  const hit=wxCache[di];if(hit&&hit.v===LIVE.version)return hit.slots;
  const c=C(),now=slotOf(c.h),log=readLog(di),base=simDay(di),slots=[];
  const firstLogged=Object.keys(log).map(Number).sort((a,b)=>a-b)[0];
  for(let s=0;s<96;s++){
    let w=null;
    if(s===now)w=LIVE.current;
    else if(log[s])w=log[s];
    else if(s>now&&LIVE.hourly){w=LIVE.hourly.find(x=>x.di===di&&x.hour===Math.floor(s/4))||null}
    if(!w&&s<now){const ref=log[firstLogged]||LIVE.current;w=Object.assign({},ref,{rain:0,lt:false})} // before the app was opened: assume calm
    if(!w)w=Object.assign({},base[s],{live:0});
    slots.push(w);
  }
  wxCache[di]={v:LIVE.version,slots};return slots;
}
function condOf(w,h){if(w.lt)return "Thunderstorms";if(w.rain>=2)return "Rain";if(w.rain===1)return "Light rain";if(w.fog)return "Fog";if(w.gust>=30)return "Windy";
  if(w.cloud>.75)return "Cloudy";const night=h<7||h>=18;if(w.cloud>.35)return night?"Partly cloudy night":"Partly cloudy";return night?"Clear":"Sunny"}
function wxNow(c,h){const di=dayIndex(c),s=slotOf(h==null?c.h:h),w=wxDay(di)[s];return Object.assign({cond:condOf(w,s/4),s,di},w)}
function daySummary(di){ // park-hours weather for any day (live forecast when it covers it)
  let slots=null;
  if(LIVE.hourly){const hrs=LIVE.hourly.filter(x=>x.di===di&&x.hour>=9&&x.hour<=21);if(hrs.length>=6)slots=hrs}
  if(!slots)slots=(liveActive(di)?wxDay(di):simDay(di)).slice(36,84);
  const temps=slots.map(w=>w.temp),lt=slots.some(w=>w.lt),rainy=slots.filter(w=>w.rain>=1).length/slots.length,cloud=slots.reduce((a,w)=>a+w.cloud,0)/slots.length;
  const cond=lt?"Thunderstorms":rainy>.25?"Rain":rainy>0?"Light rain":cloud>.75?"Cloudy":cloud>.35?"Partly cloudy":"Sunny";
  return {hi:Math.max(...temps),lo:Math.min(...temps),cond}}
function seasonOf(c){ // decorations: Horror Nights season and the holidays
  const key=c.y*10000+c.m*100+c.d,hhnStart=c.y*10000+900+nthDow(c.y,9,5,1);
  if(JAX&&key>=hhnStart&&key<=c.y*10000+1031)return {id:"halloween",hhnTonight:horrorNight(c.y,c.m,c.d),msg:c.m===10?"Happy Halloween from Elemental":"Horror Nights season is here"};
  if((c.m===11&&c.d>=20)||c.m===12||(c.m===1&&c.d===1))return {id:"holiday",msg:c.m===12&&(c.d===24||c.d===25)?"Merry Christmas from Elemental":c.m===1||c.d===31?"Happy New Year from Elemental":"Happy Holidays from Elemental"};
  return null}
function wxSource(){const c=C();return liveActive(dayIndex(c))?{live:true,label:"Live from "+(LIVE.source||"AccuWeather"),at:LIVE.currentAt}:{live:false,label:"Elemental weather model",error:LIVE.error}}

/* ── 6 GUESTS ─────────────────────────────────────────────────────────
   Most guests are locked in (hotel stays, dated tickets), so weather mostly moves
   locals and day-trippers. Rain postpones visits more than it cancels them, cold
   days in Florida empty parks fast, and when a storm hits some guests leave and only
   part of them come back. These rates are Elemental's estimates, not published data. */
function weatherDay(di){
  const d=wxDay(di),park=d.slice(36,84); // 9 AM to 9 PM
  const rainy=park.filter(w=>w.rain>=1).length/park.length,lt=park.some(w=>w.lt),hi=Math.max(...park.map(w=>w.temp));
  const windy=park.filter(w=>w.gust>=35).length>=12;
  let f=1,why=null;
  f-=.10*Math.min(1,rainy*2.5);if(rainy>.25)why="Rain is keeping some guests away";
  if(lt)f-=.03;
  if(hi<40){f-=.25;why="Cold is keeping crowds light"}else if(hi<50){f-=.15;why="Cold is keeping crowds light"}else if(hi<60){f-=.07;why=why||"Cool weather is keeping crowds lighter"}
  if(hi>=97)f-=.03;
  if(windy){f-=.2;why="High winds are keeping guests away"}
  return {f:Math.max(.55,f),why,hi};
}
const retainCache={};
function retention(di,s){ // share of today's guests still here after weather (1 = nobody left)
  let arr=retainCache[di];
  if(!arr||arr.v!==LIVE.version){
    const d=wxDay(di);arr=[];arr.v=LIVE.version;let left=0,canReturn=0,missed=0;
    for(let k=0;k<96;k++){const w=d[k];
      const leave=w.lt?.025:w.rain>=3?.02:w.rain===2?.008:w.rain===1?.002:0,windLeave=w.gust>=35?.006:0;
      const out=(1-left-missed)*(leave+windLeave);left+=out;canReturn+=out*.4;
      if((w.lt||w.rain>=3)&&k<56)missed+=.01;                      // arrivals stall during storms before 2 PM
      if(!w.lt&&w.rain<=1&&canReturn>0){const back=canReturn*.25;canReturn-=back;left-=back}
      arr.push(Math.max(.5,1-left-missed));}
    retainCache[di]=arr;
  }
  return arr[Math.max(0,Math.min(95,s))];
}
const IN_PARK=[[8,.15],[9,.4],[10,.62],[11,.78],[12,.88],[13,.93],[14,.95],[15,.93],[16,.88],[17,.82],[18,.74],[19,.64],[20,.52],[21,.38],[22,.25],[24,.05]];
function guests(park,c,h){
  const di=dayIndex(c),wd=weatherDay(di);
  const day=guestsDay(park,c);
  const hours=hoursFor(park,c.y,c.m,c.d),hh=h==null?c.h:h;
  let now=hh<(hours.ee||hours.open)||hh>=hours.close?0:Math.round(day*interp(IN_PARK,hh)*retention(di,slotOf(hh))/500)*500;
  if(POP_ON&&!guests.busy){const Pd=popDay(di);if(Pd&&Pd.parkIn[park.id])now=Math.round(Pd.parkIn[park.id][Math.min(95,slotOf(Math.max(0,hh)))]/100)*100}
  return {day,now,why:wd.why,factor:wd.f};
}

/* ── 7 OPERATIONS ─────────────────────────────────────────────────────
   Weather limits per ride (from data.js): outdoor rides close for lightning;
   wind = gust limit in mph; rainMax = heaviest rain it runs in; minTemp = coldest °F it runs at
   (water rides 50°F, some coasters 40–45°F to avoid valleying on cold mornings). */
/* ── Weather alerts ──
   Live: the National Weather Service alerts for the resort's exact location (weather-sync stores them).
   Model days: the weather model raises the same kinds of alerts from its own storms, rain, wind and heat.
   Each alert has a window in local hours for that day, and some close rides:
   tornado or hurricane warning: every ride and show stops and guests shelter indoors;
   severe thunderstorm, high wind or tropical storm warning: every outdoor ride;
   flash flood or flood warning: the water rides; wind advisory: the most wind-sensitive outdoor rides. */
const LIVE_ALERTS={list:null};
function feedAlerts(rows){LIVE_ALERTS.list=(rows||[]).map(r=>({event:r.event,severity:r.severity,headline:r.headline,desc:r.description,instr:r.instruction,area:r.area,onset:r.onset?Date.parse(r.onset):null,ends:r.ends?Date.parse(r.ends):null,live:1}));LIVE.version++}
const ALERT_RULES=[
  [/tornado warning|extreme wind warning/i,"all","Everything is closed while guests shelter indoors"],
  [/hurricane warning/i,"hurricane","The resort closes early and the hotels shelter in place"],
  [/severe thunderstorm warning|high wind warning|tropical storm warning/i,"outdoor","Outdoor rides are closed until it expires"],
  [/flash flood warning|flood warning/i,"water","Water rides are closed until it expires"],
  [/wind advisory/i,"windy","The most wind-sensitive rides are closed"],
  [/watch|advisory|statement|warning/i,null,""]];
function alertRule(ev){return ALERT_RULES.find(x=>x[0].test(ev))||[null,null,""]}
const alertCache={};
function alertsFor(di){
  if(liveActive(di)&&LIVE_ALERTS.list){const ck="L"+LIVE.version;if(alertCache[di]&&alertCache[di].k===ck)return alertCache[di].a;
    const out=LIVE_ALERTS.list.map(x=>{const A=x.onset?tzParts(x.onset):null,B=x.ends?tzParts(x.ends):null;
      const a=!A||A.di<di?0:A.di>di?99:A.h,b=!B||B.di>di?24:B.di<di?-1:B.h;return Object.assign({a,b,eff:alertRule(x.event)[1],note:alertRule(x.event)[2]},x)}).filter(x=>x.b>x.a&&x.a<24);
    alertCache[di]={k:ck,a:out};return out}
  if(liveActive(di))return [];   // live weather without the NWS alert feed: never invent official warnings
  const sk="S"+(LIVE_ALERTS.list?LIVE.version:"");if(alertCache[di]&&alertCache[di].k===sk)return alertCache[di].a;
  const d=simDay(di),R=rng("alerts|"+di),out=[],add=(event,a,b,headline,desc)=>{const r=alertRule(event);out.push({event,a,b,headline,desc,eff:r[1],note:r[2],sim:1})};
  const svr=d.map((w,i)=>w.lt&&w.gust>=40?i:-1).filter(i=>i>=0);
  if(svr.length){const a=svr[0]/4-.25,b=(svr[svr.length-1]+1)/4+.5;add("Severe Thunderstorm Warning",a,b,"Severe thunderstorm warning until "+fmtShort(b),"A severe thunderstorm capable of 60 mph wind gusts and frequent lightning is moving over the area.");
    if(Math.max(...svr.map(i=>d[i].gust))>=44&&R()<.08){const t=svr[0]/4+.25;add("Tornado Warning",t,t+.5,"Tornado warning until "+fmtShort(t+.5),"Radar indicated rotation in a thunderstorm near the resort. Take shelter in a sturdy building now.")}}
  const lts=d.map((w,i)=>w.lt?i:-1).filter(i=>i>=0);
  if(lts.length&&!svr.length&&R()<.5){const a=Math.max(0,lts[0]/4-1.5),b=(lts[lts.length-1]+1)/4+1;add("Severe Thunderstorm Watch",a,b,"Severe thunderstorm watch until "+fmtShort(b),"Conditions are right for strong storms this afternoon. Keep an eye on the sky and this screen.")}
  let run=0,hv=-1;for(let i=0;i<96;i++){if(d[i].rain>=3){run++;if(run>=3)hv=i}else run=0}
  if(hv>=0){const b=hv/4+1.5;add(run>=6||R()<.15?"Flash Flood Warning":"Flood Advisory",hv/4-.5,b,(run>=6?"Flash flood warning":"Flood advisory")+" until "+fmtShort(b),"Heavy rain is causing ponding on walkways and fast-rising water in low spots.")}
  const windy=d.filter(w=>w.gust>=38&&!w.lt).length;if(windy>=8)add("Wind Advisory",8,20,"Wind advisory until 8 PM","Gusts up to 45 mph. Loose objects may blow around.");
  const hot=d.filter(w=>w.temp>=93).length;if(hot)add("Heat Advisory",11,19,"Heat advisory until 7 PM","Heat index values up to 108. Drink plenty of water and take breaks in the air conditioning.");
  if(Math.min(...d.slice(20,36).map(w=>w.temp))<=34)add("Cold Weather Advisory",0,10,"Cold weather advisory until 10 AM","Temperatures near freezing this morning.");
  if(d.slice(24,40).filter(w=>w.fog).length>=10)add("Dense Fog Advisory",5,10,"Dense fog advisory until 10 AM","Visibility a quarter mile or less in dense fog.");
  // real watches and warnings already issued for this future date (hurricanes, tropical storms and floods only ever come from these)
  if(LIVE_ALERTS.list)for(const x of LIVE_ALERTS.list){const A=x.onset?tzParts(x.onset):null,B=x.ends?tzParts(x.ends):null;if(A&&A.di>di)continue;if(B&&B.di<di)continue;
    out.push(Object.assign({a:!A||A.di<di?0:A.h,b:!B||B.di>di?24:B.h,eff:alertRule(x.event)[1],note:alertRule(x.event)[2]},x))}
  alertCache[di]={k:sk,a:out};return out}
function alertsAt(di,h){return alertsFor(di).filter(x=>h>=x.a&&h<x.b)}
function alertBlock(r,di,h){for(const x of alertsAt(di,h)){
    if(x.eff==="all")return x.event;
    if(x.eff==="outdoor"&&r.outdoor)return x.event;
    if(x.eff==="water"&&r.water)return x.event;
    if(x.eff==="windy"&&r.outdoor&&r.wind&&r.wind<=30)return x.event}
  return null}
/* Lightning: outdoor rides stay closed until their hold after the last strike (30 minutes; Tempest River
   Rapids and Blackwater Expedition wait 45, and close as soon as a storm is on its way). On the live feed
   the clock starts at the exact time of the last strike. Every other limit has its own hold too: wind has to
   stay under the limit for 15 minutes, rides that close for rain need 15 minutes of test runs once it eases
   (30 for Radiator Racers), and Mountain Ranger Rescue's magnets need 45 dry minutes. */
/* Freeze rule (Skyspinner Carousel): once it has been below 32°F for 6 hours in a row (open or not), its gears can
   freeze, so it stays closed until it has been above 32°F for 2 hours in a row. */
const frzCache={};
function frozenSlots(di){const ck=di+"|"+(liveActive(di)?LIVE.version:"s");if(frzCache[ck])return frzCache[ck];let below=0,above=0,frozen=false;const out=new Array(96).fill(false);
  for(let k=di-3;k<=di;k++){const d=wxDay(k);for(let s=0;s<96;s++){const T=d[s].temp;if(T<32){below++;above=0;if(below>=24)frozen=true}else{below=0;if(T>32){above++;if(frozen&&above>=8)frozen=false}else above=0}if(k===di)out[s]=frozen}}
  return frzCache[ck]=out}
const LIVE_STRIKE={};
function noteStrike(ms){const t=tzParts(ms),k=t.di;if(!(LIVE_STRIKE[k]>=t.h))LIVE_STRIKE[k]=t.h}
function wxBlock(r,di,s,h){const d=wxDay(di),w=d[s];if(!w)return null;const hh=h==null?(s+.5)/4:h;
  const al=alertBlock(r,di,hh);if(al)return al;
  if(r.freeze&&frozenSlots(di)[s])return "Freezing temperatures";
  if(r.outdoor){const hold=(r.ltHold||30)/60,he=h==null?(s+1)/4:h;
    for(let k=s;k>=0&&k>=s-Math.ceil(hold*4)-1;k--)if(d[k].lt&&(k+1)/4+hold>he-1e-6&&!(d[k].live&&LIVE_STRIKE[di]!=null))return "Lightning in the area";
    if(LIVE_STRIKE[di]!=null&&liveActive(di)&&he>=LIVE_STRIKE[di]&&he<LIVE_STRIKE[di]+hold)return "Lightning in the area";
    if(r.ltLead)for(let k=s+1;k<=s+r.ltLead/15&&k<96;k++)if(d[k].lt&&!d[k].live)return "Storm approaching"}
  if(r.wind)for(let k=s;k>=0&&k>=s-(r.windHold||15)/15;k--)if(d[k].gust>=r.wind)return "High winds";
  if(r.rainMax!=null)for(let k=s;k>=0&&k>=s-(r.rainClear||15)/15;k--)if(d[k].rain>r.rainMax)return d[k].rain>=3?"Heavy rain":"Rain";
  if(r.rainHold){for(let k=s;k>=0&&k>=s-r.rainHold/15;k--)if(d[k].rain>=1)return "Rain in the area"}
  if(r.puddle){let run=0,last=-99,shut=false;   // light rain is fine until it rains steadily for 45 minutes or harder rain hits; then it waits until 30 dry minutes after the last drop
    for(let k=0;k<=s;k++){const x=d[k];if(x.rain>=1){run++;last=k}else run=0;if(x.rain>=2||run>=3)shut=true;if(shut&&k>last+r.puddle/15)shut=false}
    if(shut)return "Standing water"}
  if(r.minTemp&&w.temp<r.minTemp)return "Cold temperatures";
  return null}
/* When a weather-closed ride should be back, if the weather plays along (null if not within 4 hours) */
function wxReopen(r,di,h){const s=slotOf(h);if(LIVE_STRIKE[di]!=null&&liveActive(di)&&r.outdoor){const t=LIVE_STRIKE[di]+(r.ltHold||30)/60;if(t>h&&!wxBlock(r,di,Math.min(95,slotOf(t)),t))return t}
  for(let k=s+1;k<Math.min(96,s+17);k++)if(!wxBlock(r,di,k,k/4))return k/4;return null}
const rate=r=>r.delay?(r.delay.perWeek?r.delay.perWeek/7:(r.delay.perMonth||0)/30):0;
/* A brand-new resort breaks down more while crews learn its systems. Elemental Universe opened in
   early 2026; the extra delays fade steadily and are gone by California spring break (late March 2027). */
/* Elemental Universe is brand new, so everything there breaks down and runs late more often. The boost holds
   at full strength through the winter, starts easing in mid-January and is back to normal by March 1, 2027. */
function parkBoost(di){if(!SOCAL)return 1;const a=dayIndex({y:2027,m:1,d:15}),b=dayIndex({y:2027,m:3,d:1});const x=Math.max(0,Math.min(1,(b-di)/(b-a))),f=x*x*(3-2*x);return 1+1.2*f}
/* New rides: before opening day they're "coming soon"; for their first months they break down far
   more often (about 5x on opening week, easing back to normal over roughly six months) and draw
   extra crowds (hype). A new headliner also spreads crowds out a little across the rest of the park. */
const openDi=r=>{if(!r.openDate)return null;const [y,m,d]=r.openDate.split("-").map(Number);return dayIndex({y,m,d})};
function ageDays(r,di){const o=openDi(r);return o==null?null:di-o}
function newMult(r,di){const a=ageDays(r,di);return a==null||a<0?1:1+4*Math.exp(-a/75)}
function hypeMult(r,di){const a=ageDays(r,di);return a==null||a<0?1:1+.6*Math.exp(-a/60)}
function notOpenYet(r,di){const a=ageDays(r,di);return a!=null&&a<0}
function newRideSpread(park,di){return D.rides.some(x=>x.park===park.id&&x.flagship&&ageDays(x,di)!=null&&ageDays(x,di)>=0&&ageDays(x,di)<365)}
const sevCache={},freshCache={};
function freshSevere(park,di){
  const ck=park.id+"|"+di;if(ck in freshCache)return freshCache[ck];
  const R=rng("severe|"+ck);let out=null;
  const rides=D.rides.filter(r=>r.park===park.id&&r.delay&&!notOpenYet(r,di)),boost=rides.reduce((a,r)=>a+.02*(newMult(r,di)-1),0);
  if(R()<TUNING.severeChance*parkBoost(di)+boost){const w=r=>rate(r)*newMult(r,di),tot=rides.reduce((s,r)=>s+w(r),0);
    let q=R()*tot,pick=rides[0];for(const r of rides){q-=w(r);if(q<=0){pick=r;break}}
    const start=10+R()*7.5,esc=(45+R()*45)/60,q2=R();
    out={id:pick.id,start,closeAt:start+esc,extra:q2<.5?0:q2<.88?1:2}}
  return freshCache[ck]=out;
}
function severeFor(park,di){ // a ride that reopened after a severe day can fail again the next day (rare)
  const ck=park.id+"|"+di;if(ck in sevCache)return sevCache[ck];
  let out=freshSevere(park,di);
  if(!out){const y=freshSevere(park,di-1);if(y&&y.extra===0){const R=rng("repeat|"+ck);if(R()<TUNING.repeatNextDay){const start=9.5+R()*8,q=R();out={id:y.id,start,closeAt:start+(40+R()*40)/60,extra:q<.55?0:q<.9?1:2,repeat:1}}}}
  if(out){const q=x=>Math.ceil(x*4-1e-9)/4;out=Object.assign({},out,{start:q(out.start),closeAt:Math.max(q(out.start)+.25,q(out.closeAt))})}   // statuses move on the 15-minute tick
  return sevCache[ck]=out;
}
function maintFor(r,di){const park=parkOf(r);for(let k=1;k<=2;k++){const s=severeFor(park,di-k);if(s&&s.id===r.id&&s.extra>=k)return {back:di-k+s.extra+1}}return null}
const delayCache={};

function delaysFor(park,c,hours){
  const ck=park.id+"|"+c.key;if(delayCache[ck])return delayCache[ck];
  const di=dayIndex(c),sv=severeFor(park,di);
  const rides=D.rides.filter(r=>r.park===park.id&&r.delay&&!(sv&&sv.id===r.id)&&!maintFor(r,di)&&!notOpenYet(r,di));
  const total=rides.reduce((s,r)=>s+rate(r),0)||1,boost=parkBoost(di),scale=TUNING.delaysPerDay*boost/total,R=rng("delays|"+park.id+"|"+c.key);
  let hits=[];rides.forEach(r=>{const x=R(),p=rate(r)*scale*newMult(r,di);if(x<p)hits.push({r,x:x/newMult(r,di)})});
  hits.sort((a,b)=>a.x-b.x);hits=hits.slice(0,(R()<TUNING.thirdDelayChance?TUNING.maxDelays+1:TUNING.maxDelays)+(boost>1.25?1:0));
  rides.forEach(r=>{const m=newMult(r,di);if(m>1.5&&hits.some(h=>h.r===r)&&R()<(m-1)*.2)hits.push({r,x:1})}); // a brand-new ride can stop twice in one day
  const out=[];
  hits.forEach(hv=>{
    const r=hv.r,list=r.delay.scenarios.filter(s=>!s.months||s.months.includes(c.m-1)),sc=list.length?list:r.delay.scenarios;
    let q=R()*sc.reduce((s,x)=>s+x.w,0),pick=sc[0];for(const s of sc){q-=s.w;if(q<=0){pick=s;break}}
    const dur=(pick.est+Math.round(-5+R()*25))/60;let start=null;
    for(let t=0;t<8&&start===null;t++){const morning=R()<TUNING.morningFaultShare,st=morning?9.1+R()*1.4:9.5+R()*Math.max(.5,(hours.close-1.2-dur)-9.5);
      if(out.every(o=>st+dur+.4<o.start||st>o.end+.4))start=st}
    if(start!==null){const st=Math.ceil(start*4)/4;out.push({id:r.id,start:st,end:st+Math.max(.25,Math.round(dur*4)/4),s:pick})}   // every delay starts and ends on the 15-minute tick, so the shortest is 15 minutes
  });
  // glitchy rides (Defying Gravity) stop for a few minutes a couple of times a day; a day with none is rare
  rides.filter(r=>r.glitch).forEach(r=>{const G=rng("glitch|"+r.id+"|"+c.key),g=r.glitch,L=Math.exp(-g.perDay);let n=0,p=1;do{n++;p*=G()}while(p>L);n--;
    if(n===0&&G()<.6)n=1;
    for(let k=0;k<n;k++){const mins=g.est[0]+G()*(g.est[1]-g.est[0]),sc=g.scenarios[Math.floor(G()*g.scenarios.length)];
      for(let t=0;t<6;t++){const st=Math.ceil((9.3+G()*Math.max(.5,hours.close-.7-9.3))*4)/4;
        if(out.every(o=>o.id!==r.id||st+.25+.25<o.start||st>o.end+.25)){out.push({id:r.id,start:st,end:st+.25,s:Object.assign({est:Math.round(mins),w:1},sc),glitch:1});break}}}});
  out.sort((a,b)=>a.start-b.start);
  return delayCache[ck]=out;
}


function downIds(park,c,h){ // rides not running at hour h (no wait math here, so nothing loops)
  const hours=hoursFor(park,c.y,c.m,c.d),di=dayIndex(c),set=new Set(),sv=severeFor(park,di),s=slotOf(h);
  delaysFor(park,c,hours).forEach(x=>{if(h>=x.start&&h<x.end)set.add(x.id)});
  if(sv&&h>=sv.start)set.add(sv.id);
  D.rides.forEach(r=>{if(r.park===park.id&&(maintFor(r,di)||wxBlock(r,di,s)))set.add(r.id)});
  return set;
}

/* ── 8 SHOWS ──────────────────────────────────────────────────────── */
const showCache={};
/* Two-stage shows (The Hawkins Tapes): each theater runs the show, then takes 15 to 20 minutes to
   clear the room while a janitor runs through and crews check the animatronics and effects. The two
   theaters are staggered, so a show starts about every 25 minutes. Sometimes one theater goes down
   for an hour or two and only the other keeps running. */
/* Two-theater shows (The Hawkins Tapes). It's the most high-tech thing in the park, so it runs late and
   loses a theater more than anything else, even after the new-park boost fades. The two theaters are never
   down at the same time: if the second one breaks while the first is still being fixed, it holds until the
   first is back. When a theater goes down on a day only one was running, crews bring the other one up to
   cover: about 1.5 to 2 hours if it wasn't scheduled to run at all that day, about half that if it was
   already planned to open later. */
function stagedDay(sh,c,hours,R){
  const di=dayIndex(c),boost=parkBoost(di),len=sh.length/60,out=[],last=hours.close-1-len,q=x=>Math.ceil(x*12)/12;
  const cr=planOf(c.y,c.m,c.d),M=rng("stagemode|"+sh.id+"|"+c.key),mode=cr.score<4?"one":M()<(cr.score<6.5?.55:cr.score<8.5?.3:.1)?"late":"both";
  const bPlan=mode==="late"?12+Math.floor(M()*9)/4:null;
  const dp=Math.min(.75,(sh.downP||.07)*boost);
  const mk=k=>{const D=rng("stage|"+sh.id+"|"+c.key+"|"+k);if(D()>dp)return null;const lo=(k===1&&bPlan?bPlan:sh.first)+.5,hi=Math.max(lo+.25,last-1);const a=q(lo+D()*(hi-lo));return {a,b:q(a+.75+D()*1.25+(D()<.3?1+D()*1.5:0)),why:sh.stageDown[Math.floor(D()*sh.stageDown.length)]}};
  const down=[mk(0),mode==="one"?null:mk(1)];
  if(down[0]&&down[1]&&down[1].a<down[0].b+.25&&down[1].b>down[0].a-.25){const d=down[1].b-down[1].a;down[1].a=q(Math.max(down[1].a,down[0].b+.25));down[1].b=q(down[1].a+d);if(down[1].a>last-.5)down[1]=null}
  if(down[1]&&down[0]&&down[0].a<down[1].b+.25&&down[0].b>down[1].a-.25)down[0]=null;   // never both at once
  let bStart=bPlan,cover=null;const A=down[0];
  if(A&&(mode==="one"||(mode==="late"&&A.a<bPlan))){const planned=mode==="late",D=rng("spin|"+sh.id+"|"+c.key),spin=planned?.75+D()*.25:1.5+D()*.5,s=q(A.a+spin);
    A.spin={planned,at:s};
    if(planned)bStart=Math.min(bPlan,s);
    else if(s<Math.min(A.b-.4,last))cover={a:s,b:A.b};
    else A.spin.none=true}
  const run=(k,from,until)=>{let t=from,prev=null;while(t<=Math.min(last,until)){const T=Math.round(t*12)/12,dn=down[k]&&T+len>down[k].a&&T<down[k].b,late=!dn&&R()<sh.delayP*boost;
      out.push({t:T,stage:k,delay:late?5+Math.floor(R()*(boost>1.5?4:3))*5:0,reason:late?sh.delays[Math.floor(R()*sh.delays.length)]:null,reveal:late?(prev!=null?prev+len:T-.75):null,down:dn?down[k]:null,cover:k===1&&mode==="one"});
      prev=T;t+=len+(15+R()*5)/60}};
  run(0,sh.first,99);
  if(mode==="both")run(1,sh.first+((len*60+17.5)/2)/60,99);else if(mode==="late")run(1,bStart,99);else if(cover)run(1,cover.a,cover.b-.1);
  out.sort((a,b)=>a.t-b.t);return {dark:null,perf:out,down,mode,bStart,bPlan,cover};
}
function rawShowDay(sh,c){
  const ck=sh.id+"|"+c.key;if(showCache[ck])return showCache[ck];
  const park=RES.parks.find(p=>p.id===sh.park),hours=hoursFor(park,c.y,c.m,c.d),cr=planOf(c.y,c.m,c.d),R=rng("show|"+ck);
  if(R()<sh.darkP)return showCache[ck]={dark:sh.dark,perf:[]};
  if(hours.closed)return showCache[ck]={dark:hours.why||"Closed today",perf:[]};
  if(sh.stages)return showCache[ck]=stagedDay(sh,c,hours,R);
  // The nightly spectacular starts the second the park closes, or at 10 PM when the park is open later than that, in all
  // three viewing zones at once. The only show allowed past the hour-before-close rule. Canceled for lightning,
  // heavy rain or strong wind, called 30 minutes ahead.
  if(sh.nightly){const di=dayIndex(c),t=JAX?Math.min(SHOW_LATEST,hours.close):hours.close,w=wxDay(di)[Math.min(95,slotOf(t))];
    const p={t,delay:0,reason:null,reveal:null};if(hours.early){p.cancel=true;p.reveal=Math.max(0,t-3);p.cancelWhy=hours.why}   // the park closes early: no closing show tonight
    else if(w&&(w.lt||w.rain>=3||w.gust>=28)){p.cancel=true;p.reveal=t-.5;p.cancelWhy=w.lt?"Lightning in the area":w.rain>=3?"Heavy rain":"Strong winds"}
    return showCache[ck]={dark:null,perf:[p]}}
  const tier=cr.score<4?0:cr.score<7.5?1:cr.score<9?2:3;let n=sh.counts[tier];
  if(cr.score>=9.6&&cr.hol&&R()<.3)n=sh.counts[4];
  if(JAX&&hours.close>22&&!hours.closed)n+=hours.close-22;   // open late: room for another show or two
  // first show: never during early entry; most start 10:15 to 10:30, earlier on busy days, later on quiet ones
  const opts=[[10.5,10.75,11],[10.25,10.5,10.5],[10.25,10.25,10.5],[10,10,10.25]][tier];
  let first=Math.max(sh.first,opts[Math.floor(R()*3)]);
  if(sh.first>=11)first=sh.first+(tier>=2?0:[0,.5,1][Math.floor(R()*3)]);
  // the last show usually starts about 90 minutes before closing and always ends at least an hour before it
  const RC=rng("close|"+ck),latest=Math.min(hours.close-1.5,hours.close-1-sh.length/60)-(RC()<.25?.25:0),gap=sh.gap/60;
  while(n>1&&(latest-first)/(n-1)<gap)n--;
  const step=n>1?(latest-first)/(n-1):0,perf=[],len=sh.length/60,lim=hours.close-1,boost=parkBoost(dayIndex(c));
  for(let i=0;i<n;i++)perf.push({t:Math.round((first+i*step)*4)/4,delay:0,reason:null,reveal:null});
  // Delays work like a ride's: crews find a problem in the safety check between shows and hold the next one
  // 30 to 40 minutes to fix it, so nobody knows until the show before it has ended (only a cast change is
  // ever announced ahead). Every later show is flexed back behind it, and one that would end less than an hour
  // before closing is canceled.
  let root=null;
  perf.forEach((p,i)=>{const own=R()<sh.delayP*boost?30+Math.floor(R()*3)*5:0,adv=own&&R()<.05,prev=perf[i-1],prevEnd=prev?prev.t+prev.delay/60+len:null;
    let st=p.t+own/60;if(prevEnd!=null&&(root||own))st=Math.max(st,prevEnd+.25);const d=Math.round((st-p.t)*12)*5;
    if(own){p.delay=d;p.reason=adv?"A cast change today":sh.delays[Math.floor(R()*sh.delays.length)];p.reveal=adv?0:prevEnd!=null?prevEnd:p.t-.75;root=p}
    else if(d>0&&root){p.delay=d;p.reason="Pushed back after the "+fmtShort(root.t)+" show was delayed";p.reveal=root.reveal}
    if(p.t+p.delay/60+len>lim+1e-6){p.cancel=true;p.reveal=root?root.reveal:0}});
  return showCache[ck]={dark:null,perf};
}
/* Shows in the same park never start within 15 minutes of each other, so guests aren't
   forced to pick one; a clashing performance slides 15 or 30 minutes. */
const parkShowCache={};
function showDay(sh,c){
  const pk=sh.park+"|"+c.key;
  if(!parkShowCache[pk]){const out={},taken=[],park=RES.parks.find(p=>p.id===sh.park),hours=hoursFor(park,c.y,c.m,c.d);
    D.shows.filter(x=>x.park===sh.park).forEach(x=>{
      const raw=rawShowDay(x,c),d={dark:raw.dark,perf:raw.perf.map(p=>Object.assign({},p)),down:raw.down||null,mode:raw.mode,bStart:raw.bStart,bPlan:raw.bPlan,cover:raw.cover};
      if(!x.stages&&!x.nightly&&hours.late)d.perf=d.perf.filter(p=>p.t>=hours.open+.25);   // opening late: no shows before the gates open
      if(!x.stages&&!x.nightly)d.perf.forEach(p=>{const ok=t=>t>=x.first&&t>=(hours.late?hours.open+.25:0)&&t+x.length/60<=hours.close-1&&!taken.some(u=>Math.abs(u-t)<.25);
        if(!ok(p.t)){for(const dlt of [.25,-.25,.5,-.5,.75]){if(ok(p.t+dlt)){p.t+=dlt;break}}}taken.push(p.t)});
      if(hours.gap)d.perf.forEach(p=>{if(p.t+x.length/60>hours.gap[0]&&p.t<hours.gap[1]){p.cancel=true;p.reveal=hours.gap[0]-.25;p.cancelWhy=hours.why}});   // closed for flooding
      out[x.id]=d});
    parkShowCache[pk]=out}
  const base=parkShowCache[pk][sh.id],h=c.h==null?0:c.h,known=p=>p.reveal==null||h>=p.reveal;
  if(!base.perf.some(p=>p.reveal!=null))return base;
  return Object.assign({},base,{perf:base.perf.filter(p=>!(p.cancel&&known(p))).map(p=>known(p)?p:Object.assign({},p,{delay:0,reason:null,cancel:false})),canceled:base.perf.filter(p=>p.cancel&&known(p))});
}
/* ── 8b ENTERTAINMENT (Jacksonville) ──────────────────────────────────
   Parades and limited-time events by season, and character meet and greets. Data lives in entertainment.js.
   Seasons follow the real Orlando calendar: the holidays run from the Saturday 12 days before Thanksgiving to the first Sunday
   after New Year's Day, Carnaval from the first Saturday of February to the day before Easter. */
function seasonSpan(id,y){const T=nthDow(y,11,4,4),E=easter(y),M=nthDow(y,5,1,-1),k=o=>keyOf(o);
  if(id==="holidays"){const s=shift(y,11,T,-12);let d=2;while(dowOf(y+1,1,d)!==0)d++;return [[k(s),k({y:y+1,m:1,d})]]}
  if(id==="carnaval")return [[k({y,m:2,d:nthDow(y,2,6,1)}),k(shift(y,E.m,E.d,-1))]];
  if(id==="halloween")return [[k({y,m:10,d:nthDow(y,10,5,1)}),k({y,m:10,d:31})]];
  if(id==="stars")return [[k(shift(y,5,M,-2)),k({y,m:5,d:M})],[k({y,m:7,d:2}),k({y,m:7,d:5})]];
  if(id==="tree")return [[k(shift(y,11,T,1)),k({y,m:12,d:25})]];                  // the night after Thanksgiving to Christmas night
  if(id==="lanterns")return [[k(shift(y,9,nthDow(y,9,1,1),4)),k({y,m:9,d:30})]];   // the Friday after Labor Day to the end of September
  if(id==="nye")return [[k({y,m:12,d:31}),k({y,m:12,d:31})]];return []}
function inSeason(id,o){const k=keyOf(o);return [o.y-1,o.y].some(y=>seasonSpan(id,y).some(x=>k>=x[0]&&k<=x[1]))}
/* When an event goes out on a date: a list of start times, or an empty list if it doesn't run.
   Times are clock hours or sun times ("sunset+.6" moves with the season, and always leaves time before the park closes).
   Elemental Lands has two parade slots, one in the afternoon and one around sunset. A seasonal parade takes the slots it needs
   and the everyday Parade of the Elements fills whatever is left; the sunset one only goes out on slightly busier days. */
function onDays(e,o){const dow=dowOf(o.y,o.m,o.d),p=crowdPlan(o.y,o.m,o.d).score;
  if(e.season&&!inSeason(e.season,o))return false;
  if(e.season==="halloween"&&o.d>=24)return true;
  return !e.days||e.days==="all"||e.days.includes(dow)||(e.busy!=null&&p>=e.busy&&!(e.skipDays||[]).includes(dow))}
function eventTimes(e,o){if(!onDays(e,o))return [];
  const p=crowdPlan(o.y,o.m,o.d).score,H=hoursFor(RES.parks.find(x=>x.id===e.park),o.y,o.m,o.d),L=e.len/60;if(H.closed)return [];
  if(e.notHorror&&horrorNight(o.y,o.m,o.d))return [];
  const taken=e.fills?(D.events||[]).filter(x=>x!==e&&x.park===e.park&&x.season&&x.slot&&onDays(x,o)).flatMap(x=>x.slot):[];
  const out=[];e.times.forEach(x=>{if(x.min!=null&&p<x.min)return;if(x.slot&&taken.includes(x.slot))return;
    let t=x.t;if(typeof t==="string"){const off=Number(t.replace("sunset",""))||0;t=Math.min(Math.round((sunsetOf(H)+off)*4)/4,Math.floor((H.close-(e.gap==null?1:e.gap)-L)*4)/4)}
    if(x.stadium&&STAD&&stadiumDay(o).some(q=>/parade/i.test(q.name)))t=x.stadium;out.push(t)});
  return out}
function eventRuns(e,o){return eventTimes(e,o).length>0}
const eventCache={};
function eventsRaw(o){const key=keyOf(o),di=dayIndex(o),ck=key+"|"+(liveActive(di)?LIVE.version:"s");if(eventCache[key]&&eventCache[key].ck===ck)return eventCache[key].v;const W=wxDay(di),out=[];
  (D.events||[]).forEach(e=>{const ts=eventTimes(e,o);if(!ts.length)return;const H=hoursFor(RES.parks.find(p=>p.id===e.park),o.y,o.m,o.d);
    ts.forEach(t=>{const p={e,t,delay:0,len:e.len/60,reveal:null};
      // rain, lightning or strong wind on the route: hold it up to an hour, and call it off if it doesn't clear
      const bad=a=>{for(let s=slotOf(a);s<=slotOf(a+p.len-.01);s++){const w=W[s];if(w&&(w.lt||w.rain>=2||w.gust>=35))return w.lt?"Lightning in the area":w.rain>=2?"Heavy rain":"Strong winds"}return null};
      const why=bad(t);if(why){p.why=why;p.reveal=t-.5;const d=[.5,1].find(x=>!bad(t+x)&&t+x+p.len<=H.close-.25);if(d&&e.kind!=="party")p.delay=d*60;else p.cancel=true}
      if(!p.cancel&&t+p.delay/60+p.len>H.close+.01){p.cancel=true;p.why=H.why||"The park closes early";p.reveal=Math.max(0,t-3)}
      if(H.gap&&t<H.gap[1]&&t+p.len>H.gap[0]){p.cancel=true;p.why=H.why;p.reveal=H.gap[0]-.25}
      out.push(p)})});
  out.sort((a,b)=>a.t-b.t);eventCache[key]={ck,v:out};return out}
// What a guest would see right now: weather holds only show up about 30 minutes ahead
function eventsDay(c,park){return eventsRaw(c).filter(p=>!park||p.e.park===park).map(p=>{const known=p.reveal==null||c.h>=p.reveal,q=known?p:Object.assign({},p,{delay:0,cancel:false,why:null}),s=q.t+q.delay/60;
  return Object.assign({},q,{start:s,st:q.cancel?"off":c.h<s?(q.delay?"late":"soon"):c.h<s+q.len?"now":"done"})})}
function eventNextDate(e,c){for(let i=dayIndex(c)+1;i<dayIndex(c)+400;i++){const o=fromIndex(i);if(eventRuns(e,o))return o}return null}
/* Characters. On a normal day most come out for a few visits. In the holiday season, and on the busiest days, performers keep
   trading off so they're out nearly all day. */
function meetFull(o){const p=crowdPlan(o.y,o.m,o.d);return inSeason("holidays",o)||p.score>=7.5||(p.hol&&p.score>=6.5)}
function robotDown(id,di,odds){for(let k=di-5;k<=di;k++){if(rnd(id+"|"+k)<(odds||.011)){const back=k+2+Math.floor(rnd(id+"len|"+k)*4);if(back>di)return {from:k,back}}}return null}
const meetCache={};
function meetDay(m,c){const ck=m.id+"|"+keyOf(c);if(meetCache[ck])return meetCache[ck];const H=hoursFor(RES.parks.find(p=>p.id===m.park),c.y,c.m,c.d),full=meetFull(c)||!!(m.fullSeason&&inSeason(m.fullSeason,c)),R=rng("meet|"+ck),P=full?m.full:m.norm,sv=v=>meetCache[ck]=v;
  if(H.closed)return {off:true,why:H.why||"Closed today",sets:[]};
  if(m.robot){const x=robotDown(m.id,dayIndex(c),m.odds);if(x)return sv({off:true,why:"In for repairs",back:x.back,sets:[]})}
  if(!full&&m.norm.sets&&R()<(m.rare||.012))return sv({off:true,why:"Not out today",sets:[]});
  const at=x=>x==="ee"?(H.ee||H.open):x==="close"?H.close:typeof x==="string"?H.close-Number(x.split("-")[1]):x;let sets;
  if(P.span){const a=Math.max(at(P.span[0]),H.ee&&m.virtual?H.ee:H.open),b=Math.min(H.close,at(P.span[1]));sets=[[a,b]];
    if(P.gaps){const g=Math.round((13+R()*2)*4)/4;sets=[[a,g],[g+.75,b]]}}
  else{const n=P.sets[0]+Math.floor(R()*(P.sets[1]-P.sets[0]+1)),first=10.25+Math.floor(R()*3)/4,last=Math.min(H.close-1.5,n<3?17.5:20)-P.len;sets=[];
    for(let i=0;i<n;i++){const a=Math.round((first+(n>1?(last-first)*i/(n-1):R()*4)+(i&&i<n-1?(R()-.5)*.5:0))*4)/4;sets.push([a,a+P.len])}}
  if(H.gap)sets=sets.flatMap(x=>x[1]<=H.gap[0]||x[0]>=H.gap[1]?[x]:[[x[0],H.gap[0]],[H.gap[1],x[1]]].filter(q=>q[1]-q[0]>.4));
  if(m.inParade)eventsRaw(c).filter(p=>m.inParade.includes(p.e.id)&&!p.cancel).forEach(p=>{const a=Math.floor((p.t+p.delay/60)*4-1)/4,b=Math.ceil((p.t+p.delay/60+p.len)*4+1)/4;sets=sets.flatMap(x=>x[1]<=a||x[0]>=b?[x]:[[x[0],a],[b,x[1]]].filter(q=>q[1]-q[0]>.4))});   // he can't be in two places at once
  const v={sets:sets.filter(x=>x[1]-x[0]>=.4),full,allDay:!!P.span};return H.closure||H.gap?v:sv(v)}
function meetCrowd(c){const x=crowdFor(c.y,c.m,c.d).score;return x<=5?.45+.55*(x-1)/4:x<=8?1+.4*(x-5)/3:1.4+.4*(x-8)/2}
/* A character talks to one group at a time, so even a long line isn't many people: about 120 guests an hour (m.rate), against
   1,000 to 3,500 on a ride. People in line = guests an hour x the wait. */
function meetHolds(m,c,h){const v=Math.min(m.cap,m.base*meetCrowd(c)*(h<11?.75:h<16.5?1:.8));return (m.rate||120)*(v/60+.06)}
function meetNow(m,c){const day=meetDay(m,c),h=c.h;if(day.off)return {st:"off",label:day.why,day};
  const cur=day.sets.find(x=>h>=x[0]&&h<x[1]),nx=day.sets.find(x=>h<x[0]);
  if(!cur)return {st:nx?"soon":"done",label:nx?"Next at "+fmtShort(nx[0]):"Done for today",day,next:nx};
  if(m.outdoor){const w=wxDay(dayIndex(c)),s=slotOf(h),b=[w[Math.max(0,s-1)],w[s]].find(x=>x&&(x.lt||x.rain>=2));if(b)return {st:"hold",label:b.lt?"Inside for lightning":"Inside for the rain",day,until:cur[1]}}
  const cf=meetCrowd(c),tod=h<10?.6:h<11?.8:h<16.5?1:h<19?.85:.65,rain=m.indoor&&(wxDay(dayIndex(c))[slotOf(h)]||{}).rain>=1?1.25:1;
  const warm=Math.min(1,.45+(h-cur[0])*1.1),v=m.base*cf*tod*rain*warm*(.9+.2*rnd(m.id+c.key+Math.floor(h*4))),wait=Math.min(m.cap,Math.max(m.virtual?0:5,Math.round(v/5)*5));
  return {st:"open",wait,until:cur[1],label:"Until "+fmtShort(cur[1]%24),day}}
/* Seating: doors open 15 minutes before a show (30 for Icebound's arena). How fast it fills depends on
   how many guests are in the park at showtime and how much of the crowd wants this show. A packed
   house fills in about 5 minutes, never faster than 3; on quiet days some shows never fill. */
const FILL=[[1,.9],[1.15,.5],[1.3,.3],[1.5,.18],[2,.12],[3,.1]],SHOW_PULL=[[1,.6],[5,.9],[7,1.2],[8,1.5],[9,1.8],[10,2.1]],seatCache={};
function seating(sh,p,c){
  const ck=sh.id+"|"+c.key+"|"+p.t+"|"+p.delay;if(seatCache[ck])return seatCache[ck];
  const park=RES.parks.find(x=>x.id===sh.park),start=p.t+p.delay/60,W=sh.doors||15,doors=start-W/60;
  if(POP_ON){const Pd=popDay(dayIndex(c)),x=Pd&&Pd.shows[sh.id+"|"+p.t];if(x)return seatCache[ck]={doors,start,fill:x.fill!=null&&x.fill<start?Math.max(doors+3/60,x.fill):null,ratio:x.taken/sh.seats,taken:x.taken}}
  const R=rng("seat|"+ck),pull=interp(SHOW_PULL,crowdFor(c.y,c.m,c.d).score);  // packed parks send more people to shows
  const demand=guests(park,c,start).now*sh.draw*pull*(.9+R()*.2),ratio=demand/sh.seats;
  let fill=null;if(ratio>1){fill=doors+Math.max(3,Math.round(W*interp(FILL,ratio)+(R()*2-1)))/60;if(fill>=start)fill=null}
  return seatCache[ck]={doors,start,fill,ratio};
}
function seatState(sh,p,c,h){const s=seating(sh,p,c),en=s.start+sh.length/60;
  if(h>=en)return {k:"past",start:s.start};if(h>=s.start)return {k:"now",start:s.start};
  if(h<s.doors)return {k:"before",doors:s.doors,start:s.start};
  if(s.fill!=null&&h>=s.fill)return {k:"full",start:s.start};
  return {k:s.fill==null&&h>=s.start-5/60?"open":"seating",start:s.start}}
function perfState(p,sh,h){const st=p.t+p.delay/60,en=st+sh.length/60;
  if(h>=en)return "past";if(h>=st)return "now";if(p.delay&&h>=p.t-.75)return "late";return "up"}


/* ── 9 WAITS ──────────────────────────────────────────────────────────
   Base wait from the crowd score, then the day's shape and every live effect. */
function spikeRides(park,c){const flag=D.rides.filter(r=>r.park===park.id&&r.flagship);if(!flag.length)return [];
  const R=rng("spike|"+park.id+"|"+c.key),n=crowdFor(c.y,c.m,c.d).score>=6?2:1,pool=flag.slice(),out=[];
  for(let i=0;i<n&&pool.length;i++)out.push(pool.splice(Math.floor(R()*pool.length),1)[0].id);return out}
function baseByCrowd(r,s){const top=Math.min(r.max,r.top||r.w8*1.35),pts=[[1,r.w5*.45],[5,r.w5],[8,r.w8],[10,top]];
  for(let i=1;i<pts.length;i++){if(s<=pts[i][0]){const a=pts[i-1],b=pts[i];return a[1]+(b[1]-a[1])*(s-a[0])/(b[0]-a[0])}}return top}
// Water rides live and die by the temperature: near-empty on a 69° day, 2-hour lines on a 92° July afternoon.
const WATER_HEAT=[[50,.15],[60,.18],[68,.22],[74,.35],[80,.65],[86,.9],[90,1.05],[95,1.2],[100,1.3]];
function waterMult(r,di,s){if(r.seasonal!=="water")return 1;const w=wxDay(di)[s];return interp(WATER_HEAT,w?w.temp:80)}
function smoothNoise(id,idx){const seg=Math.floor(idx/3),f=(idx%3)/3,e=f*f*(3-2*f),a=rnd(id+"|n|"+seg)*2-1,b=rnd(id+"|n|"+(seg+1))*2-1;return a+(b-a)*e}

function waitAt(r,park,c,h,o){
  o=o||{};const hours=hoursFor(park,c.y,c.m,c.d),cr=crowdFor(c.y,c.m,c.d),wk=c.dow===5||c.dow===6||c.dow===0,di=dayIndex(c),s=slotOf(h);
  if(h<9&&hours.ee&&r.ee&&r.area!=="fire"){let v=((wk?r.eeWe:r.eeWd)||r.w5*.5)*hypeMult(r,di);if(r.eeSummer&&c.m>=6&&c.m<=8)v+=r.eeSummer;v*=.85+(cr.score-5)*.05;if(r.seasonal==="water")v*=Math.min(1.2,waterMult(r,di,s)/.7);v*=weatherDay(di).f;return Math.max(5,Math.round(v/5)*5)}
  let v=baseByCrowd(r,cr.score)*waterMult(r,di,s);
  if(spikeRides(park,c).includes(r.id)&&cr.score<9.5)v*=1.12;          // one or two headliners run hot today
  v*=todMult(r,h,hours,c.dow);                                          // shape of the day
  v*=Math.pow(weatherDay(di).f,1.2)*Math.pow(retention(di,s),1.1);      // who came, and who stayed through the weather
  if(r.flagship&&h>=hours.open&&h<hours.open+.75)v*=1.12;               // rope drop rush on headliners
  if(r.nightDrop&&h>=19)v*=.86;
  v*=1+.08*smoothNoise(r.id,di*96+s);                                   // natural wobble
  if(r.summerMin&&c.m>=6&&c.m<=8&&h<hours.close-1)v=Math.max(v,r.summerMin);
  if(o.storm)v*=1.2;else if(o.rainy)v*=r.outdoor?.85:1.15;              // everyone heads indoors
  if(o.hot&&!r.outdoor)v*=1.06;                                         // air conditioning on hot afternoons
  if(o.reopen===1)v*=.7;else if(o.reopen===2)v*=1.15;                   // queue cleared, then the rush back
  if(o.displaced)v*=1.08;                                               // a headliner nearby is down
  if(o.showOut)v*=1.06;                                                 // a show just let out nearby
  const hy=hypeMult(r,di);v*=hy;                                         // brand-new ride buzz
  if(!r.openDate&&newRideSpread(park,di))v*=.96;                        // the new headliner soaks up riders from everything else
  v=Math.max(r.min,Math.min(r.max*hy,v));return Math.max(5,Math.round(v/5)*5);
}

/* ── 9b DINING & HOTELS ──────────────────────────────────────────────
   Restaurants work like Universal's: you find your own table, scan the QR code, order, and food comes to
   you. Only the fancier places (service:"host") seat you with an attendant. When every table is taken,
   parties wait outside until one opens. So the posted wait comes from seats vs. people who want to eat:
     • each restaurant has seats and an average table time (QR ordering keeps it fast)
     • guests in the park × how hungry the park is at that hour × the restaurant's pull = parties arriving
     • when arrivals outrun open tables a line builds; people give up on long lines and eat elsewhere
   That gives 5 to 10 minutes most of the day, about 15 at lunch and dinner, 20 to 30 on busy days.
   45 is the absolute cap; The Capitol (American barbecue) can reach 60 on American holidays and 70 on July 4th. */
const MEAL=[[7,.3],[8,.5],[9,.5],[10,.5],[11,.65],[11.75,.85],[12.25,.97],[13,.9],[13.5,.75],[14,.66],[15,.6],[16.5,.62],[17.25,.72],[18,.9],[18.75,.95],[19.5,.8],[20.5,.6],[21.5,.4],[24,.25]];
const BRUNCH=[[7,.5],[8,.8],[8.75,.97],[10,.92],[11,.78],[12.5,.72],[13.5,.6],[15,.45],[17,.4],[18,.42],[19.5,.28],[24,.2]];  // all-day breakfast: busy mornings, quieter evenings
const US_HOL=/New Year's Day|MLK|Presidents|Memorial|Juneteenth|Independence|Labor Day|Veterans|Thanksgiving$|Thanksgiving weekend/;
function usHoliday(y,m,d){if(m===7&&d===4)return "july4";if(m===12&&d===25)return "us";
  const cr=crowdFor(y,m,d);return cr.hol&&US_HOL.test(cr.reason)?"us":null}
/* Elemental Harbor is free to walk into and runs 11 AM to 2 AM every day; each place keeps its own
   hours (close is [Sunday–Thursday, Friday–Saturday]; 26 = 2 AM). Its crowd follows the clock differently
   from the parks: quiet afternoons where you walk straight in, then it fills after dark as park guests
   come out for dinner, shows and the late-night parties. Friday and Saturday nights are the big ones:
   the nicer restaurants book up completely around 7 to 9:30, casual spots get real waits, and counters
   like Shake Shack build a short line while pretzels and cookies stay walk-up. */
// At the Harbor: the chance someone deciding what's next goes to eat or drink, or into a shop
const H_EAT=[[11,.25],[12.5,.48],[14.5,.22],[17,.36],[18.5,.58],[20,.58],[21.5,.48],[23,.44],[24,.48],[26,.52]];
const H_SHOP=[[11,.38],[15,.42],[18,.32],[20,.3],[22,.26],[23.5,.05]];
// How much people want each Harbor spot (1 = average). Big names and cheap eats pull harder.
const HPOP={"mcdonalds":1.3,"cheesecake-factory":1.4,"shake-shack":1.35,"raising-canes":1.3,"voodoo":1.25,"krakens-cove":1.2,"hard-rock-cafe":1.1,"margaritaville":1.1,"crumbl":1.15,"bubba-gump":1,"cantina":.9,"anchor-ember":.85,"galley":.8,"tidepool-tea":.9,"cinnabon":.95,"auntie-annes":1,"ben-jerrys":1.1,"starbucks":1.1};
const HCURVE={
  dine:[[11,.25],[12.5,.45],[14,.2],[16.5,.18],[17.5,.45],[18.5,.85],[19.5,1],[20.5,.9],[21.5,.6],[23,.3],[24,.15]],
  fine:[[11.5,.25],[13,.35],[15,.1],[17,.45],[18.5,.9],[19.5,1],[20.5,.95],[21.5,.55],[23,.2]],
  counter:[[11,.2],[12.5,.45],[14,.2],[16.5,.18],[18.5,.6],[20,.75],[21.5,.65],[23,.5],[24.5,.55],[26,.3]],
  sweets:[[11,.1],[14,.18],[16,.2],[19,.4],[21,.55],[22.5,.5],[24,.35],[26,.2]],
  bar:[[15,.1],[17,.25],[19,.45],[21,.75],[22.5,.95],[24,1],[25,.8],[26,.4]],
  coffee:[[11,.45],[13,.4],[15,.35],[17,.3],[19,.35],[22,.2]],
  club:[[21,.3],[22,.65],[23,.95],[24,1],[25,.9],[26,.5]]};
const nightOf=c=>{const back=c.h<3?shift(c.y,c.m,c.d,-1):{y:c.y,m:c.m,d:c.d};return back};  // 1 AM belongs to last night
function harborNight(c){const n=nightOf(c),cr=crowdFor(n.y,n.m,n.d),dow=dowOf(n.y,n.m,n.d);
  return interp([[1,.55],[4,.72],[6,.86],[8,1],[10,1.12]],cr.score)*(dow===5||dow===6?1.42:dow===0?.85:1)}
// The Harbor holds about 12,000 people at once. There's no ticket, but when it nears its fire-code limit
// security holds people at the gates until others leave (Elemental's own number; CityWalk-sized districts
// don't publish theirs).
const HARBOR_CAP=12000;
function harborGuests(c,h){const hh=h==null?c.h:h;return Math.round(9000*harborNight(c)*interp(HARBOR_DAY,hh<3?hh+24:hh))}
const HARBOR_DAY=[[11,.12],[12.5,.3],[14,.22],[16.5,.25],[18,.6],[19.5,.95],[21,1],[22.5,.85],[24,.55],[25,.32],[26,.12],[27,.05]];
// Nothing at the Harbor opens before 11 AM. It closes at 1 AM on quieter nights (about half of them), 2 AM on
// busy nights and some random quiet ones, and 3 AM on about five big nights a year.
function harborLateNight(n){const dow=dowOf(n.y,n.m,n.d);if((n.m===12&&n.d===31)||(n.m===7&&n.d===4)||(n.m===10&&n.d===31))return true;
  if(dow===6&&n.m===5&&n.d>=23&&n.d<=29)return true;             // Saturday of Memorial Day weekend
  if(dow===6&&((n.m===8&&n.d>=30)||(n.m===9&&n.d<=5)))return true; // Saturday of Labor Day weekend
  return false}
function harborOpenOf(c){const n=nightOf(c),cl=closureFor(n.y,n.m,n.d);if(cl&&cl.all){if(cl.closed)return cl.harborFrom||11;if(cl.openAt!=null)return Math.max(11,cl.openAt)}return 11}
function harborCloseOf(c){const n=nightOf(c),cl=closureFor(n.y,n.m,n.d);if(cl&&cl.all){if(cl.closed&&!cl.harborFrom)return 11;if(cl.closeAt!=null)return cl.closeAt}if(harborLateNight(n))return 27;const hn=harborNight({y:n.y,m:n.m,d:n.d,h:20});
  return hn>=1.06||rnd("hclose|"+keyOf(n))<.28?26:25}
function harborHours(c){const n=nightOf(c),dow=dowOf(n.y,n.m,n.d),late=dow===5||dow===6,op=harborOpenOf(c),cl=harborCloseOf(c);
  return {open:op,close:cl,shops:[op,Math.min(cl,late?24:23)],luxury:[op,Math.min(cl,22)]}}
function venueClose(r,c){const n=nightOf(c),dow=dowOf(n.y,n.m,n.d),own=Array.isArray(r.close)?r.close[dow===5||dow===6?1:0]:(r.close==null?24:r.close);
  if(r.park!=="harbor")return own;const hc=harborCloseOf(c);
  if(r.curve==="club")return hc;                                       // Mainsail runs right up to closing
  if(r.curve==="bar"&&own>=25)return barLateNight(n)?hc:hc-.5;         // bars stop 30 minutes before the Harbor closes, except on big nights
  return Math.min(own,hc)}
// The 10 to 15 big nights a year when the bars stay open right until the Harbor closes
function barLateNight(n){if(harborLateNight(n))return true;const m=n.m,d=n.d,dow=dowOf(n.y,n.m,n.d);
  if((m===2&&d===14)||(m===3&&d===17)||(m===5&&d===5)||(m===7&&d===3)||(m===12&&d===30))return true;
  if(m===11&&dow===3&&d>=21&&d<=27)return true;                          // the night before Thanksgiving
  if(dow===0&&((m===5&&d>=24&&d<=30)||(m===9&&d>=1&&d<=6)))return true;   // Sundays of Memorial Day and Labor Day weekends
  return false}
// Shop busyness: 0 not busy, 1 a little busy, 2 busy, 3 packed
const SHOP_PULL={Luxury:.45,Elemental:1.2,Gifts:1,"Tech & Toys":1.1,Fashion:.8,"Beauty & Sweets":1.05};
function harborNow(c){const A=popAt(c);return A?A.P.series.harbor[A.s]||0:harborGuests(c)}
/* Park gift shops: people wandering the park browse them, and the big stores at the gates get the rush
   of people leaving at closing. Spread by size; the main park stores pull harder. */
function parkShopLoad(sh,c){
  if(sh.park==="celestial"){const H=celestialHours(c),n0=celestialNow(c),cap=sh.cap||1500,nz=.85+.3*smoothNoise("pshop|"+sh.id,dayIndex(c)*96+slotOf(c.h)),
      rush=c.h>=H.close-.75?1.8:c.h<H.open+1?.6:1,n=Math.min(cap,n0*.045*rush*nz),r=n/cap;   // people browse on the way in and out; closing brings the rush
    return {l:r<.15?0:r<.3?1:r<.5?2:3,n:Math.round(n),cap}}
  const P=POP_ON?popDay(dayIndex(c)):null,cap=sh.cap||100,park=RES.parks.find(p=>p.id===sh.park),hrs=hoursFor(park,c.y,c.m,c.d),s=slotOf(Math.floor(c.h*4)/4),nz=.85+.3*smoothNoise("pshop|"+sh.id,dayIndex(c)*96+slotOf(c.h));
  const pull=x=>x.sig?1.6:1,list=D.parkShops.filter(x=>x.park===sh.park),sum=list.reduce((a,x)=>a+(x.cap||100)*pull(x),0);
  let n;if(P){const walk=(sh.park==="lands"?P.series.walkL:P.series.walkB)[s]||0,inP=P.parkIn[sh.park],cs=slotOf(hrs.close);
    const exitN=sh.exit&&c.h>=hrs.close-.25&&c.h<hrs.close+.5?(inP[Math.min(95,cs-1)]||0)*.03*Math.max(.2,1-(c.h-hrs.close)/.6):0;
    const shp=(sh.park==="lands"?P.series.shopL:P.series.shopB)[s]||0,browse=shp+walk*.15+(inP[s]||0)*.002;   // the people the crowd model has shopping, plus a few wandering in
    n=Math.min(cap,(browse*cap*pull(sh)/sum+(sh.exit?exitN*cap/list.filter(x=>x.exit).reduce((a,x)=>a+x.cap,0):0))*nz)}
  else{const g=guests(park,c,c.h).now;n=Math.min(cap,g*.012*cap*pull(sh)/sum*nz)}
  const r=n/cap;return {l:r<.15?0:r<.3?1:r<.5?2:3,n:Math.round(n),cap}}
function shopLoad(sh,c){if(sh.park)return parkShopLoad(sh,c);const PA=popAt(c),P=PA&&PA.P,s=PA?PA.s:slotOf(c.h),cap=sh.cap||100,nz=.85+.3*smoothNoise("shop|"+sh.id,dayIndex(c)*96+slotOf(c.h));
  const pull=x=>(x.sig?1.45:1)*(SHOP_PULL[x.cat]||1);
  if(!P){const x=harborNow(c)/HARBOR_CAP*pull(sh)*nz/.62;return {l:x<.28?0:x<.55?1:x<.85?2:3,n:Math.round(Math.min(cap,cap*Math.min(1,x)*.92)),cap}}
  const sum=D.shops.filter(x=>!x.park).reduce((a,x)=>a+(x.cap||100)*pull(x),0),n=Math.min(cap,P.series.hShop[s]*cap*pull(sh)/sum*nz),r=n/cap;   // people shopping, spread by size and pull
  return {l:r<.15?0:r<.3?1:r<.5?2:3,n:Math.round(n),cap}}   // fire-code capacity is far above comfortable: half full is packed
function shopBusy(sh,c){return shopLoad(sh,c).l}
function venueOpen(r,h,c){const cl=c?venueClose(r,c):(Array.isArray(r.close)?r.close[0]:r.close==null?24:r.close);
  if(c&&r.park==="harbor"&&h>=3&&h<harborOpenOf(c))return false;return h<3?(cl>24&&h<cl-24):(h>=r.open&&h<Math.min(cl,24.01)||cl>24&&h>=r.open)}
/* Reservations-only nights: on the most popular nights the seated restaurants stop taking walk-ups from
   5 PM. It comes from how hungry the Harbor will be after the parks (crowd level, weekends, holidays)
   and how in-demand each restaurant is; The Captain's Table is the hardest table to get. */
// How the people eating and drinking at the Harbor spread out: bigger rooms and more popular places get more,
// and each kind of place has its own time of day (bars late, coffee early, steakhouses at dinner)
function harborW(r,h){return Math.pow(r.draw||r.seats,.75)*interp(HCURVE[r.curve||"dine"],h<3?h+24:h)*Math.pow(HPOP[r.id]||r.hot||1,1.6)*(r.lux?.5:1)}
const hwCache={};
/* Elemental Lands dining: the people the crowd model has eating in the park spread across its restaurants by size,
   fame (the four originals are the E-tickets of food) and time of day; snack stands also catch people wandering.
   Ice cream sells on hot days, hot chocolate on cold ones. */
const SNACK=[[8.5,.25],[10,.4],[11.5,.5],[13,.65],[14.5,.85],[16,1],[17.5,.85],[19,.7],[20.5,.6],[22,.35]];
function landsW(r,h,c,w){const cv=r.id==="maple-ridge"||r.curve==="brunch"?BRUNCH:r.curve==="snack"?SNACK:MEAL,hol=usHoliday(c.y,c.m,c.d),t=w?w.temp:75;
  return Math.pow(r.seats,.75)*interp(cv,h)*Math.pow(r.hot||1,2.2)*(r.holPull&&hol?r.holPull[hol]:1)*(r.cold?(t>=88?1.5:t>=80?1.2:t<60?.45:t<70?.75:1):1)*(r.warm?(t<55?1.6:t<65?1.25:t>=85?.7:1):1)*(w&&(w.rain>=1||w.lt)?(r.kind==="table"?1.5:r.kind==="snack"?.45:1.15):1)}
const lwCache={};
/* Celestial Park opens 30 minutes before sunrise and closes in the evening: 7 AM to 8 PM in winter (standard time),
   6 AM to 9 PM in daylight saving time. Free to walk in; holds about 7,000 people. */
function celestialHours(c){const h=hoursFor(RES.parks[0],c.y,c.m,c.d),H=h.dst?{open:6,close:21,dst:true}:{open:7,close:20,dst:false},cl=closureFor(c.y,c.m,c.d);
  if(cl&&cl.all){H.why=cl.why;if(cl.closed)H.close=H.open;else if(cl.closeAt!=null)H.close=Math.max(H.open,Math.min(H.close,cl.closeAt));else if(cl.openAt!=null)H.open=Math.max(H.open,cl.openAt)}
  return H}
const CEL_CAP=(D.celestialPark&&D.celestialPark.cap)||12000;
// The quietest days of the year (about a dozen): a slow weekday with the resort at its emptiest
function celQuiet(c){const cr=planOf(c.y,c.m,c.d),dw=dowOf(c.y,c.m,c.d);return dw>=1&&dw<=4&&!cr.hol&&cr.score<=3.05&&rnd("celq|"+keyOf(c))<.19}
// Busy days at Celestial Park: weekends, holidays, the Christmas weeks and the resort's packed days
function celBusy(c){const cr=planOf(c.y,c.m,c.d),dw=dowOf(c.y,c.m,c.d);return dw===0||dw===6||!!cr.hol||(c.m===12&&c.d>=20)||(c.m===1&&c.d<=2)||cr.score>=8}
// Each place keeps its own hours inside the park's: Eclipse 11 AM (11:30 on the quietest days), the Grill Market 9 AM
// (8 AM on about 70% of busy days), Comet with the park until 2 hours before close in winter and 1 hour in summer
function celVenueHours(r,c){const H=celestialHours(c);let o=r.open,cl=H.close;
  if(r.openQuiet&&celQuiet(c))o=r.openQuiet;
  if(r.openBusy&&celBusy(c)&&rnd("celb|"+r.id+"|"+keyOf(c))<.7)o=r.openBusy;
  if(r.closeEarly)cl=H.close-(H.dst?r.closeEarly[1]:r.closeEarly[0]);
  return {open:Math.max(o,H.open),close:cl}}
function celestialNow(c){const A=popAt(c);return A&&A.P.series.celestial?A.P.series.celestial[A.s]||0:0}
/* Planned closures (refurbishments, renovations). refurb: {from:"YYYY-MM-DD", reopen:"YYYY-MM-DD", what}
   Shown from about five months out; closed from the first day until the reopening day. */
function refurbOf(x,c){if(!x||!x.refurb)return null;const P=t=>{const [y,m,d]=t.split("-").map(Number);return dayIndex({y,m,d})},f=P(x.refurb.from),r=P(x.refurb.reopen),di=dayIndex(c);
  if(di>=f&&di<r)return Object.assign({now:true},x.refurb);if(di<f&&f-di<=150)return Object.assign({soon:true},x.refurb);return null}
function landsWeights(c,pk){pk=pk||"lands";const k=pk+c.key;if(lwCache[k])return lwCache[k];const di=dayIndex(c),park=RES.parks.find(p=>p.id===pk),hours=hoursFor(park,c.y,c.m,c.d),vs=D.dining.filter(r=>r.park===pk);
  const all=new Array(96).fill(0),snk=new Array(96).fill(0),brk=new Array(96).fill(0);
  for(let s=28;s<96;s++){const h=s/4,w=wxDay(di)[s];for(const r of vs){if(h<r.open||h>=closeOf(r,c,hours)||(refurbOf(r,c)||{}).now)continue;const x=landsW(r,h,c,w);all[s]+=x;if(r.kind==="snack")snk[s]+=x;if(r.id==="maple-ridge"||r.curve==="brunch")brk[s]+=x}}
  return lwCache[k]={all,snk,brk}}
// a day context for any date (the clock's hour doesn't matter; noon keeps "tonight" on the right night)
const dayCtx=(y,m,d,h)=>({y,m,d,h:h==null?12:h,dow:dowOf(y,m,d),key:y*10000+m*100+d});
// one night at the Harbor runs from 11 AM to 3 AM: slots 44 to 107, where 96 and up are after midnight
function harborWeights(c){const n=dayCtx(c.y,c.m,c.d),k=n.key;if(hwCache[k])return hwCache[k];const nx=shift(n.y,n.m,n.d,1),cx=dayCtx(nx.y,nx.m,nx.d,1),sum=new Array(108).fill(0),vs=D.dining.filter(r=>r.park==="harbor");
  for(let s=44;s<108;s++){const h=s/4;for(const r of vs)if(s<96?venueOpen(r,h,n):venueOpen(r,h-24,cx))sum[s]+=harborW(r,h)}return hwCache[k]={sum}}
/* A Harbor restaurant or bar over one whole night, as one queue from opening to 3 AM, so a line at 11:45 PM is
   still there at 12:15 AM. Runs off the people the crowd model has eating and drinking at the Harbor. */
function harborRun(r,n){const ck="hr|"+r.id+"|"+n.key;if(dineCache[ck])return dineCache[ck];
  const di=dayIndex(n),nx=shift(n.y,n.m,n.d,1),cx=dayCtx(nx.y,nx.m,nx.d,1),hol=usHoliday(n.y,n.m,n.d),wA=wxDay(di),wB=wxDay(di+1);
  const HP=POP_ON?popDay(di):null,HW=HP?harborWeights(n):null,perSlot=r.seats/(r.turn/15);
  let pull=r.util*(r.holPull&&hol?r.holPull[hol]:1);
  if(r.lux)pull*=hol?1.05:Math.min(.85,.42+.3*Math.max(0,harborNight(n)-.8));   // a huge luxury room: plenty look, far fewer pay
  const cap=r.maxWait?(hol?r.maxWait+5:r.maxWait):r.holCap&&hol?r.holCap[hol]:45,patience=r.holCap&&hol?40:20;
  const out=new Array(108).fill(null),occ=new Array(108).fill(0),hist=[],span=Math.max(1,Math.round(r.turn/15));let q=0;
  for(let S=44;S<108;S++){const h=S/4;
    if(!(S<96?venueOpen(r,h,n):venueOpen(r,h-24,cx))){q=0;hist.length=0;continue}
    const w=S<96?wA[S]:wB[S-96],nz=smoothNoise(r.id,di*96+S);
    const hPop=HP?Math.pow(Math.max(.2,HP.series.harbor[S]/Math.max(300,harborGuests(n,h))),.85)*1.3:1;   // more people at the Harbor, longer waits
    let arr=HW&&HW.sum[S]>0?HP.series.hEat[S]*harborW(r,h)/HW.sum[S]*15/r.turn*(1+.08*nz):perSlot*pull*harborNight(n)*interp(HCURVE[r.curve||"dine"],h)*hPop*(w&&w.rain>=1?1.1:1)*(1+.1*nz);
    const wait0=q/perSlot*15;arr*=Math.max(.3,1-Math.max(0,wait0-patience*.5)/patience);   // long lines turn people away
    q=Math.max(0,q+arr-perSlot);
    const rho=Math.min(1,(arr+Math.min(q,perSlot))/perSlot);hist.push(rho);if(hist.length>span)hist.shift();
    occ[S]=Math.round(r.seats*Math.min(1,hist.reduce((a,b)=>a+b,0)/span)*(q>0?1:.94));
    const seat=r.service==="counter"?0:rho<.8?0:10*Math.min(1,(rho-.8)/.2);   // a big room almost always has an open table
    out[S]=r.service==="host"&&(!r.lux||hol)&&rho>=.98&&q>perSlot*.5?-1:Math.min(cap,seat+q/perSlot*15)}   // -1: booked solid
  out.occ=occ;return dineCache[ck]=out}
// Busy meter for restaurants: full with a short wait is Busy; Packed is about 15+ minutes at a small place, 20+ at most
function dineLevel(r,c){const d=diningStatus(r,c);if(d.st==="closed")return null;const pp=dinePeople(r,c),ratio=pp.n/Math.max(1,pp.cap),w=d.wait||0;
  if(d.st==="full"||w>=(r.seats<150?15:20))return 3;if(w>0||ratio>=.95||d.st==="resv"&&ratio>=.85)return 2;return ratio>=.6?1:0}
function dinePeople(r,c){const d=dineDay(r,c),s=slotOf(c.h);return {n:d.occ?d.occ[s]||0:0,cap:r.seats}}
function resvOnly(r,c){const n=nightOf(c),dem=harborNight(c)*(r.hot||1),hol=crowdFor(n.y,n.m,n.d).hol;
  if(r.lux)return rnd("resv|"+r.id+"|"+keyOf(n))<(usHoliday(n.y,n.m,n.d)?.55:.02);
  const p=Math.max(0,Math.min(.95,(dem-1.1)*1.3+(hol?.15:0)));return rnd("resv|"+r.id+"|"+keyOf(n))<p}
const dineCache={};
function closeOf(r,c,hours){return r.ownHours?venueClose(r,c):r.close==null?hours.close:Math.min(r.close,hours.close)}
/* Celestial Park's places to eat run off the people in the park: dinner at Eclipse, coffee and ice cream by the fountain,
   and grillers buying at the Grill Market */
function celDineDay(r,c){const ck=r.id+"|"+c.key;if(dineCache[ck])return dineCache[ck];
  const P=POP_ON?popDay(dayIndex(c)):null,V=celVenueHours(r,c),perSlot=r.seats/(r.turn/15),out=[],occ=new Array(96).fill(0),span=Math.max(1,Math.round(r.turn/15)),hist=[];let q=0;
  for(let s=0;s<96;s++){const h=s/4;if(h<V.open||h>=V.close||!P){q=0;hist.length=0;out.push(null);continue}
    const S=P.series,eat=S.celEat[s]||0,all=S.celestial[s]||0,gr=S.celGrill[s]||0,lunch=h>=11&&h<14;
    // who goes where: dinner and lunch at Eclipse; pizza for families; the market for grillers (raw) and anyone wanting it cooked;
    // the café for the early crowd, lunch and an afternoon ice cream
    const want=r.role==="fine"?eat*.45:r.role==="pizza"?eat*.36+all*.003:r.role==="market"?gr*.07+eat*.16+all*.002:eat*.14+all*.004+(h<10?all*.07:0);
    let arr=want*15/r.turn;
    arr*=1+.08*smoothNoise(r.id,dayIndex(c)*96+s);q=Math.max(0,q+arr-perSlot);
    const rho=Math.min(1,(arr+Math.min(q,perSlot))/perSlot);hist.push(rho);if(hist.length>span)hist.shift();
    occ[s]=Math.round(r.seats*Math.min(1,hist.reduce((a,b)=>a+b,0)/span));out.push(Math.min(45,q/perSlot*15))}
  out.occ=occ;return dineCache[ck]=out}
function dineDay(r,c){ // a 15-minute queue simulation over the whole day, cached
  if(r.park==="celestial")return celDineDay(r,c);
  const ck=r.id+"|"+c.key;if(dineCache[ck])return dineCache[ck];
  if(r.park==="harbor"){const pv=shift(c.y,c.m,c.d,-1),A=harborRun(r,dayCtx(pv.y,pv.m,pv.d)),B=harborRun(r,dayCtx(c.y,c.m,c.d)),out=[],occ=new Array(96).fill(0);
    for(let s=0;s<96;s++){const v=s<12?A[96+s]:s>=44?B[s]:null;out.push(v);occ[s]=s<12?A.occ[96+s]:s>=44?B.occ[s]:0}   // after midnight is last night's run
    out.occ=occ;return dineCache[ck]=out}
  const harbor=r.park==="harbor",park=harbor?null:RES.parks.find(p=>p.id===r.park),hours=harbor?{close:24}:hoursFor(park,c.y,c.m,c.d),di=dayIndex(c),hol=usHoliday(c.y,c.m,c.d);
  const HP=harbor&&POP_ON?popDay(di):null,HW=HP?harborWeights(c):null,LP=!harbor&&POP_ON&&JAX?popDay(di):null,LW=LP?landsWeights(c,r.park):null,eatS=LP&&(r.park==="beta"?LP.series.eatB:LP.series.eatL),walkS=LP&&(r.park==="beta"?LP.series.walkB:LP.series.walkL);
  const perSlot=r.seats/(r.turn/15),curve=r.id==="maple-ridge"||r.curve==="brunch"?BRUNCH:MEAL;  // guests seated per 15 minutes
  const ref=harbor?9000:TUNING.parks[park.id].avg*(SOCAL?.95:.95*31000/(JAX&&park.id==='beta'?15000:33000));   // keeps restaurant waits where they were when attendance was retuned                                           // guests around at lunch on an average day
  let pull=r.util*(r.holPull&&hol?r.holPull[hol]:1);
  // a huge luxury room: plenty of people look, far fewer pay. Busy on holidays, otherwise rarely full
  if(r.lux)pull*=hol?1.05:Math.min(.85,.42+.3*Math.max(0,harborNight(c)-.8));
  const cap=r.maxWait?(hol?r.maxWait+5:r.maxWait):r.holCap&&hol?r.holCap[hol]:45,patience=r.holCap&&hol?40:20;    // minutes before most people walk away
  const out=[],occ=new Array(96).fill(0),hist=[],span=Math.max(1,Math.round(r.turn/15));let q=0;
  for(let s=0;s<96;s++){const h=s/4;
    if(harbor?!venueOpen(r,h,c):(h<r.open||h>=closeOf(r,c,hours)||(refurbOf(r,c)||{}).now)){q=0;hist.length=0;out.push(null);continue}
    const g=harbor?harborGuests(c,h):r.ownHours?Math.max(guests(park,c,h).now,ref*.3):guests(park,c,h).now,w=wxDay(di)[s];
    const hPop=harbor&&HP&&h>=11&&h<24?Math.pow(Math.max(.2,HP.series.harbor[s]/Math.max(300,harborGuests(c,h))),.85)*1.3:1;   // more people at the Harbor, longer waits
    let arr=HW&&h>=11&&s<96&&HW.sum[s]>0?HP.series.hEat[s]*harborW(r,h)/HW.sum[s]*15/r.turn*(1+.08*smoothNoise(r.id,di*96+s)):harbor?perSlot*pull*harborNight(c)*interp(HCURVE[r.curve||"dine"],h<3?h+24:h)*hPop*(w&&w.rain>=1?1.1:1)*(1+.1*smoothNoise(r.id,di*96+s)):perSlot*pull*Math.pow(g/ref,.75)*interp(curve,h)*(w&&w.rain>=1?1.12:1)*(1+.1*smoothNoise(r.id,di*96+s));
    if(LW&&LW.all[s]>0){const lw=landsW(r,h,c,w),brkf=(r.id==="maple-ridge"||r.curve==="brunch")&&LW.brk[s]>0&&h<11?LP.parkIn[r.park][s]*.05*Math.min(1,(11-h)/1.5)*lw/LW.brk[s]:0;   // breakfast and coffee before lunch
      arr=(eatS[s]*lw/LW.all[s]+brkf+(r.kind==="snack"&&LW.snk[s]>0?walkS[s]*.15*lw/LW.snk[s]:0))*15/r.turn*(1+.08*smoothNoise(r.id,di*96+s))}   // people the crowd model has eating right now
    const wait0=q/perSlot*15;arr*=Math.max(.3,1-Math.max(0,wait0-patience*.5)/patience); // long lines turn people away
    q=Math.max(0,q+arr-perSlot);
    const rho=Math.min(1,(arr+Math.min(q,perSlot))/perSlot);hist.push(rho);if(hist.length>span)hist.shift();
    occ[s]=Math.round(r.seats*Math.min(1,hist.reduce((a,b)=>a+b,0)/span)*(q>0?1:.94));   // people seated right now
    const lo=SOCAL?.5:LW?.72:.32,seat=r.service==="counter"?0:harbor||r.bigHall?(rho<.8?0:10*Math.min(1,(rho-.8)/.2)):rho<lo?0:4+8*Math.min(1,(rho-lo)/(1-lo));  // a huge hall almost always has an open table                       // hunting for an open table
    out.push(harbor&&r.service==="host"&&(!r.lux||hol)&&rho>=.98&&q>perSlot*.5?-1:Math.min(cap,seat+q/perSlot*15))}  // -1: booked solid
  out.occ=occ;return dineCache[ck]=out;
}
function diningStatus(r,c){
  if(r.park==="harbor"){const h=c.h,cl=venueClose(r,c),clTxt=cl>=24?cl-24:cl;
    if(!venueOpen(r,h,c))return {st:"closed",label:h>=3&&h<r.open?"Opens "+fmtShort(r.open):"Closed",close:clTxt};
    if(r.service==="host"&&resvOnly(r,c)&&(h>=17||h<3))return {st:"resv",label:"Reservations only",close:clTxt};
    const raw=dineDay(r,c)[slotOf(h)]||0;
    if(raw<0)return {st:"full",label:"Fully booked",close:clTxt};
    const wait=raw<5?0:Math.max(5,Math.round(raw/5)*5);
    return !wait?{st:"open",wait:0,label:r.service==="counter"?"No line":"Walk in",close:clTxt}:{st:"open",wait,label:r.service==="counter"?"min line":"min wait",close:clTxt}}
  if(r.park==="celestial"){const V=celVenueHours(r,c),o=V.open,cl=V.close,h=c.h,ctr=r.service==="counter";
    if(h<o)return {st:"closed",label:"Opens "+fmtShort(o),open:o,close:cl};if(h>=cl)return {st:"closed",label:"Closed",open:o,close:cl};
    const raw=dineDay(r,c)[slotOf(h)]||0,wait=raw<3?0:Math.max(5,Math.round(raw/5)*5);
    return !wait?{st:"open",wait:0,label:ctr?"No line":"Walk in",open:o,close:cl}:{st:"open",wait,label:ctr?"min line":"min wait",open:o,close:cl}}
  const park=RES.parks.find(p=>p.id===r.park),hours=hoursFor(park,c.y,c.m,c.d),close=closeOf(r,c,hours),h=c.h,ctr=r.service==="counter";
  if((refurbOf(r,c)||{}).now)return {st:"closed",label:"Closed for renovation",close,refurb:1};
  if(hours.closed||(hours.gap&&h>=hours.gap[0]&&h<hours.gap[1]))return {st:"closed",label:hours.closed?"Closed today":"Park closed",close,note:hours.why};
  if(h<r.open)return {st:"closed",label:"Opens "+fmtShort(r.open),close};
  if(h>=close)return {st:"closed",label:r.close?"Closed for today":"Closed",close};
  if(r.service==="host"&&r.resv&&h>=17&&resvOnly(r,c))return {st:"resv",label:"Reservations only",close};
  const raw=dineDay(r,c)[slotOf(h)]||0,wait=raw<3?0:Math.max(5,Math.round(raw/5)*5);
  return !wait?{st:"open",wait:0,label:ctr?"No line":"Walk in",close}:{st:"open",wait,label:ctr?"min line":"min wait",close};
}
const STAD=JAX&&typeof window!=="undefined"&&window.EA_STADIUM?window.EA_STADIUM:null,stadMap={};
if(STAD)STAD.events.forEach(e=>{const p=e.d.split("-").map(Number);e.key=p[0]*10000+p[1]*100+p[2];e.di=dayIndex({y:p[0],m:p[1],d:p[2]});(stadMap[e.key]=stadMap[e.key]||[]).push(e);
  if(e.type==="league"){const A=STAD.teams[e.a],B=STAD.teams[e.b];e.sport=e.title?"Flag football, soccer and kickball":STAD.sports[e.k];e.name=e.title||"Field Day "+e.sport;if(A&&B){e.sub=A.name+" vs. "+B.name;if(!e.desc)e.desc=A.name+" plays for "+A.of+", and "+B.name+" plays for "+B.of+"."+(e.k==="kickball"?" It’s kickball on grass, with no dirt and no infield, just bases and a lot of noise.":e.k==="soccer"?" Two fast halves, with music, stunts and crowd games every time play stops.":" No tackling, a lot of trick plays, and a party every time play stops.")}}});
// How many people fit tonight. A stage at one end loses the seats behind it but adds the floor; a stage in the middle keeps nearly every seat and adds the floor.
function stadiumCap(e){const L=STAD&&e&&e.layout&&STAD.layouts&&STAD.layouts[e.layout];return L?L.seats+L.floor:STAD?STAD.cap:0}
function stadiumDay(c){return (STAD&&stadMap[c.y*10000+c.m*100+c.d])||[]}
function stadiumOff(e){const o=fromIndex(e.di),cl=closureFor(o.y,o.m,o.d);if(!cl)return false;const h=hoursFor(RES.parks[0],o.y,o.m,o.d);return !!(h.closed||(h.early&&e.t+e.len>h.close)||(h.gap&&e.t<h.gap[1]&&e.t+e.len>h.gap[0]))}
function stadiumCrew(c){if(!STAD)return null;const k=c.y+"-"+String(c.m).padStart(2,"0")+"-"+String(c.d).padStart(2,"0");return STAD.blocks.find(b=>k>=b.a&&k<=b.b)||null}
function stadiumStatus(e,c){ // where an event stands at this moment
  if(stadiumOff(e))return {st:"off",label:"Postponed for weather"};const di=dayIndex(c),dd=e.di-di,mins=Math.round((dd*24+e.t-c.h)*60),g=e.gates||1.5;
  if(mins>g*60)return {st:"soon",mins};const past=c.h-e.t+(di-e.di)*24;if(past>=e.len)return {st:"done",label:"Finished"};
  const w=wxDay(di);let hold=false;if(!dd)for(let s=Math.max(0,slotOf(c.h)-1);s<=slotOf(c.h);s++)if(w[s]&&w[s].lt)hold=true;
  if(hold)return {st:"hold",label:"Weather delay",mins};return mins>0?{st:"gates",label:"Gates open",mins}:{st:"live",label:"On now",mins}}
function stadiumNow(c){const A=popAt(c);return A&&A.P.series.stadium?A.P.series.stadium[A.s]||0:0}
function hotelOccupancy(ht,c){ // tonight
  if(ht.closed)return null;
  const cr=crowdFor(c.y,c.m,c.d),dow=dowOf(c.y,c.m,c.d);
  // about 3.5 points busier than before, to match real Orlando resort hotels (Disney's run about 87% full, Universal's 95%+ in summer and sold out over New Year's)
  // Rooms are booked weeks ahead, so they follow the season and how much people are traveling more than this week's lines.
  const hs=JAX?interp(X_SCORE,crowdPlan(c.y,c.m,c.d).x*(1+cr.pulse.travel+cr.pulse.outlook+cr.pulse.parks*.3)):cr.score,trip=JAX?cr.trip:0;
  let o=interp(JAX?[[1,.71],[2,.77],[3,.82],[4,.855],[5,.885],[6,.905],[7,.93],[8,.965],[9,1],[10,1.05]]:[[1,.615],[3,.735],[5,.845],[7,.915],[8,.945],[9,.975],[10,1.01]],hs)+trip*.01+({Value:.02,Moderate:0,Deluxe:-.03}[ht.tier]||0)+(ht.occAdj||0);
  if(ht.id==="gearline"&&c.m>=6&&c.m<=8)o+=.05;                         // Elemental Explorers Camp season
  if(dow===5||dow===6)o+=.03;
  if(STAD)for(const e of stadiumDay(c))if(!stadiumOff(e)){const big=Math.min(1.1,e.att/STAD.cap);o+=ht.id==="espn"?.02+.07*big:big>.7?.012:0}   // event nights fill the Sports Resort first
  o=Math.min(1,Math.max(.4,o+(rnd("occ|"+ht.id+"|"+(c.y*10000+c.m*100+c.d))-.5)*.04));
  let pct=Math.round(o*100);if(pct>=99)pct=100;                          // 99% means a handful of held rooms: it's sold out
  return {pct,label:pct>=100?"Sold out":pct>=94?"Nearly full":pct>=85?"Busy":"Rooms available"};
}

/* ── 10 RIDE STATUS ───────────────────────────────────────────────────
   Checked in order: maintenance → closed hours → Horror Nights → all-day breakdown →
   delay → weather → open with a wait. */
function parkOf(r){return RES.parks.find(p=>p.id===r.park)}
/* Ride statuses only change on the 15-minute tick: rain that starts at 10:07 closes a ride at 10:15,
   and a ride whose hold ends at 10:58 reopens at 11:00. */
function opStatus(r,c){
  const park=parkOf(r),hours=hoursFor(park,c.y,c.m,c.d),h=Math.floor(c.h*4+1e-9)/4,di=dayIndex(c);
  const isEE=hours.ee&&r.ee&&r.area!=="fire",opensAt=isEE?hours.ee:hours.open;
  if((refurbOf(r,c)||{}).now)return {st:"closed",label:"Closed for refurbishment",note:"Back "+MON[Number(r.refurb.reopen.split("-")[1])-1]+" "+Number(r.refurb.reopen.split("-")[2])};
  if(notOpenYet(r,di))return {st:"closed",label:"Coming soon",note:"Opens "+MON[Number(r.openDate.split("-")[1])-1]+" "+Number(r.openDate.split("-")[2])};
  const mt=maintFor(r,di);
  if(mt)return {st:"maint",label:"Maintenance",note:"Back "+dayName(mt.back).split(",")[0],back:mt.back};
  if(hours.closed)return {st:"closed",label:"Closed",note:hours.why};
  if(hours.gap&&h>=hours.gap[0]&&h<hours.gap[1])return {st:"closed",label:"Park closed",note:hours.why};
  if(h>=hours.close)return {st:"closed",label:"Closed",note:hours.early?hours.why:"Opens tomorrow"};
  if(h<opensAt)return {st:"closed",label:"Closed",note:"Opens "+fmtShort(opensAt)};
  if(r.area==="fire"&&hours.horror&&h>=17)return {st:"closed",label:"Closed",note:"Horror Nights tonight"};
  const sv=severeFor(park,di);
  if(sv&&sv.id===r.id&&h>=sv.start){
    if(h<sv.closeAt)return {st:"delayed",label:"Delayed",since:sv.start,s:{name:"Technical issue",text:"Engineers are working on an issue with the ride system. Updates will post here as soon as there's more information."}};
    return {st:"down",label:"Closed for today",note:"Technical issue",since:sv.start,extra:sv.extra,di};
  }
  const dl=delaysFor(park,c,hours),now=dl.find(x=>x.id===r.id&&h>=x.start&&h<x.end);
  if(now)return {st:"delayed",label:"Delayed",since:now.start,s:now.s};
  const s=slotOf(h),wb=wxBlock(r,di,s,h);
  if(wb){let k=s;while(k>0&&wxBlock(r,di,k-1))k--;return {st:"weather",label:"Weather",since:Math.max(k/4,opensAt),why:wb}}
  return {st:"open",ee:h<hours.open&&isEE,_park:park,_hours:hours,_h:h,_di:di,_s:s,_dl:dl};
}
function statusOf(r,c){
  const o=opStatus(r,c);if(o.st!=="open")return o;
  const park=o._park,hours=o._hours,h=o._h,di=o._di,s=o._s,dl=o._dl;
  if(POP_ON&&r.rph){const Pd=popDay(di);if(Pd&&Pd.wait[r.id]){const v=Pd.wait[r.id][s];return {st:"open",ee:o.ee,wait:v==null?5:v,rph:Pd.rph[r.id]}}}
  const win=Math.floor(h*4)/4,w=wxDay(di)[s];
  const rec=dl.find(x=>x.id===r.id&&win>=x.end&&win<x.end+.75);
  const wxBack=(s>0&&wxBlock(r,di,s-1))||(s>1&&wxBlock(r,di,s-2));
  const down=downIds(park,c,win);
  const displaced=D.rides.some(x=>x.id!==r.id&&x.flagship&&x.park===r.park&&x.area===r.area&&down.has(x.id));
  const showOut=D.shows.some(sh=>sh.area===r.area&&sh.park===r.park&&showDay(sh,c).perf.some(p=>{const en=p.t+p.delay/60+sh.length/60;return win>=en&&win<en+.42}));
  return {st:"open",ee:o.ee,wait:waitAt(r,park,c,win,{storm:w.lt&&!r.outdoor,rainy:w.rain>=1,hot:w.temp>=92,reopen:rec?(win<rec.end+.25?1:2):(wxBack?2:0),displaced,showOut})};
}

/* ── 10 POPULATION (Jacksonville) ─────────────────────────────────────
   Every guest at the resort gets a day of their own. The model runs a few thousand guest parties (each one
   stands for a handful of real people) through the day in 5-minute steps:
     • who they are: young families, families with teens, thrill groups, couples, seniors, locals
     • where they sleep: one of the seven hotels (bus, water taxi or a walk to the parks), a drive in from home,
       or a local pass holder dropping by after work; some hotel guests aren't going to a park at all today
     • their plan: early entry or rope drop, lunch, a pool break at the hotel, a show, dinner, the fireworks,
       a night out at the Harbor, a lunch run into downtown DeLand, when their feet give out and they go home
     • the weather they actually get: rain sends people indoors and, late in the day, home; cold and heat
       change what they pick; a weather closure empties a line, a breakdown holds it
   Rides don't have "wait times" any more, they have lines: guests join a ride's line, and the ride loads them
   at its real hourly capacity (riders per hour). The posted wait is simply how long the line is divided by how
   fast the ride is loading it, posted on the 15-minute tick. Busy rides run closer to their theoretical
   capacity; a brand-new ride takes months to reach it. Everything is seeded per day, so a day plays out the
   same way every time you look at it, and live weather replaces the model's weather as it comes in. */
const POP_ON=JAX,POP_STEP=1/12,POP_T0=6,POP_T1=30,NSLOT=120;   // a day runs 6 AM to 6 AM: the night belongs to the day beforelet POP_WANDER=(D0.popTune&&D0.popTune.wander)||1.5;
const PROFILES=[
  // share, liking for thrill / family rides, shows, wait tolerance (min), hours in the park (average, spread),
  // hotel pool break, Harbor night, closing show, staying into the night. Real parks average 8 to 9 hours a visit (TheParkDB).
  {id:"family",  share:.38,thr:.45,fam:1.35,show:1.15,tol:60, stay:[8,2],    brk:.12,harbor:.04,fw:.72,night:.45,lunch:[11.5,13],  dinner:[17,18.5]},
  {id:"teens",   share:.15,thr:1.3, fam:.85, show:.55, tol:105,stay:[9.5,2],  brk:.03,harbor:.12,fw:.42,night:.2,lunch:[12,14],    dinner:[17.5,19.5]},
  {id:"thrill",  share:.13,thr:1.65,fam:.55, show:.35, tol:150,stay:[10,2.2], brk:.01,harbor:.2,fw:.32,night:.2,lunch:[12,14.5],  dinner:[18,20]},
  {id:"couple",  share:.17,thr:.95, fam:1,   show:1,   tol:80, stay:[8.75,2], brk:.06,harbor:.16,fw:.62,night:.2,lunch:[11.75,13.75],dinner:[17.5,19.5]},
  {id:"senior",  share:.07,thr:.25, fam:1.1, show:1.6, tol:40, stay:[6.5,1.8],brk:.12,harbor:.05,fw:.45,night:.15,lunch:[11.25,12.75],dinner:[16.75,18]},
  {id:"local",   share:.10,thr:1.05,fam:.95, show:.6,  tol:45, stay:[3.5,1.2],brk:0,  harbor:.08,fw:.3,night:.2, lunch:[12,14],    dinner:[17.5,19.5]}];
// Share of each kind of guest who rope drops the park opening
const ROPE={thrill:.35,teens:.25,couple:.2,family:.22,senior:.08,local:0};
// Chill zones: unofficial air-conditioned lounges themed to each land, with benches and a movie on a big screen
const OFFEVE={couple:2,senior:1.6,family:.8,teens:.4,thrill:.5,local:.3};
const ALT={family:1.2,senior:1.35,couple:1.1,teens:.85,thrill:.65,local:1};   // who does something other than ride when the lines are bad
const RAINEAT={family:1.25,senior:1.35,couple:1.1,teens:.75,thrill:.6,local:.9};   // who heads inside to eat when it rains
const CHILL={family:1.4,senior:1.6,couple:1,teens:.8,thrill:.5,local:.7};
// People per booked room: mostly families of four, some couples, some bigger groups
// (50% four, 15% three, 8% five, 17% two, 10% groups of 5 to 8) = about 3.8.
const PARTY_PER_ROOM=3.8,HOTEL_TO_PARK=.85;   // on a given day about 85% of resort hotel guests go to a park
// Balking: past about two hours most people walk away, almost nobody joins a 3-hour line. Brand-new rides are
// the exception. Returns the share still willing to join at this posted wait.
function balk(pw,center,spread){return 1/(1+Math.exp((pw-center)/spread))}
// Closing-show zones: which one people pick and how early they claim a spot
const FW_ZONES=[{id:"earth",draw:.56,early:[.4,.85]},{id:"water",draw:.30,early:[.25,.6]},{id:"fire",draw:.14,early:[.15,.45]}];
const HOTEL_TRIP={celestial:.15,azure:.3,lunar:.3,mariner:.25,ironworks:.35,stonegate:.25,espn:.4,gearline:.15};  // hours to reach a park
const popCache={};let popOrder=[];
function rideAppeal(r){return (r.pop&&r.pop.appeal)||1}
/* Rides with several identical theaters (Flyin' Through Europe has three): a theater can pause for a reset while the
   others keep running, which costs capacity but not the ride. On about a dozen of the emptiest days a year the crew
   runs one theater fewer (to save power on the very emptiest, and staff on the rest). */
const thCache={};
function theaterPlan(r,di){if(!r.theaters)return null;const ck=r.id+"|"+di;if(thCache[ck])return thCache[ck];
  const o=fromIndex(di),cr=crowdFor(o.y,o.m,o.d),dw=dowOf(o.y,o.m,o.d),hrs=hoursFor(parkOf(r),o.y,o.m,o.d),T=r.theaters;
  const two=dw>=1&&dw<=4&&!cr.hol&&cr.score<=3.05&&rnd("th2|"+r.id+"|"+di)<.15,base=two?T.n-1:T.n,R=rng("thtr|"+r.id+"|"+di),outs=[];
  const mean=T.perDay*(1+.35*(newMult(r,di)-1));let k=0,pp=1;const L=Math.exp(-mean);do{k++;pp*=R()}while(pp>L);k--;   // more often while it's new
  const op=hrs.ee&&r.ee?hrs.ee:hrs.open,span=Math.max(1,hrs.close-op-.5);
  for(let i=0;i<k&&!hrs.closed;i++){const a=Math.round((op+R()*span)*4)/4,len=Math.max(1,Math.round((T.est[0]+R()*(T.est[1]-T.est[0]))/15))/4,th=1+Math.floor(R()*base);outs.push({a,b:a+len,th,sc:T.scenarios[Math.floor(R()*T.scenarios.length)]})}
  return thCache[ck]={n:T.n,base,two,outs}}
function theatersAt(r,di,h){const p=theaterPlan(r,di);if(!p)return null;const q=Math.floor(h*4+1e-9)/4,down=p.outs.filter(x=>q>=x.a&&q<x.b),ths=new Set(down.map(x=>x.th));
  return {n:p.n,base:p.base,two:p.two,up:Math.max(0,p.base-ths.size),down}}
function rphNow(r,di,cr){   // riders per hour it can load today
  if(r.rphBand){const b=r.rphBand,u=rnd("rph|"+r.id+"|"+di);return Math.round(cr.score>=8&&rnd("rphb|"+r.id+"|"+di)<.45?b.min+(b.lo-b.min)*u:b.lo+(b.hi-b.lo)*u)}   // usually in its normal band; on the busiest days it can sag
  const th=r.rph?r.rph[0]:1200;let ops=r.rph?r.rph[1]:1000;
  if(r.rphRamp){const a=dayIndex(parseD(r.rphRamp.from)),b=dayIndex(parseD(r.rphRamp.until)),f=Math.max(0,Math.min(1,(di-a)/(b-a)));ops=ops+(r.rphRamp.to-ops)*f}
  const push=Math.max(0,Math.min(1,(cr.score-6)/4))*.55;            // on packed days crews push dispatch toward the limit
  let v=ops+(th*.97-ops)*push;const o=fromIndex(di);
  if(dowOf(o.y,o.m,o.d)===0)v*=.97;                                 // a slightly thinner crew on Sundays
  v*=.96+rnd("rph|"+r.id+"|"+di)*.08;
  return Math.min(th,v)}
function parseD(s){const p=s.split("-").map(Number);return {y:p[0],m:p[1],d:p[2]}}
function durOf(r){const m=String(r.duration||"4").match(/[\d.]+/);return Math.min(60,m?+m[0]:4)/60}
function rooms(h){const m=String(h.rooms||"0").replace(/,/g,"").match(/\d+/);return m?+m[0]:0}
/* Who comes in the gates. Demand is everyone who wants in; the park takes them up to its limit, and in holiday weeks the limit stretches. */
function parkDay(park,c){const p=TUNING.parks[park.id]||TUNING.parks.lands,cr=crowdFor(c.y,c.m,c.d),di=dayIndex(c),wd=weatherDay(di);
  const bump=D.rides.reduce((a,r)=>{const g=r.park===park.id&&r.flagship?ageDays(r,di):null;return g!=null&&g>=0?a+.04*Math.exp(-g/240):a},0);   // a new headliner sells a few more tickets for a while
  const curve=interp(POP_ON?TUNING.attendancePop:TUNING.attendanceByScore,cr.score)+(cr.x>1.66?(cr.x-1.66)*1.15:0);   // demand keeps climbing past a 10
  const stretch=JAX?Math.max(0,Math.min(1,((cr.trip||0)-.5)/.35)):0,limit=JAX?Math.round((p.full+(p.holiday-p.full)*stretch)/500)*500:p.cap;   // only the big holiday weeks stretch
  const demand=Math.round(p.avg*curve*wd.f*(1+bump)/500)*500,day=Math.min(limit,demand);
  return {demand,day,limit,full:p.full||p.cap,over:Math.max(0,demand-limit),limited:demand>limit,holiday:JAX&&limit>p.full&&day>p.full}}
function guestsDay(park,c){return parkDay(park,c).day}

function popDay(di){
  if(!POP_ON)return null;
  const live=liveActive(di),o=fromIndex(di),cr=crowdFor(o.y,o.m,o.d),ck=di+"|"+(live?LIVE.version:"s")+(cr.x?"|"+cr.x.toFixed(4):"");
  if(popCache[di]&&popCache[di].ck===ck)return popCache[di];
  const c0={y:o.y,m:o.m,d:o.d,dow:dowOf(o.y,o.m,o.d),key:keyOf(o),h:0},R=rng("pop|"+di);
  const seToday=STAD?stadiumDay(c0).find(e=>!stadiumOff(e)):null,seIn=p=>seToday?Math.round(seToday.att*(p.id==="lands"?.02:.006)):0;   // some out-of-town fans make a day of it and buy a park ticket too
  const wx=wxDay(di),parks=RES.parks,P={};parks.forEach(p=>{const hours=hoursFor(p,o.y,o.m,o.d);const g=parkDay(p,c0);P[p.id]={p,hours,day:hours.closed?0:Math.min(g.limit,seIn(p)+Math.round(g.day*(hours.closure==='hurricane'?(hours.early?.6:.7):1)))}});   // a hurricane day keeps a lot of people away; a closed day keeps everyone at the hotels
  // on a packed day people come expecting long lines: they put up with more and give up on rides less
  const EXPECT=Math.max(.9,Math.min(1.35,1+.07*(cr.score-5))),ALTDAY=Math.max(.75,Math.min(1.15,1-.06*(cr.score-5)));
  const NYE=o.m===12&&o.d===31;
  const CH=D.celestialPark&&JAX?celestialHours(c0):null;   // Celestial Park's hours today
  const rides=D.rides.filter(r=>P[r.park]),NR=rides.length,rideIdx={};rides.forEach((r,i)=>rideIdx[r.id]=i);
  // what each ride is doing, slot by slot (same rules the app shows: hours, early entry, breakdowns, weather)
  const op=rides.map(r=>{const a=new Array(96);for(let s=0;s<96;s++){const st=opStatus(r,Object.assign({},c0,{h:s/4}));a[s]=st.st==="open"?(st.ee?2:1):st.st==="delayed"?-1:st.st==="weather"?-2:0}return a});
  const THR=rides.map(r=>r.theaters?r:null),rph=rides.map(r=>rphNow(r,di,cr)),dur=rides.map(durOf),appeal=rides.map(rideAppeal);
  // When a ride is down for a while, people come back for it: a rush right when it reopens (bigger if it was
  // down most of the morning) and extra interest for the rest of the day.
  const cu=rides.map((r,i)=>{const o=new Float64Array(96).fill(1);let run=0,from=-1;
    for(let k=0;k<96;k++){const st=op[i][k];if(st<0){if(!run)from=k;run++;continue}
      if(run>=2&&st>0){const L=run/4,B=Math.min(1.5,.25+L*.5)*(k/4<13?1.35:1),fast=k/4<13?1:1.4;
        for(let j=k;j<96;j++){const dt=(j-k)/4;o[j]+=B*Math.exp(-dt/fast)+.18*B}}
      run=0}
    return o});
  const isNew=rides.map(r=>{const g=ageDays(r,di);return g!=null&&g>=0&&g<120}),balkC=rides.map((r,i)=>isNew[i]?Math.max(175,(r.worth||[118])[0]):(r.worth||[118])[0]),balkS=rides.map((r,i)=>isNew[i]?16:(r.worth||[0,12])[1]);   // how long a line each ride is worth to most people
  const dusk=P.lands?sunsetOf(P.lands.hours)+.25:19;
  // shows and the fireworks
  const shows=[];D.shows.filter(sh=>P[sh.park]).forEach(sh=>{const sd=showDay(sh,Object.assign({},c0,{h:99}));if(sd.dark)return;
    sd.perf.forEach(p=>shows.push({sh,park:sh.park,area:sh.area,start:p.t+p.delay/60,doors:p.t+p.delay/60-(sh.doors||15)/60,len:sh.length/60,seats:sh.seats,taken:0,want:0,fill:null,nightly:!!sh.nightly,key:sh.id+"|"+p.t}));
    (sd.canceled||[]).forEach(p=>{if(sh.nightly)shows.push({sh,park:sh.park,canceled:true,start:p.t,key:sh.id+"|"+p.t})})});
  const PAR={};eventsRaw(o).forEach(p=>{if(!p.cancel)(PAR[p.e.park]=PAR[p.e.park]||[]).push({s:p.t+p.delay/60,e:p.t+p.delay/60+p.len,draw:p.e.draw,cap:p.e.holds||1e9,n:0,party:p.e.kind==="party"})});   // parades and street parties today
  const MT={};parks.forEach(p=>{const L=(D.meets||[]).filter(m=>m.park===p.id).map(m=>[m,meetDay(m,c0).sets]);MT[p.id]=Array.from({length:120},(_,s)=>L.reduce((a,q)=>a+(q[1].some(x=>s/4>=x[0]&&s/4<x[1])?meetHolds(q[0],c0,s/4):0),0))});   // how many people the lines for characters hold, slot by slot
  const fw=shows.find(x=>x.nightly&&!x.canceled),fwCancel=shows.find(x=>x.nightly&&x.canceled);
  // how many people
  const SE=seToday;
  const hotels=(D.hotels||[]).filter(h=>!h.closed),hotelPeople=hotels.map(h=>{const oc=hotelOccupancy(h,c0);return oc?rooms(h)*oc.pct/100*PARTY_PER_ROOM:0});
  const hotelTotal=hotelPeople.reduce((a,b)=>a+b,0),parkTotal=parks.reduce((a,p)=>a+P[p.id].day,0);
  const W=Math.max(8,Math.round((parkTotal+hotelTotal*.25)/5000));     // real people per modeled party
  // Launch Zone: timed sessions; people book the first session with room in the next 90 minutes, or skip it
  const lz=D.harbor&&D.harbor.launchZone,lzOcc=new Float64Array(56),lzCap=lz?lz.cap/W:0;
  const lzLen=st=>{const hol=usHoliday(o.y,o.m,o.d)||cr.score>=8;return c0.dow>=1&&c0.dow<=4&&!hol&&st<16?2:1.5};
  const lzBook=(a,t)=>{let st=Math.ceil(t*2-1e-9)/2;for(;st<=t+1.5&&st<lz.close;st+=.5){const len=Math.min(lzLen(st),lz.close-st);if(len<.75)break;let ok=true;
      for(let h=st;h<st+len-1e-9;h+=.5)if(lzOcc[Math.round(h*2)]+1>lzCap){ok=false;break}
      if(ok){for(let h=st;h<st+len-1e-9;h+=.5)lzOcc[Math.round(h*2)]++;a.lzS=st;a.lzE=st+len;return true}}return false};
  // Vallée Reserve: luxury golf and a Topgolf-style range, mostly locals and the richest resort guests
  const RV=(D.districts||[]).find(d=>d.id==="vallee"),rvCap=RV&&RV.cap?RV.cap/W:0,ssT=P.lands?sunsetOf(P.lands.hours):19;
  const SHUT=t=>resortShutAt(c0,t),rvOpen=t=>RV&&!SHUT(t)&&((t>=RV.course.open&&t<ssT-.5)||(t>=RV.range.open&&t<RV.range.close));
  let hc=0,rc=0;const turned=new Array(96).fill(0);
  const A=[],pick=(arr,f)=>{let t=0;arr.forEach(x=>t+=f(x));let u=R()*t;for(const x of arr){u-=f(x);if(u<=0)return x}return arr[arr.length-1]};
  const hotelShare=Math.max(.2,Math.min(.7,hotelTotal*HOTEL_TO_PARK/Math.max(1,parkTotal)));
  const rainyDay=wx.slice(36,76).filter(w=>w.rain>=2||w.lt).length,coldDay=Math.max(...wx.slice(40,72).map(w=>w.temp))<62;
  const mk=(tk)=>{const pr=pick(PROFILES,x=>x.share),a={pi:PROFILES.indexOf(pr),tk,loc:"away",act:"",until:0,rides:new Uint8Array(NR),area:null,seen:{},ate:0};
    const local=pr.id==="local";
    if(!local&&R()<hotelShare/(1-PROFILES[5].share)){const hi=hotels.indexOf(pick(hotels,(h,)=>hotelPeople[hotels.indexOf(h)]*(h.id==="gearline"&&tk==="beta"?3:1)));a.hotel=hi;a.trip=HOTEL_TRIP[hotels[hi].id]||.33;if(hotels[hi].gate&&tk==="lands")a.gate=hotels[hi].gate}
    else a.trip=.4;                                                      // parking lot and tram
    const ph=P[tk]&&P[tk].hours;
    // Rope drop: most people who come for the opening line up 30 to 60 minutes early, a few an hour or two early,
    // and only a small share walk up right at opening (TouringPlans' advice and what you see at real parks)
    const early=()=>{const u=R();return u<.03?1.5+R()*.5:u<.15?1+R()*.5:u<.7?.5+R()*.5:R()*.5};
    if(ph){if(a.hotel!=null&&ph.ee&&R()<.45){a.ee=true;a.arr=R()<.8?ph.ee-early()-a.trip:ph.ee+R()*.6-a.trip}   // most early-entry guests rope drop it
      else if(local)a.arr=Math.max(ph.open,12+R()*6.5);
      else{const u=R(),rd=ROPE[pr.id]||.2;a.arr=u<rd?ph.open-early()-a.trip:u<rd+.5*(1-rd)?ph.open+.2+R()*2:ph.open+2+R()*3.5}
      const g=(R()+R()+R()-1.5)*2;                                         // roughly bell-shaped
      a.leave=Math.min(ph.close,a.arr+Math.max(local?1.5:2.5,pr.stay[0]+g*pr.stay[1])+(a.arr<ph.open-.1?1.25:0));   // rope droppers came for a full day
      if(a.ee&&R()<.3)a.leave-=1*R();                                   // some early risers fade earlier
      // a lot of people make a full day of it: about half of families with kids are still there at night
      if(!local&&R()<(NYE?Math.min(.8,pr.night*1.9):pr.night)*(tk==="beta"&&!NYE?.5:1))a.leave=Math.max(a.leave,ph.close-.25-R()*R()*2.5);   // BETA has no closing show to stay for
      if(rainyDay>12&&R()<.25)a.leave-=1.5;if(coldDay&&R()<.2)a.leave-=1;
      a.lunch=pr.lunch[0]-1+R()*(pr.lunch[1]-pr.lunch[0]+1.25);a.dinner=pr.dinner[0]+R()*(pr.dinner[1]-pr.dinner[0]);
      if(a.hotel!=null&&R()<pr.brk*(wx[56]&&wx[56].temp>=88?1.3:1)*(tk!=="beta"?1:hotels[a.hotel].id==="gearline"?1.2:.25)){a.brk=13+R()*2;a.brkLen=1.75+R()*1.25}   // a few go back to rest mid-day; BETA is a 20-minute bus from most hotels, so mostly Gearline guests
      a.fw=fw&&tk==="lands"&&R()<pr.fw*(a.leave>=fw.start-1.5?1:a.leave>=fw.start-3.5?.75:.4);   // the closing show keeps a lot of people later than they planned
      if(a.fw){a.leave=Math.max(a.leave,fw.start);const z=pick(FW_ZONES,x=>x.draw);a.fwZ=FW_ZONES.indexOf(z);a.fwEarly=z.early[0]+R()*(z.early[1]-z.early[0])}
      a.offLunch=a.hotel==null&&!local&&R()<.05;                          // a drive into downtown DeLand for lunch
      a.hop=!local&&R()<.09;
      a.harbor=R()<pr.harbor;a.tol=pr.tol*(.75+R()*.5)*EXPECT}
    a.rich=a.hotel!=null?R()<(hotels[a.hotel].tier==="Deluxe"?.42:.08):R()<.06;
    return a};
  parks.forEach(p=>{const n=Math.round(P[p.id].day/W);for(let i=0;i<n;i++)A.push(mk(p.id))});
  // hotel guests with no park today: pool days, DeLand, the Harbor
  const restN=Math.round(Math.max(0,hotelTotal-hotelShare*parkTotal*.95)/W);
  const RCL=closureFor(o.y,o.m,o.d),stormDay=!!(RCL&&RCL.kind==="hurricane");   // a hurricane day: nobody heads out to DeLand or the Harbor from the hotels
  for(let i=0;i<restN;i++){const a=mk("none");a.hotel=a.hotel==null?Math.floor(R()*hotels.length):a.hotel;a.arr=8.5+R()*2;a.harbor=R()<.3;if(CH&&R()<(hotels[a.hotel].id==="celestial"?.35:.1)){a.sunset=1;a.celT=ssT-1+R()*.6;a.harbor=a.harbor&&R()<.4}a.off=R()<.3?10.5+R()*4:null;a.leave=a.harbor?17.5+R()*2.5:22;if(stormDay){a.off=null;a.harbor=false;a.sunset=0;a.hDay=1}A.push(a)}
  // locals and visitors who only come for the Harbor
  const harborLocals=Math.round(harborGuests(Object.assign({},c0,{h:21}),21)*.3/W);
  // Fri/Sat the Harbor goes crazy from about 9:30 to 11 PM; other nights it peaks a little earlier
  const wkndNight=c0.dow===5||c0.dow===6,LATEN=harborLateNight({y:o.y,m:o.m,d:o.d});   // New Year's Eve, the Fourth and the other 3 AM nights: the party is the point
  for(let i=0;i<harborLocals*(wkndNight?1.25:1);i++){const a=mk("harbor");a.hotel=null;const u=R();
    if(LATEN){a.arr=u<.1?11+R()*6:u<.25?17+R()*3:20.25+R()*3.25;a.party=u>=.25&&R()<.75}
    else if(wkndNight){a.arr=u<.1?11+R()*6:u<.28?17+R()*3:20.25+R()*2;a.party=u>=.28&&R()<.6}
    else{a.arr=u<.2?11+R()*6:u<.65?17+R()*3:20+R()*2;a.party=u>=.65&&R()<.4}
    a.stay=a.party?2.5+R()*(LATEN?3.5:2.5):1.5+R()*2;A.push(a)}
  // day-trippers: people driving in from Orlando or stopping on a road trip, just for the Harbor. They park, eat, look around and leave
  // when the parks limit entry, some of the people who didn't get a ticket spend the day at the Harbor or Celestial Park instead (most just pick another day)
  const spill=parks.reduce((a,p)=>a+(P[p.id].hours.closed?0:parkDay(p,c0).over),0);
  const trippers=Math.round((6500*harborNight(c0)*(c0.dow===0||c0.dow===6?1.35:c0.dow===5?1.15:1)+spill*.35)/W);
  for(let i=0;i<trippers;i++){const a=mk("harbor");a.hotel=null;const u=R();a.arr=u<.55?11+R()*4:u<.95?15+R()*2.5:17.5+R()*1.5;a.stay=1.5+R()*1.25;a.trip=0;A.push(a)}   // mostly lunch and an early dinner, gone before the night crowd
  if(CH){const dw=c0.dow,hol=usHoliday(o.y,o.m,o.d),xmas=(o.m===12&&o.d>=20)||(o.m===1&&o.d<=2);
    const n=Math.round(2600*([1.6,.9,.85,.8,.95,1.3,1.8][dw])*(hol?3.8:xmas?1.4:1)*(wx[72]&&wx[72].rain>=2?.55:1)/W+spill*.12/W);   // locals mostly; a typical Wednesday night is quiet
    for(let i=0;i<n;i++){const a=mk("celestial");a.hotel=null;a.local=R()<.8;const u=R();
      // early walkers and joggers; a midday picnic and lunch crowd; then most come for sunset, and the rest grill and stroll into the evening
      if(u<.12){a.arr=CH.open+R()*2.5;a.stay=.6+R()*.9}else if(u<.38){a.arr=10.5+R()*4.5;a.stay=1.25+R()*1.75}
      else if(u<.72){a.arr=Math.min(CH.close-.75,ssT-1.3+R()*1.4);a.stay=1.25+R()*1.25}else{a.arr=16+R()*Math.max(.5,CH.close-17.25);a.stay=1.25+R()*1.5}
      a.trip=0;A.push(a)}}
  if(RV){const busy=(c0.dow===0||c0.dow===5||c0.dow===6?1.3:1)*(usHoliday(o.y,o.m,o.d)?1.2:1),golfers=Math.round(RV.course.golfers*busy/W),range=Math.round(RV.range.daily*busy/W);
    for(let i=0;i<golfers;i++){const a=mk("reserve");a.hotel=R()<.25?Math.floor(R()*hotels.length):null;a.arr=7+R()*Math.max(1,ssT-12);a.stay=4+R()*1.2;a.golf=1;A.push(a)}
    for(let i=0;i<range;i++){const a=mk("reserve");a.hotel=R()<.3?Math.floor(R()*hotels.length):null;const u=R();a.arr=u<.25?10+R()*6:u<.85?16.5+R()*4.5:21+R()*1.8;a.stay=1.75+R()*1.5;A.push(a)}}
  // ESPN Stadium. The parks and hotels stay full: most guests never go near it. Who does go: a lot of Sports Resort guests (30% off),
  // some from the other hotels, and above all people on their last full day, who often skip the park that day, or stop by after checking out on the way home.
  // Everyone else drives in for it.
  let stFromHotels=0,stLastDay=0,stCheckout=0;
  if(SE){const g=SE.gates||1.5,end=SE.t+SE.len,big=Math.min(1,SE.att/STAD.cap),ei=hotels.findIndex(h=>h.id==="espn"),cap=Math.round(SE.att/W),R2=rng("stay|"+di),guestDay=/^guest-field-day/.test(SE.id);   // Guest Field Day is for hotel guests, so nearly everyone there is one
   
    const goHome=()=>end+.04+R()*(.2+.45*big);
    // a stay is about 5 days: 1 in 5 guests arrived today, 1 in 5 is on the last full day
    const pool=A.filter(a=>a.hotel!=null&&!a.golf&&!a.sunset);pool.forEach(a=>{const u=R2();a.stay5=u<.2?"first":u<.4?"last":"mid";a.stKey=Math.pow(R2(),1/(a.stay5==="last"?3.2:a.stay5==="first"?1.3:1))});
    const take=(arr,n)=>{arr.sort((x,y)=>y.stKey-x.stKey);const k=Math.max(0,Math.min(arr.length,n));for(let i=0;i<k;i++){const x=arr[i];x.st=1;x.stT=SE.t-g*Math.pow(R(),1.25)*.95-.1;x.stEnd=R()<.07?end-.5*R():goHome();
        if(x.stay5==="last"){stLastDay+=W;if(P[x.tk]&&R2()<(SE.t<15?.7:.55)){x.tk="none";x.arr=8.5+R2()*2;x.leave=22;x.ee=false;x.brk=null;x.fw=false;x.off=null;x.harbor=false}}}return k};   // the last day is stadium day: sleep in, pool, then the event
    const e1=pool.filter(a=>a.hotel===ei),e2=pool.filter(a=>a.hotel!==ei),others=hotelTotal-(hotelPeople[ei]||0);
    let n=take(e1,Math.min(guestDay?Math.round(cap*.32):Math.round(hotelPeople[ei]/W*(.30+.22*big)),Math.round(cap*(SE.free?.7:.4))));
    n+=take(e2,Math.min(guestDay?Math.round(cap*.46):Math.round(others/W*(.012+.05*big)),Math.round(cap*(SE.free?.6:.3))));
    stFromHotels=n*W;
    // checked out this morning, bags in the car, one last thing before the drive home
    if(SE.t>=10&&SE.t<=20){const m=Math.min(Math.round(hotelTotal/5/W*(.03+.09*big)*(SE.t<=17.5?1.3:1)),Math.round(cap*.1));
      for(let i=0;i<m&&n<cap;i++,n++){const a=mk("none");if(a.hotel==null)a.hotel=Math.floor(R2()*hotels.length);a.out=1;a.arr=8+R2()*2;a.harbor=false;a.off=null;a.leave=22;a.st=1;a.stT=SE.t-g*Math.pow(R2(),1.25)*.95-.1;a.stEnd=end+.04+R2()*(.2+.45*big);stCheckout+=W;A.push(a)}}
    for(let i=n;i<cap;i++){const a=mk("stadium");a.hotel=null;a.trip=0;a.arr=SE.t-g*Math.pow(R(),1.1)+(R()<.08?.35:0);a.stEnd=(R()<.09?end-.6*R():end)+.04+R()*(.2+.5*big);a.post=R()<.09;A.push(a)}}
  // ride lines
  const Q=rides.map(()=>[]),carry=new Float64Array(NR),wait=rides.map(()=>new Array(96).fill(null)),served=new Float64Array(NR),down=new Int16Array(NR),upFor=new Int16Array(NR);
  const where={},WK=["lands","beta","harbor","hotel","pool","transit","offsite","queue","ride","show","parade","meet","eat","walk","fireworks","launch","reserve","hEat","hShop","ropedrop","chill","eatL","eatB","walkL","walkB","pshop","shopL","shopB","celestial","celEat","celGrill","stadium"];
  const series={};WK.forEach(k=>series[k]=new Array(NSLOT).fill(0));const parkIn={lands:new Array(NSLOT).fill(0),beta:new Array(NSLOT).fill(0)};
  const posted=new Float64Array(NR),zoneS=[0,1,2].map(()=>new Array(NSLOT).fill(0));
  const areaOf=r=>r.area,profRide=PROFILES.map(pr=>rides.map(r=>Math.pow((pr.thr*(r.thr||2)+pr.fam*(r.fam||3))/5,1.6)));
  const ridesBy={};parks.forEach(p=>ridesBy[p.id]=rides.map((r,i)=>r.park===p.id?i:-1).filter(i=>i>=0));
  const DIN={family:.18,teens:.2,thrill:.16,couple:.25,senior:.12,local:.08};
  const exitPark=(a,t)=>{a.loc="transit";a.until=t+a.trip+.05;a.left=1;
    if(a.harbor&&t<23){if(t<21&&a.hotel!=null&&R()<.65){a.next="hotel";a.harborLater=t+a.trip+.75+R()*1;return}   // back to the room to change first, then out for the night
      a.next=a.rich&&R()<.55&&rvOpen(t+.5)?"reserve":"harbor";return}
    if(CH&&t>=16.5&&t<CH.close-1&&R()<(a.hotel!=null&&hotels[a.hotel].id==="celestial"?.3:.035)){a.next="celestial";return}   // an evening walk in Celestial Park on the way back
    if(t>=16.5&&t<19.75&&R()<DIN[PROFILES[a.pi].id]){a.next="harbor";a.wantEat=1;a.harborTil=t+a.trip+1+R()*.6;return}   // dinner at the Harbor on the way out
    a.next=a.hotel!=null?"hotel":"gone"};
  // the Harbor holds people at the gate when it's full; the ones with money head to Vallée Reserve instead
  const enterHarbor=(a,t,stay)=>{if(t>=HCL-.25||t<HOP){a.loc="transit";a.until=t+.3;a.next=a.hotel!=null?"hotel":"gone";return}   // closing up: nobody new gets in
    if((hc+1)*W>HARBOR_CAP){turned[Math.min(95,Math.floor(t*4))]+=W;
      if(a.rich&&rvOpen(t)&&(rc+1)<=rvCap){a.loc="reserve";rc++;a.leaveR=t+1.5+R()*1.5;a.until=t;return}
      a.loc="transit";a.until=t+.3;a.next=a.hotel!=null?"hotel":"gone";return}
    hc++;a.loc="harbor";a.until=t;a.leaveH=stay};
  // Celestial Park: walk, picnic, grill, or dinner at Eclipse; then home or back to the hotel
  const enterCel=(a,t,stay)=>{if(!CH||t<CH.open||t>=CH.close-.25){a.loc="transit";a.until=t+.3;a.next=a.hotel!=null?"hotel":"gone";return}
    a.loc="celestial";const u=R();a.act=t>=16.5&&u<(a.local?.3:.05)?"grill":(t>=17||(t>=11&&t<14))&&u<(a.local?.38:a.sunset?.32:.28)?"eat":"walk";a.until=Math.min(CH.close,t+(a.act==="grill"?2.5+R()*1:stay))};
  const enterReserve=(a,t,stay)=>{if(!rvOpen(t)||(rc+1)>rvCap){a.loc="transit";a.until=t+.3;a.next=a.hotel!=null?"hotel":"gone";return}rc++;a.loc="reserve";a.until=t;a.leaveR=stay};
  const wxN=wxDay(di+1),HCL=harborCloseOf({y:o.y,m:o.m,d:o.d,h:12}),HOP=harborOpenOf({y:o.y,m:o.m,d:o.d,h:12});   // tomorrow's weather for after midnight; when the Harbor closes tonight
  for(let t=POP_T0;t<POP_T1-1e-9;t+=POP_STEP){
    const S=Math.floor(t*4+1e-9),s=Math.min(95,S),w=S<96?(wx[S]||wx[95]):(wxN[S-96]||wx[95]),raining=w.rain>=1||w.lt,tick=Math.abs(t*4-Math.round(t*4))<1e-6;
    // 1) rides load their lines
    for(let i=0;i<NR;i++){const st=s<96?op[i][s]:0,q=Q[i];
      const pc=P[rides[i].park].hours.close,drain=st===0&&q.length&&t>=pc-.01&&t<pc+2;   // park closed: the line is closed off, but everyone already in it still rides
      if(!drain&&(st===-2||st===0)){if(q.length){q.forEach(a=>{a.act="";a.until=t});q.length=0}down[i]=0;upFor[i]=0;continue}   // a weather closure empties the line
      if(st===-1){down[i]++;if(down[i]>2)for(let k=q.length-1;k>=0;k--)if(R()<.08){const a=q[k];a.act="";a.until=t;q.splice(k,1)}continue}  // breakdown: the line holds, some give up
      if(s>0&&op[i][s-1]<0&&tick){const pk=rides[i].park;for(const a of A)if(a.want&&a.want[i]&&a.loc===pk&&a.act==="walk"&&R()<.7)a.until=t}   // the app says it's back up: people who wanted it head over now
      const warm=upFor[i]<6?.85:1;upFor[i]++;down[i]=0;
      const cf=THR[i]?theatersAt(THR[i],di,t).up/THR[i].theaters.n:1;carry[i]+=rph[i]*cf*POP_STEP*warm/W;let n=Math.floor(carry[i]);carry[i]-=n;
      if(n>q.length){carry[i]=0;n=q.length}
      for(let k=0;k<n;k++){const a=q.shift();a.act="ride";a.until=t+dur[i]+.05+R()*.05;a.rides[i]++;served[i]++;if(a.want)a.want[i]=0}}
    // posted waits on the 15-minute tick
    if(tick)for(let i=0;i<NR;i++){const st=op[i][s];if(st>0){const cfw=THR[i]?(x=>THR[i]&&theaterPlan(THR[i],di).two&&x<=2/3+1e-9?x:1-(1-x)*.35)(theatersAt(THR[i],di,t).up/THR[i].theaters.n):1,v=Q[i].length*W/Math.max(200,rph[i]*cfw)*60+2;let wv=Math.max(5,Math.round(v/5)*5);const pv=s>0&&op[i][s-1]>0?wait[i][s-1]:null;if(pv!=null&&wv<pv-5)wv=pv-5;posted[i]=Math.max(v,wv);wait[i][s]=wv}}   // a posted wait comes down at most 5 minutes per update: the people already in line still have to get through
    // 2) everyone else decides what's next
    for(const a of A){
      if(a.loc==="gone")continue;
      if((a.loc==="lands"||a.loc==="beta")&&!a.gapOut){const g=P[a.loc].hours.gap;if(g&&t>=g[0]-.02&&t<g[1]&&a.act!=="ride"){a.gapOut=1;a.act="walk";a.until=Math.min(a.until,t+R()*.5)}}   // the park is closing for flooding: everyone is walked out
      if(a.act==="queue"){continue}
      if(a.until>t+1e-9)continue;
      const pr=PROFILES[a.pi];
      if(a.st===1&&t>=a.stT-(a.loc==="hotel"||a.loc==="away"?.2:.4)&&a.loc!=="transit"&&a.loc!=="reserve"){   // off to the stadium
        if(a.loc==="harbor"){hc--;a.lzS=null}a.stFrom=a.loc==="lands"||a.loc==="beta"?a.loc:a.loc==="away"&&P[a.tk]?"new":"hotel";a.st=2;a.fw=false;a.fwAsked=1;a.act="";a.loc="transit";a.until=t+(hotels[a.hotel].id==="espn"&&a.stFrom!=="lands"&&a.stFrom!=="beta"?.12:.35);a.next="stadium";continue}
      if(a.loc==="stadium"){a.act="";const again=a.stFrom&&a.stFrom!=="hotel"?(a.stFrom==="new"?a.tk:a.stFrom):null;a.loc="transit";
        if(again&&P[again]&&!P[again].hours.closed&&t<P[again].hours.close-1.75&&R()<.7){a.until=t+.35;a.next=again;a.leave=Math.max(a.leave||0,Math.min(P[again].hours.close,t+2+R()*3));continue}   // a matinee: plenty head back to the park after
        if((a.post||(a.hotel!=null&&!a.out&&R()<.16))&&t<Math.min(23,HCL-1.25)&&t>=HOP){a.until=t+.35;a.next="harbor";a.harborTil=t+1.4+R()*1.6;continue}   // and some go celebrate at the Harbor
        a.until=t+.3;a.next=a.hotel!=null&&!a.out?"hotel":"gone";a.left=1;continue}
      if(a.loc==="away"&&P[a.tk]&&P[a.tk].hours.gap&&t>=a.arr&&t>=P[a.tk].hours.gap[0]&&t<P[a.tk].hours.gap[1]){a.arr=P[a.tk].hours.gap[1]+R()*.5;continue}   // the park is closed for flooding: wait it out
      if(a.loc==="away"){if(t>=a.arr){if(a.tk==="harbor"){if(t>=11)enterHarbor(a,t,t+a.stay);else a.arr=11+R()*.5}else if(a.tk==="stadium"){a.loc="stadium";a.until=Math.max(t+.1,a.stEnd)}else if(a.tk==="reserve")enterReserve(a,t,t+a.stay);else if(a.tk==="celestial"){a.celEnd=t+a.stay;enterCel(a,t,a.stay)}else if(a.tk==="none"){a.loc="hotel";a.until=t}else{a.loc="transit";a.until=t+a.trip;a.next=a.tk}}continue}
      if(a.loc==="transit"){if(a.next==="stadium"){a.loc="stadium";a.until=Math.max(t+.1,a.stEnd);continue}if(a.next==="gone"){a.loc="gone";continue}if(a.next==="hotel"){a.loc="hotel";a.until=t;continue}
        if(a.next==="harbor"){enterHarbor(a,t,Math.max(t+1,a.harborTil||(pr.id==="thrill"||pr.id==="teens"?t+2+R()*3.5:t+1.5+R()*2)));continue}
        if(a.next==="reserve"){enterReserve(a,t,t+1.75+R()*1.5);continue}
        if(a.next==="celestial"){enterCel(a,t,a.sunset?1.75+R()*.75:1+R()*1);continue}
        if(a.gate&&a.next==="lands"&&!a.area)a.area=a.gate;   // Celestia Gardens guests walk in through Element Water
        a.loc=a.next;a.park=a.next;a.act="walk";a.until=t+.05;continue}
      if(a.loc==="offsite"){a.loc="transit";a.until=t+.3;a.next=a.back||(a.hotel!=null?"hotel":"gone");continue}
      if(a.loc==="hotel"){
        if(a.brkBack&&t>=a.brkBack){a.brkBack=0;a.loc="transit";a.until=t+a.trip;a.next=a.park;continue}
        if(a.tk==="none"){if(a.off&&t>=a.off&&!a.offDone){a.offDone=1;a.loc="offsite";a.until=t+2+R()*1.5;a.back="hotel";continue}
          if(!a.hDay&&t>=11&&t<16&&R()<.008){a.hDay=1;a.loc="transit";a.until=t+.3;a.next="harbor";a.harborTil=t+1.8+R()*1.5;continue}   // an afternoon at the Harbor
          if(a.harbor&&t>=a.leave&&!a.hDone){a.hDone=1;a.loc="transit";a.until=t+.3;a.next="harbor";a.harborTil=t+2+R()*3;continue}}
        if(a.sunset&&!a.celDone&&t>=a.celT){a.celDone=1;a.loc="transit";a.until=t+(hotels[a.hotel].id==="celestial"?.1:.35);a.next="celestial";continue}   // just arrived or a free day: a bus to Celestial Park for sunset and a good dinner
        if(a.harborLater&&t>=a.harborLater&&!a.hDone){a.hDone=1;a.loc="transit";a.until=t+.3;a.next=a.rich&&R()<.55&&rvOpen(t+.5)?"reserve":"harbor";continue}
        if(a.left&&a.harbor&&!a.hDone&&!a.harborLater&&t<22.5&&R()<.02){a.hDone=1;a.loc="transit";a.until=t+.3;a.next="harbor";continue}
        a.act=t>=10&&t<Math.min(18.5,dusk)&&!raining&&w.temp>=72?"pool":"";a.until=t+.25;continue}
      if(a.loc==="celestial"){if(a.act==="walk"&&t<a.celEnd&&R()<.12){a.act="eat";a.until=Math.min(t+.25,CH.close);continue}a.loc="transit";a.until=t+.3;a.next=a.hotel!=null?"hotel":"gone";continue}
      if(a.loc==="reserve"){if(t>=(a.leaveR||0)||!rvOpen(t)){rc--;a.loc="transit";a.until=t+.35;a.next=a.hotel!=null?"hotel":"gone";continue}
        a.act=a.golf?"golf":R()<.35?"eat":"range";a.until=t+.25;continue}
      if(a.loc==="harbor"){
        if(a.lzS!=null){if(t>=a.lzE){a.lzS=null}else if(t>=a.lzS){a.act="launch";a.until=a.lzE;continue}}
        if(a.wantEat){a.wantEat=0;a.act="eat";a.until=Math.min(t+.8+R()*.6,HCL+.05+R()*.35);continue}
        // when the shops and restaurants start closing, everyone but the party crowd heads out
        if(!a.cw&&t>=(LATEN?25:c0.dow===5||c0.dow===6?23:22.5)){a.cw=1;const pid=pr.id;if(!(a.party&&R()<.75||(pid==="teens"||pid==="thrill")&&R()<.45))a.leaveH=Math.min(a.leaveH,t+R()*.45)}
        if(t>=HCL-.02&&!a.hcl){a.hcl=1;a.leaveH=Math.min(a.leaveH,t+.05+R()*.4)}   // closing time: last call is over, security walks everyone out
        if(t>=(a.leaveH||0)&&a.lzS==null){hc--;a.loc="transit";a.until=t+.3;a.next=a.hotel!=null?"hotel":"gone";continue}
        if(lz&&!a.jumped&&!SHUT(t)&&(pr.id==="teens"||pr.id==="family"||pr.id==="thrill"||(pr.id==="couple"&&R()<.3))&&R()<(raining?.3:.12)&&t>=lz.open&&t<lz.close-.75){a.jumped=1;
          if(lzBook(a,t)){a.leaveH=Math.max(a.leaveH,a.lzE+.25+R()*.75);if(t>=a.lzS){a.act="launch";a.until=a.lzE;continue}}}
        {const wet=raining?(w.lt||w.rain>=2?1.6:1.35):1,fe=Math.min(.85,interp(H_EAT,t)*wet),fs=t<23.5?Math.min(.9,interp(H_SHOP,t)*wet):0,u=R();   // rain: fewer people stroll the boardwalk, more sit down to eat or duck into shops
         if(u<fe){a.act="eat";a.until=t+(R()<.3?.3+R()*.3:.7+R()*.8)}else if(u<fe+fs*(1-fe)){a.act="shop";a.until=t+.25+R()*.4}else{a.act="walk";a.until=t+.2+R()*.35}
         a.until=Math.min(a.until,a.lzS!=null&&a.lzS>t?a.lzS:99,HCL+.05+R()*.35)}continue}   // nobody's mid-meal past closing
      // in a park
      const pk=P[a.park],ph=pk.hours,gate=a.ee&&ph.ee?ph.ee:ph.open;
      if(ph.gap&&t>=ph.gap[0]-.02&&t<ph.gap[1]){const back=ph.gap[1]+R()*.75;
        if(a.hotel!=null){exitPark(a,t);a.next="hotel";a.harborLater=0;if(R()<.55)a.brkBack=back;continue}
        if(R()<.35){a.loc="offsite";a.until=back;a.back=a.park;continue}
        a.leave=t;exitPark(a,t);a.next="gone";continue}
      if(t<gate-.01){a.act="ropedrop";a.rd=1;a.until=Math.min(gate,t+.25);continue}   // waiting at the rope for the gates to open
      // still here at the end of the night? most people stay for the closing show, wherever they are
      if(fw&&a.park==="lands"&&!a.fw&&!a.fwDone&&!a.fwAsked&&t>=fw.start-1.5&&a.leave>=fw.start-.25){a.fwAsked=1;if(R()<.35+pr.fw*.55){a.fw=true;
        const near=FW_ZONES.findIndex(z=>z.id===a.area);a.fwZ=near>=0&&R()<.55?near:FW_ZONES.indexOf(pick(FW_ZONES,x=>x.draw));a.fwEarly=.1+R()*.5;a.leave=Math.max(a.leave,fw.start)}}
      if(a.fw&&fw&&a.park==="lands"&&t>=fw.start-a.fwEarly&&t<fw.start+fw.len){a.act="fireworks";a.area=FW_ZONES[a.fwZ].id;a.until=fw.start+fw.len;const E=a.until;
        a.leave=ph.close>E+.25&&R()<(NYE?.72:.4)?(NYE?ph.close:ph.close-R()*R()*(ph.close-E)):Math.min(a.leave,E);a.fwDone=1;a.fw=false;continue}   // when the park is open after the show, some head home and plenty stay for shorter lines
      if(t>=ph.close-.02){if(!a.out){a.out=1;const big=a.park==="lands";a.act=big&&R()<.3?"shop":"walk";a.until=t+(big?.08+.8*Math.pow(R(),1.7):.04+.3*Math.pow(R(),1.5));continue}exitPark(a,t);continue}   // closing: a slow walk to the gates, photos and the exit shops; security sweeps the park behind them
      if(t>=a.leave&&!(a.fw&&fw&&t<fw.start+fw.len)){exitPark(a,t);continue}
      if(raining){   // rain can send people home at any hour; the later it is and the harder it rains, the more give up
        const base=w.lt||w.rain>=3?.009:w.rain===2?.005:.0015,tf=t<12?.45:t<15?.8:t<17?1.2:1.6;
        if(R()<base*tf*(pr.id==="thrill"||pr.id==="teens"?.5:1)*(a.fw?.3:1)){a.leave=t;a.fw=false;exitPark(a,t);continue}}
      if(a.hop&&!a.hopped&&t>=a.lunch+.8){a.hopped=1;const other=a.park==="lands"?"beta":"lands";if(P[other]&&t<P[other].hours.close-2){a.loc="transit";a.until=t+.45;a.next=other;continue}}
      if(a.brk&&!a.brkDone&&t>=a.brk){a.brkDone=1;a.loc="transit";a.until=t+a.trip;a.next="hotel";a.brkBack=t+a.trip+a.brkLen;continue}
      /* Rain sends people inside to eat. Close to a mealtime most people move the meal up and sit down somewhere
         indoors to wait it out; even far from a meal some duck in for coffee or dessert. Thunder makes it more likely.
         Families and older guests do it most; thrill-seekers and teens keep riding the indoor rides. */
      // a parade is about to come by: people off the rides drift over to watch, families most of all. A street party keeps them until midnight
      {const L=PAR[a.park];if(L)for(const p of L){if(t<p.s-.5||t>=p.e-.12||(a.pr||0)===p.s)continue;const hit=p.draw*(p.party?.9:.95)*(pr.id==="family"?1.35:pr.id==="thrill"?.45:pr.id==="teens"?.75:1);
        if(p.n<p.cap&&R()<hit){p.n+=p.party?0:W;if(!p.party)a.pr=p.s;a.act="parade";a.until=p.party?Math.min(p.e,Math.max(t,p.s)+.5+R()*.75):p.e+.03+R()*.08}else if(!p.party)a.pr=p.s;break}
        if(a.act==="parade"&&a.until>t)continue}
      const rainy=raining&&t>=10&&!a.offLunch,hard=w.lt||w.rain>=3?1.35:w.rain===2?1.15:1,rf=hard*(RAINEAT[pr.id]||1);
      if(rainy){
        if(!(a.ate&1)&&t>=a.lunch-1.25&&t<a.lunch){if(R()<(.18+.24*(1-(a.lunch-t)/1.25))*rf){a.ate|=1;a.act="eat";a.until=t+(R()<.2?.2+R()*.1:.55+R()*.4);continue}}
        else if((a.ate&1)&&!(a.ate&2)&&t>=a.dinner-1.25&&t<a.dinner&&a.leave>t+1.2){if(R()<(.18+.24*(1-(a.dinner-t)/1.25))*rf){a.ate|=2;a.act="eat";a.until=t+(R()<.2?.2+R()*.1:.55+R()*.4);continue}}
        else if(t-(a.rainSnack||0)>3&&R()<.035*rf){a.rainSnack=t;a.act="eat";a.until=t+.3+R()*.35;continue}}
      if(!(a.ate&1)&&t>=a.lunch){a.ate|=1;if(a.offLunch){a.loc="offsite";a.until=t+1.4+R()*.5;a.back=a.park;continue}a.act="eat";a.until=t+(R()<(rainy?.2:.55)?.15+R()*.1:(rainy?.55+R()*.4:.4+R()*.25));continue}   // a quick bite from a cart or stand, or a sit-down lunch (a long sit-down if it's pouring)
      if(!(a.ate&2)&&t>=a.dinner&&a.leave>t+1.2){a.ate|=2;a.act="eat";a.until=t+(R()<(rainy?.2:.45)?.2+R()*.12:(rainy?.55+R()*.4:.5+R()*.3));continue}
      // a show starting soon?
      // shows are the other big rain refuge: people head over earlier and fill them up
      if(R()<(raining?.8:.5)){let best=null;for(const x of shows){if(x.canceled||x.nightly||x.park!==a.park||a.seen[x.sh.id])continue;if(t>=x.doors-(raining?.6:.25)&&t<x.start-.03&&x.taken<x.seats/W){best=x;break}}
        if(best&&R()<.32*pr.show*(best.sh.draw*20)*(raining?(w.lt||w.rain>=2?2.6:2.1):1)*(1+1.2*(1-(a.lr==null?.7:a.lr)))){a.seen[best.sh.id]=1;best.taken++;if(best.fill==null&&best.taken>=best.seats/W)best.fill=t;a.act="show";a.until=best.start+best.len+.05;continue}}
      // around sunset some head off property: historic downtown DeLand for dinner, or into Orlando
      if(!a.offEve&&!a.fw&&!a.left&&t>=dusk-1&&t<dusk+.5&&R()<.02*(OFFEVE[pr.id]||1)){a.offEve=1;a.left=1;a.loc="offsite";a.until=t+a.trip+1.75+R()*1.75;a.back=a.hotel!=null?"hotel":"gone";continue}
      // cool off in the land's chill zone: more on hot or rainy afternoons, mostly families and older guests
      if(!a.rd&&t>=11&&t<18.5&&R()<(.016+(w.temp>=93?.07:w.temp>=88?.045:w.temp>=84?.02:0)+(raining?.045:0))*(CHILL[pr.id]||1)){a.act="chill";a.until=t+.33+R()*.42;continue}
      // pick a ride
      const ids=ridesBy[a.park];let tot=0,tot0=0;const sc=[];
      const bt=a.park==="beta",lateBy=t-(ph.close-(bt?2:1.5)),endF=lateBy>0?1-Math.min(1,lateBy/(bt?2:1.5))*(bt?.62:.35):1;   // near closing, a long line isn't worth it to most people: tired feet, the bus back, and BETA's buses are 20 minutes out
      const downNow=[];
      for(const i of ids){const st=op[i][s];if(st<=0||(st===2&&!a.ee)){sc.push(0);if(st<0&&!a.rides[i])downNow.push(i);continue}
        const r=rides[i],seen=a.rides[i];let u=appeal[i]*profRide[a.pi][i]*(seen===0?1:seen===1?(r.reride?.65:.3):seen===2?(r.reride?.2:.12):.04)*cu[i][s];
        if(a.want&&a.want[i])u*=3;                                          // they tried earlier and it was down
        if(a.rd&&(r.eticket||(r.familyMust&&pr.id==="family")))u*=2;        // rope droppers run straight for the headliners
        if(raining)u*=r.outdoor?.55:1.2;
        if(r.wet===true){   // Tempest soaks you: nobody wants that when it's cool, and even less after dark
          u*=w.temp<60?.1:w.temp<68?.25:w.temp<75?.5:w.temp<82?.8:w.temp<88?1:w.temp<93?1.35:1.5;
          if(t>=dusk)u*=w.temp>=85?.65:w.temp>=78?.45:.3}
        else if(r.wet)u*=w.temp<60?.35:w.temp<68?.55:w.temp<75?.75:w.temp>=88?1.2:1;   // a lighter soaking
        if(r.sunsetRush&&t>=dusk-1.15&&t<dusk+.35)u*=2.8;                   // everyone wants Blackwater Bay at sunset
        else if(r.sunsetRush&&t>=dusk+.35)u*=1.25;
        if(r.nightScenic&&t>=dusk-.25)u*=1.6;                               // a scenic ride is nicer lit up at night
        if(r.kids&&t>=dusk&&pr.id==="family")u*=1.3;                        // the kids who stay still want their rides
        if(!r.wet&&r.seasonal==="water")u*=w.temp<62?.2:w.temp<72?.5:w.temp>=88?1.4:1;
        else if(w.temp>=90&&!r.outdoor)u*=1.15;
        if(a.area&&r.area!==a.area)u*=.72;
        tot0+=u;
        const pw=Math.max(wait[i][s]!=null?wait[i][s]:posted[i]||5,Q[i].length*W/Math.max(1,rph[i])*60);u/=1+Math.pow(pw/a.tol,2.2);u*=balk(pw,(balkC[i]*endF)+(pr.id==="thrill"?8:0)+(r.nightScenic&&t>=dusk-.75&&t<dusk+.75?15:0),balkS[i]);   // the line they can actually see counts, not just the posted time
        if(seen===0||r.reride){if(pw<=10)u*=1.8;else if(pw<=20)u*=1.35}    // "only 10 minutes and we haven't done it": a short line only pulls people who still want the ride
        if(a.fw&&fw&&a.park==="lands"&&t+pw/60>fw.start-a.fwEarly)u*=.08;   // a line that would make them miss the show
        sc.push(u);tot+=u}
      for(const i of downNow){const u0=appeal[i]*profRide[a.pi][i];if(R()<u0/(tot+u0)*.9){if(!a.want)a.want=new Uint8Array(NR);a.want[i]=1}}   // wanted it, it's down: try again later
      let shut=0;for(const i of ids)if(op[i][s]<=0)shut++;
      /* Not everyone is in a line. The worse the lines look compared with how much they want those rides (ratio near 0 = every
         line is awful), the more people do something else: a snack, a browse through the shops, wandering the lands for photos
         and characters, catching a show, a break at the hotel before coming back at night, or calling it and heading to the
         Harbor or home. Families and older guests do it the most; thrill-seekers keep lining up. Disney's own numbers put
         about half of the people in a park on rides or in lines at any time. */
      const ratio=tot0>0?tot/tot0:0;a.lr=ratio;
      const pAlt=Math.min(.75,(.12+.6*Math.pow(1-ratio,1.4))*ALTDAY*(ALT[pr.id]||1)*(t<11?.55:t<13?.9:t<18?1.15:1)*(1+1.6*shut/ids.length)*(raining?1.4:1));
      if(tot<=0||R()<pAlt){const bad=1-ratio,hot=w.temp>=85,opts=[];
        if(t-(a.snackAt||0)>2.5)opts.push(["snack",(t>=14&&t<17.5?2:1)*(hot?1.3:1)]);
        opts.push(["shop",.8*(t>=15?1.35:1)*(pr.id==="family"||pr.id==="couple"?1.2:1)]);
        opts.push(["explore",1]);
        {const n=MT[a.park][Math.min(119,Math.floor(t*4))];const inl=(series.meet[Math.min(119,S-1)]||0)*(a.park==="lands"?.7:.3);if(n>inl)opts.push(["meet",.0011*(n-inl)*(pr.id==="family"?1.6:pr.id==="thrill"?.3:1)])}
        let sx=null;for(const x of shows){if(x.canceled||x.nightly||x.park!==a.park||a.seen[x.sh.id])continue;if(t>=x.doors-.75&&t<x.start-.03&&x.taken<x.seats/W){sx=x;break}}
        if(sx)opts.push(["show",1.3*pr.show*20*sx.sh.draw]);
        if(a.hotel!=null&&!a.altBrk&&!a.brk&&t>=12.5&&t<17.5)opts.push(["break",.45*bad*(a.park!=="beta"?1:hotels[a.hotel].id==="gearline"?1.2:.2)]);
        if(t>=15.5&&!a.fw&&t<ph.close-1)opts.push(["harbor",.45*bad*(pr.id==="couple"||pr.id==="teens"?1.5:1)]);
        if(a.hotel==null&&t>=15&&!a.fw)opts.push(["leave",.3*bad*bad]);
        let tw=0;for(const o of opts)tw+=o[1];let x=R()*tw,pick="explore";for(const o of opts){x-=o[1];if(x<=0){pick=o[0];break}}
        if(pick==="snack"){a.snackAt=t;a.act="eat";a.until=t+.15+R()*.15;continue}
        if(pick==="meet"){a.act="meet";a.until=t+.2+R()*.4;continue}
        if(pick==="shop"){a.act="shop";a.until=t+.2+R()*.3;continue}
        if(pick==="show"){a.seen[sx.sh.id]=1;sx.taken++;if(sx.fill==null&&sx.taken>=sx.seats/W)sx.fill=t;a.act="show";a.until=sx.start+sx.len+.05;continue}
        if(pick==="break"){a.altBrk=1;a.brkDone=1;a.loc="transit";a.until=t+a.trip;a.next="hotel";a.brkBack=t+a.trip+1.5+R()*1.5;a.leave=Math.max(a.leave,ph.close-.25-R()*.75);continue}   // rest up, come back at night
        if(pick==="harbor"){a.harbor=true;a.leave=t;exitPark(a,t);continue}
        if(pick==="leave"){a.leave=t;exitPark(a,t);continue}
        a.act="walk";a.until=t+.25+R()*.35;continue}     // wandering the lands: photos, characters, the theming, a bench in the shade
      let u=R()*tot,k=0;for(;k<ids.length-1;k++){u-=sc[k];if(u<=0)break}
      const i=ids[k],r=rides[i],walk=a.area===r.area?.04:.12+R()*.08;a.area=r.area;a.act="queue";a.rd=0;a.joinAt=t+walk;Q[i].push(a);a.until=t+walk}
    // 3) count where everyone is on the tick
    if(tick&&Math.round(t*4)===S){for(let z=0;z<3;z++)zoneS[z][S]=0;for(const a of A){if(a.act==="fireworks"&&a.loc==="lands"&&a.fwZ!=null)zoneS[a.fwZ][S]+=W;if(a.loc==="away"&&a.hotel!=null&&a.tk!=="harbor"){series.hotel[S]+=W;continue}if(a.loc==="away"||a.loc==="gone")continue;const k=a.loc==="lands"||a.loc==="beta"?a.loc:a.loc;
        if(k==="lands"||k==="beta"){series[k][S]+=W;parkIn[k][S]+=W;const ak=a.act==="queue"?"queue":a.act==="ride"?"ride":a.act==="show"?"show":a.act==="eat"?"eat":a.act==="fireworks"?"fireworks":a.act==="ropedrop"?"ropedrop":a.act==="chill"?"chill":a.act==="parade"?"parade":a.act==="meet"?"meet":a.act==="shop"?"pshop":"walk";series[ak][S]+=W;if(ak==="pshop")series[k==="lands"?"shopL":"shopB"][S]+=W;if(k==="lands"){if(ak==="eat")series.eatL[S]+=W;else if(ak==="walk")series.walkL[S]+=W}else if(ak==="eat")series.eatB[S]+=W;else if(ak==="walk")series.walkB[S]+=W}
        else if(k==="hotel"){series.hotel[S]+=W;if(a.act==="pool")series.pool[S]+=W}
        else if(k==="harbor"){series.harbor[S]+=W;if(a.act==="launch")series.launch[S]+=W;else if(a.act==="eat")series.hEat[S]+=W;else if(a.act==="shop")series.hShop[S]+=W}
        else if(k==="reserve")series.reserve[S]+=W
        else if(k==="celestial"){series.celestial[S]+=W;if(a.act==="eat")series.celEat[S]+=W;else if(a.act==="grill")series.celGrill[S]+=W}
        else if(series[k])series[k][S]+=W}}
  }
  // fill in any slot a ride was open but the tick logic missed (start of day)
  for(let i=0;i<NR;i++)for(let s=0;s<96;s++)if(op[i][s]>0&&wait[i][s]==null)wait[i][s]=5;
  const lzNext=new Array(96).fill(null);if(lz)for(let k=0;k<96;k++){const t=k/4;if(t<lz.open-.5||t>=lz.close)continue;for(let st=Math.max(lz.open,Math.ceil(t*2-1e-9)/2);st<lz.close-.74;st+=.5)if(lzOcc[Math.round(st*2)]+1<=lzCap*.97){lzNext[k]=st;break}}
  const out={ck,W,agents:A.length,wait:{},series,parkIn,shows:{},fw,fwCancel,lz:{next:lzNext,cap:lz?lz.cap:0,booked:Array.from(lzOcc,x=>x*W)},turned,rph:{},zones:zoneS,hotelPeople:Math.round(hotelTotal),hotelRooms:hotels.reduce((a,h)=>a+rooms(h),0),hotelBooked:Math.round(hotels.reduce((a,h,i)=>a+hotelPeople[i]/PARTY_PER_ROOM,0)),partySize:PARTY_PER_ROOM,parkDay:{},stad:SE?{att:SE.att,cap:stadiumCap(SE),fromHotels:stFromHotels,lastDay:stLastDay,checkout:stCheckout}:null};
  parks.forEach(p=>out.parkDay[p.id]=P[p.id].day);out.gate={};if(JAX)parks.forEach(p=>out.gate[p.id]=parkDay(p,c0));
  rides.forEach((r,i)=>{out.wait[r.id]=wait[i];out.rph[r.id]=Math.round(rph[i])});
  shows.forEach(x=>{if(!x.canceled)out.shows[x.key]={fill:x.fill,taken:x.taken*W,seats:x.seats}});
  popCache[di]=out;popOrder=popOrder.filter(x=>x!==di);popOrder.push(di);while(popOrder.length>6)delete popCache[popOrder.shift()];
  return out}
// One 24-hour clock: before 6 AM the people still out (and asleep at the hotels) come from the night before
const NIGHT_CUT=6;
function popAt(c){if(!POP_ON)return null;const P=popDay24(dayIndex(c));return P?{P,s:Math.max(0,Math.min(95,Math.floor(c.h*4+1e-9)))}:null}
// A calendar day, midnight to midnight: the small hours from the night before, then the day itself
const p24Cache={};
function popDay24(di){const P=popDay(di);if(!P)return null;const Q=popDay(di-1);if(!Q)return P;const k=P.ck+"|"+Q.ck;if(p24Cache[di]&&p24Cache[di].k===k)return p24Cache[di].v;
  const mrg=(a,b)=>{const r=a.slice(0,96);for(let s=0;s<NIGHT_CUT*4;s++)r[s]=(b&&b[96+s])||0;return r},series={},parkIn={};
  for(const key in P.series)series[key]=mrg(P.series[key],Q.series[key]);for(const key in P.parkIn)parkIn[key]=mrg(P.parkIn[key],Q.parkIn[key]);
  // 6 AM handoff: if more people slept here last night than are booked tonight, the extra check out and leave 7 to 11 AM;
  // if fewer, tonight's new arrivals check in 3 to 6 PM. No jump at 6 AM either way.
  {const diff=(Q.series.hotel[119]||0)-(P.series.hotel[24]||0),H=series.hotel;
   for(let k=24;k<72;k++){const f=Math.max(0,Math.min(1,diff>0?1-(k-28)/16:1-(k-60)/12));if(f>0)H[k]=Math.max(0,H[k]+diff*f)}}
  const v=Object.assign({},P,{series,parkIn,zones:P.zones.map((z,i)=>mrg(z,Q.zones[i]))});for(const x of Object.keys(p24Cache))if(Math.abs(x-di)>3)delete p24Cache[x];p24Cache[di]={k,v};return v}
function popNow(c){const A=popAt(c);if(!A)return null;const o={};for(const k in A.P.series)o[k]=A.P.series[k][A.s]||0;return {at:o,day:popDay24(dayIndex(c))}}

/* ── ESPN STADIUM ─────────────────────────────────────────────────────
   The schedule comes from stadium.js. An event is off only when the resort really has to close for a hurricane or flood
   (real warnings or an announced closure); lightning nearby holds play, the same 30-minute rule as the outdoor rides. */
/* ── 11 PUBLIC API ────────────────────────────────────────────────── */
return {TUNING,RES,C,
  hash,rng,rnd,dowOf,shift,keyOf,dayIndex,fromIndex,clockIn,DOW,DOW1,MON,fmtTime,fmtShort,minsSince,dayName,slotOf,
  crowdFor,crowdPlan,pulseFor,feedSignals,signalInfo,SIG,parkDay,crowdLabel,crowdColor,horrorNight,hoursFor,
  wxDay,simDay,wxNow,condOf,wxBlock,wxReopen,alertsFor,alertsAt,alertBlock,feedAlerts,wxSource,feedLive,feedRows,feedError,LIVE,
  weatherDay,retention,guests,celestialHours,celestialNow,CEL_CAP,celVenueHours,celQuiet,celBusy,daySummary,seasonOf,sunsetOf,harborGuests,harborHours,venueOpen,venueClose,harborNight,harborCloseOf,shopBusy,shopLoad,dinePeople,dineLevel,refurbOf,harborNow,HARBOR_CAP,rooms,newMult,hypeMult,ageDays,
  severeFor,maintFor,delaysFor,downIds,
  STAD,stadiumCap,stadiumDay,stadiumOff,stadiumCrew,stadiumStatus,stadiumNow,diningStatus,hotelOccupancy,theatersAt,closureFor,resortShutAt,frozenSlots,harborOpenOf,showDay,rawShowDay,eventsDay,eventNextDate,inSeason,meetDay,meetNow,meetFull,perfState,seating,seatState,waitAt,statusOf,opStatus,parkOf,popDay,popDay24,popAt,popNow,rphNow,POP_ON};
}
window.EA_CORE=makeCore("jacksonville",D0);
if(window.EA_SIGNALS)window.EA_CORE.feedSignals(window.EA_SIGNALS,false);   // saved real-world numbers (signals.js); the website adds the live ones on top
if(D0.resorts&&D0.resorts.la&&D0.la){
  const LA=D0.la,laRides=LA.rides.map(r=>Object.assign({park:"universe",area:r.world,land:(LA.worlds.find(w=>w.id===r.world)||{}).name||""},r));
  const laShows=(LA.shows||[]).map(x=>Object.assign({park:"universe",area:x.world,land:(LA.worlds.find(w=>w.id===x.world)||{}).name||""},x));
    const inPark=x=>LA.worlds.some(w=>w.id===x.where),hotelName=id=>(LA.hotels.find(h=>h.id===id)||{}).name;
  const laDining=(LA.dining||[]).map(r=>Object.assign({park:"universe",area:inPark(r)?r.where:"celestial",la:true,land:inPark(r)?(LA.worlds.find(w=>w.id===r.where)||{}).name:r.where==="stellar"?"Stellar Landing":hotelName(r.where)||""},r));
  window.EA_CORE_LA=makeCore("la",Object.assign({},D0,{rides:laRides,shows:laShows,dining:laDining,hotels:LA.hotels||[],comingSoon:[]}));
}
})();
