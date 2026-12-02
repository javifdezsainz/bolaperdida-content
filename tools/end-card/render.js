// Usage: node tools/end-card/render.js <out.png>
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'end-card.html'));await p.waitForTimeout(500);
await p.screenshot({path:process.argv[2]});await b.close()})();
