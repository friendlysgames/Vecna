// Opens viewer pages in a browser and reports raw markup or empty pages.
// Build the viewer first, then: node scripts/writing/viewer-check.js <page path as the viewer lists it> ...
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1000,height:1300}});
// MARKED=<path to marked.umd.js> serves the Markdown library from disk when the CDN is blocked
if(process.env.MARKED)await c.route('**/marked.min.js',r=>r.fulfill({contentType:'text/javascript',body:fs.readFileSync(process.env.MARKED)}));
const L=process.argv.slice(2);let bad=0,first=true;const U='file://'+require('path').resolve(__dirname,'../../docs/index.html')+'#';
const work=async(list)=>{for(const f of list){const p=await c.newPage();await p.goto(U+encodeURIComponent(f),{waitUntil:'domcontentloaded'});await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const t=document.body.innerText;return {raw:(t.match(/\[!\w+\]/g)||[]).length,star:(t.match(/\*\*/g)||[]).length,len:t.length}});
if(r.raw||r.star||r.len<900){bad++;console.log(f,JSON.stringify(r))}
await p.close()}};
await Promise.all([0,1,2,3].map(k=>work(L.filter((_,i)=>i%4==k))));console.log('checked',L.length,'problems',bad);await b.close()})()
