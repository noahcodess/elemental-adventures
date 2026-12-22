// Quick check of the built website before pushing: npm i playwright && npx playwright install chromium, then  node tools/smoke.mjs
// Opens index.html on a phone size, opens ESPN Stadium and every event sheet, and fails on any script error, missing image or sideways overflow.
import {createRequire} from "node:module";import path from "node:path";import url from "node:url";
const root=path.join(path.dirname(url.fileURLToPath(import.meta.url)),"..");let pw;try{pw=createRequire(path.join(process.cwd(),"x.js"))("playwright")}catch(e){pw=createRequire("/usr/local/lib/node_modules/")("playwright")}
const b=await pw.chromium.launch(),errs=[],p=await b.newPage({viewport:{width:390,height:844},timezoneId:"America/New_York"});
p.on("pageerror",e=>errs.push("script error: "+e.message));p.on("requestfailed",r=>{if(r.url().startsWith("file:"))errs.push("missing file: "+r.url())});
await p.goto("file://"+path.join(root,"index.html")+"#jacksonville");await p.waitForTimeout(2500);
await p.evaluate(()=>document.querySelector("[data-to-stadium]").click());await p.waitForTimeout(800);
await p.evaluate(()=>document.querySelector('[data-stf="all"]').click());await p.waitForTimeout(500);
const n=await p.evaluate(()=>window.EA_CORE.STAD.events.length),shown=await p.evaluate(()=>document.querySelectorAll("#screen .evr,#screen .evl,.evr,.evl").length);if(!shown)errs.push("no events on the stadium screen");
const w=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(w>0)errs.push("page is "+w+"px too wide");
const ids=await p.evaluate(()=>[...new Set([...document.querySelectorAll("[data-ev]")].map(e=>e.dataset.ev))]);
for(const id of ids){await p.evaluate(id=>document.querySelector('[data-ev="'+id+'"]').click(),id);await p.waitForTimeout(60);if(!await p.evaluate(()=>!!document.querySelector(".ev-when")))errs.push("event sheet did not open: "+id);await p.evaluate(()=>document.querySelector("[data-act=close]").click());await p.waitForTimeout(40)}
await p.waitForTimeout(400);const broken=await p.evaluate(()=>[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.src.startsWith("file:")).map(i=>i.src));broken.forEach(x=>errs.push("broken image: "+x));
await b.close();console.log("events "+n+", sheets opened "+ids.length);if(errs.length){console.log(errs.join("\n"));process.exit(1)}console.log("smoke test passed");
