// Uso: node render.js  -> posts/01.png ... 09.png (1080x1350)
const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:3400,height:1400}});
await p.goto('file://'+path.join(__dirname,'posts.html'));await p.evaluate(()=>document.fonts.ready);
for(let i=1;i<=9;i++)await p.locator('#p'+i).screenshot({path:path.join(__dirname,'posts',`0${i}.png`)});
await b.close()})();
