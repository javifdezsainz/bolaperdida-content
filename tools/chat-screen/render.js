// Usage: node tools/chat-screen/render.js <screens.json> <outdir>
// Renders each screen of a JSON array to <outdir>/<id>.png at 1080x1920 (reel) or, with "phone": true, 1080x2338 (iPhone 19.5:9, for phones in carousels).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [cfg,out]=process.argv.slice(2);const screens=JSON.parse(fs.readFileSync(cfg));
fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const html='file://'+path.resolve(__dirname,'chat.html');
for(const s of screens){await p.setViewportSize({width:1080,height:s.phone?2338:1920});if(s.avatar&&!s.avatar.startsWith('file:'))s.avatar='file://'+path.resolve(s.avatar);
 await p.goto('about:blank');await p.goto(html+'#'+encodeURIComponent(JSON.stringify(s)));await p.waitForTimeout(400);
 await p.screenshot({path:path.join(out,s.id+'.png')});console.log('ok',s.id)}
await b.close()})();
