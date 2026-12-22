// ESPN Stadium schedule tool. Everything the app knows about the stadium lives in stadium.js (repo root).
//   node tools/stadium.mjs status            what's booked, the open gaps, and whether the 3-week routine is due
//   node tools/stadium.mjs check             the rules; exits 1 if anything is broken. Always run this before committing
//   node tools/stadium.mjs add new.json      add events (an array); refuses clashes
//   node tools/stadium.mjs block new.json    add field-crew blocks (an array of {a,b,why})
//   node tools/stadium.mjs remove <id> ...   take events out
//   node tools/stadium.mjs league <to>       fill open days with Field Day games up to a date (YYYY-MM-DD), without touching what's booked
//   node tools/stadium.mjs done <today>      stamp this run and set the next one 3 weeks on
import fs from "node:fs";import {execFileSync} from "node:child_process";import path from "node:path";import url from "node:url";
const FILE=path.join(path.dirname(url.fileURLToPath(import.meta.url)),"..","stadium.js"),HEAD="// ESPN Stadium: the schedule. Edited by hand or by the every-3-weeks routine through tools/stadium.mjs (see tools/STADIUM_ROUTINE.md)\nwindow.EA_STADIUM=";
const load=()=>JSON.parse(fs.readFileSync(FILE,"utf8").replace(/^[\s\S]*?window\.EA_STADIUM=/,"").replace(/;\s*$/,""));
const save=s=>{s.events.sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:a.t-b.t);s.blocks.sort((a,b)=>a.a<b.a?-1:1);
  const {events,blocks,...rest}=s;let o=JSON.stringify(rest,null,1).replace(/\n}$/,"");
  o+=',\n "blocks":[\n'+blocks.map(x=>"  "+JSON.stringify(x)).join(",\n")+'\n ],\n "events":[\n'+events.map(x=>"  "+JSON.stringify(x)).join(",\n")+"\n ]\n}";fs.writeFileSync(FILE,HEAD+o+";\n");try{execFileSync(process.execPath,[path.join(path.dirname(FILE),"tools/graphics.mjs")],{stdio:"inherit"})}catch(e){}};
const D=s=>Date.UTC(+s.slice(0,4),+s.slice(5,7)-1,+s.slice(8,10))/864e5,S=n=>new Date(n*864e5).toISOString().slice(0,10),dow=s=>(D(s)+4)%7;
const addM=(s,m)=>{const t=new Date(Date.UTC(+s.slice(0,4),+s.slice(5,7)-1+m,+s.slice(8,10)));return t.toISOString().slice(0,10)};
const today=()=>new Intl.DateTimeFormat("en-CA",{timeZone:"America/New_York"}).format(new Date());
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}h^=h>>>13;h=Math.imul(h,1540483477);h^=h>>>15;return (h>>>0)/4294967296};
import {ICONS,COLORS,key as artKey} from "./graphics.mjs";
// How many people fit. Sports use the 50,000 seats. A concert adds people on the floor: a stage at one end loses the seats behind it, a stage in the middle keeps nearly all of them.
export const capOf=(s,e)=>{const L=e.layout&&s.layouts[e.layout];return L?L.seats+L.floor:s.cap};
// Special floors, and the empty days crews need to put them in and take them out
const FLOOR={stage:{in:2,out:1},dirt:{in:4,out:4},sand:{in:3,out:3},diamond:{in:2,out:2}},floorOf=e=>e.setup||"grass";
const inBlock=(s,d)=>s.blocks.find(b=>d>=b.a&&d<=b.b);
function check(s,quiet){const bad=[],warn=[],now=today(),ids=new Set(),days={};
  if(s.cap!==50000)warn.push("cap changed from 50,000");
  for(const e of s.events){const w=e.id+" ("+e.d+")";
    if(!e.id||ids.has(e.id))bad.push("missing or repeated id: "+w);ids.add(e.id);
    if(!/^\d{4}-\d\d-\d\d$/.test(e.d)||S(D(e.d))!==e.d)bad.push("bad date: "+w);
    if(!(e.t>=8&&e.t<=21))bad.push("start time should be 8 AM to 9 PM: "+w);if(!(e.len>0&&e.len<=11))bad.push("bad length: "+w);if(e.t+e.len>23.5)bad.push("ends after 11:30 PM: "+w);
    if(e.type==="league"&&!e.title){if(!s.sports[e.k])bad.push("Field Day only plays "+Object.keys(s.sports).join(", ")+": "+w)}else if(!e.art||!ICONS[e.art.icon]||!COLORS[e.art.color])bad.push("every event needs its own graphic: add art {icon,color,pattern} (node tools/graphics.mjs list): "+w);if(!fs.existsSync(path.join(path.dirname(FILE),"images/events",artKey(e)+".svg")))bad.push("graphic not made yet, run node tools/graphics.mjs: "+w);if(e.layout&&!(s.layouts||{})[e.layout])bad.push("unknown stage layout: "+w);if(!(e.att>0&&e.att<=capOf(s,e)))bad.push("attendance must be 1 to "+capOf(s,e)+": "+w);if(e.setup&&!FLOOR[e.setup])bad.push("setup must be "+Object.keys(FLOOR).join(", ")+": "+w);if((e.setup==="stage")!==!!e.layout)bad.push("a concert needs setup \"stage\" and a layout (end or round): "+w);
    if(/^guest-field-day/.test(e.id)&&(e.len!==4||e.t<10||e.t>11.5))bad.push("a Guest Field Day runs 4 hours and starts between 10 and 11:30, usually 11: "+w);
    if(e.type==="league"&&!e.title){if(!s.teams[e.a]||!s.teams[e.b]||e.a===e.b)bad.push("bad teams: "+w);if(!s.sports[e.k])bad.push("not a Field Day sport: "+w)}
    else{if(!(e.name||e.title)||!e.desc)bad.push("needs a name and desc: "+w)}
    if(e.type==="real"){const r=e.real||{};if(!r.name||!r.when||!r.where||!/^https:\/\//.test(r.url||""))bad.push("a real event needs real.name, real.when, real.where and a source url: "+w)}
    if(!["real","league","original","invited"].includes(e.type))bad.push("type must be real, invited, league or original: "+w);
    if(e.type==="invited"&&!e.fake)bad.push("an invited star needs a fake line saying the show is made up: "+w);if(e.run&&!(e.day>0&&e.of>=e.day))bad.push("a multi-day event needs day and of: "+w);
    if(days[e.d])bad.push("two events on "+e.d+": "+days[e.d]+" and "+e.id);days[e.d]=e.id;
    const b=inBlock(s,e.d);if(b)bad.push(w+" is during a field-crew block: "+b.why)}
  const fut=s.events.filter(e=>e.d>=now),cap=addM(now,10);for(const e of fut)if(e.d>cap)bad.push(e.id+" is more than 10 months out ("+e.d+")");
  let prev=now;for(const e of fut){const g=D(e.d)-D(prev);if(g>14)bad.push("nothing for "+g+" days: "+prev+" to "+e.d);prev=e.d}
  const lm={};for(const e of fut)if(e.type==="league")lm[e.d.slice(0,7)]=(lm[e.d.slice(0,7)]||0)+1;for(const m of ["01","02","03","04","05","06","07","08"].map(m=>now.slice(0,4)*1+(now.slice(5,7)>"08"?1:0)+"-"+m))if(m>=s.leagueFrom.slice(0,7)&&m>=now.slice(0,7)&&fut.some(e=>e.d.slice(0,7)===m)&&(lm[m]||0)<8)warn.push("only "+(lm[m]||0)+" Field Day games in "+m+" (10 or more is the goal; fine in a packed month)");
  const n=t=>fut.filter(e=>e.type===t).length,con=fut.filter(e=>e.setup==="stage").length,big=fut.filter(e=>e.type!=="league").length;if(con>Math.max(2,big*.32))bad.push("too many concert nights: "+con+" of "+big+" big event days");
  // floors: enough empty days to change one, nothing else played on it, and never one built for a single act
  let run=null;const runs=[];for(let i=0;i<fut.length;i++){const e=fut[i],p=fut[i-1],f=floorOf(e);if(p){const g=floorOf(p),gap=D(e.d)-D(p.d)-1;if(f!==g){const need=Math.max(g==="grass"?0:FLOOR[g].out,f==="grass"?0:FLOOR[f].in);if(gap<need)bad.push("needs "+need+" empty days to go from "+g+" to "+f+", has "+gap+": "+p.id+" to "+e.id)}}
    if(f!=="grass"){if(run&&run.f===f&&p&&floorOf(p)===f)run.ev.push(e);else runs.push(run={f,ev:[e]})}else run=null}
  for(const r of runs){const acts=new Set(r.ev.map(artKey));if(acts.size<2)warn.push("the "+r.f+" goes in for just one act ("+r.ev[0].id+"). Add another one a few days later while it's still up");}
  if(!quiet){console.log("Booked from today: "+fut.length+" ("+n("real")+" real, "+n("invited")+" invited stars, "+n("original")+" Elemental originals, "+n("league")+" Field Day). Furthest: "+(fut.length?fut[fut.length-1].d:"none"));warn.forEach(x=>console.log("note: "+x));bad.forEach(x=>console.log("PROBLEM: "+x));console.log(bad.length?bad.length+" problem(s)":"All rules pass")}
  return bad}
function league(s,to){ // Field Day: flag football, soccer and kickball, all in season at once. Plays as often as the building allows, around everything else.
  const keys=Object.keys(s.teams),pairs=[];for(let i=0;i<keys.length;i++)for(let j=i+1;j<keys.length;j++)pairs.push([keys[i],keys[j]]);
  const order=[0,5,1,4,2,3],sports=Object.keys(s.sports),start=S(Math.max(D(s.leagueFrom),D(today())+1));let added=0;
  const busy=d=>s.events.some(e=>e.d===d)||inBlock(s,d),months=[];for(let d=D(start);d<=D(to);d++){const m=S(d).slice(0,7);if(!months.includes(m))months.push(m)}
  for(const m of months){if(["09","10","11","12","01"].includes(m.slice(5)))continue; // the season runs February to August
    const want=m.slice(5)==="02"?9:14,have=()=>s.events.filter(e=>e.type==="league"&&!e.title&&e.d.startsWith(m)).length;
    const days=[];for(let k=1;k<=31;k++){const d=m+"-"+String(k).padStart(2,"0");if(S(D(d))!==d||d<start||d>to||busy(d)||m.slice(5)==="08"&&+d.slice(8)>12)continue;days.push(d)}
    for(const gap of [2,1]){for(const wd of [[6,4,2],[0,5],[3],[1]]){for(const d of days.sort((a,b)=>hash("p"+a)-hash("p"+b))){if(have()>=want)break;if(!wd.includes(dow(d))||busy(d))continue;
      if(gap>1&&s.events.some(e=>e.type==="league"&&Math.abs(D(e.d)-D(d))<gap))continue;
      const mo=+d.slice(5,7),k=dow(d),hot=mo>=5&&mo<=9,wknd=k===6||k===0||k===5,mat=!hot&&(k===4||k===6||k===0);
      // cool months: Thursday and weekend games are 1 PM matinees, to pull people out of the parks at their busiest. May to September: evenings only.
      s.events.push({id:"fd-"+d.slice(2).replace(/-/g,""),d,t:mat?13:hot?(wknd?19:18.5):18,len:2,k:sports[0],type:"league",a:keys[0],b:keys[1],att:Math.round((11500+hash("att"+d)*8000+(wknd?5500:0)+(mo===3||mo===6||mo===7?2500:0))/100)*100});added++}}}}
  const L=s.events.filter(e=>e.type==="league"&&!e.title&&e.d>=start).sort((a,b)=>a.d<b.d?-1:1),off=s.events.filter(e=>e.type==="league"&&!e.title&&e.d<start).length;
  L.forEach((e,n)=>{const i=n+off,k=i%sports.length,g=Math.floor(i/sports.length),p=pairs[order[(g+k*2)%6]],flip=Math.floor(g/6)%2;e.k=sports[k];e.a=p[flip];e.b=p[1-flip]});
  return added}
const [cmd,...a]=process.argv.slice(2);
if(cmd){const s=load();
  if(cmd==="status"){check(s);const now=today();console.log("Today "+now+". Last run "+s.routine.last+". Next run due "+s.routine.next+(now>=s.routine.next?"  -> DUE: do the full routine":"  -> NOT DUE: stop here"));console.log("Normal booking line (9 months): "+addM(now,9)+". Never past "+addM(now,10));
    const fut=s.events.filter(e=>e.d>=now);console.log("\nBig events ahead:");fut.filter(e=>e.type!=="league").forEach(e=>console.log("  "+e.d+"  "+e.name+"  ["+e.type+"]"));console.log("\nField-crew blocks:");s.blocks.filter(b=>b.b>=now).forEach(b=>console.log("  "+b.a+" to "+b.b+"  "+b.why))}
  else if(cmd==="check"){process.exit(check(s).length?1:0)}
  else if(cmd==="add"){for(const e of JSON.parse(fs.readFileSync(a[0],"utf8"))){const i=s.events.findIndex(x=>x.d===e.d&&x.type==="league");if(i>=0&&e.type!=="league"){console.log("Field Day game on "+e.d+" makes room for "+e.id);s.events.splice(i,1)}s.events.push(e)}const b=check(s);if(b.length){console.log("Not saved.");process.exit(1)}save(s);console.log("Saved.")}
  else if(cmd==="block"){for(const b of JSON.parse(fs.readFileSync(a[0],"utf8"))){s.events=s.events.filter(e=>{const hit=e.type==="league"&&e.d>=b.a&&e.d<=b.b;if(hit)console.log("Field Day game on "+e.d+" makes room for the crew");return !hit});s.blocks.push(b)}save(s);check(s)}
  else if(cmd==="remove"){s.events=s.events.filter(e=>!a.includes(e.id));save(s);check(s)}
  else if(cmd==="league"){console.log("Added "+league(s,a[0])+" Field Day games");save(s);process.exit(check(s).length?1:0)}
  else if(cmd==="done"){const t=a[0]||today();s.routine.last=t;let n=s.routine.next;while(n<=t)n=S(D(n)+21);s.routine.next=n;save(s);console.log("Next run due "+n)}
  else console.log("Unknown command")}
