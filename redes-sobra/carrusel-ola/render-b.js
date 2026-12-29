const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:7560,height:1350}});await p.goto('file://'+__dirname+'/carrusel-b.html');await p.evaluate(()=>document.fonts.ready);
const s=await p.$$('.p');for(let i=0;i<s.length;i++)await s[i].screenshot({path:`${__dirname}/placas-b/${i+1}.jpg`,type:'jpeg',quality:93});await b.close()})()
