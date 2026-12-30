// node render.js            todos los carruseles
// node render.js seis hola  solo esos
const {chromium}=require('playwright');
const N=['redes','tienda','sistemas','instagram','precios','bot','hola','seis','carrito','planilla','google','celular','reserva','oficio','interior','obra','tres','proceso','foto','campana','paginas','mezclas','tomas','ideas','planes','prueba','incluye','privado','helado','calendario','cobros','insumos','preguntas','oficina','landing','ornella','vacaciones','compras','certificado','cuentacert','albaniles','remito','urgencia','cotizado','avance','muro','sinsenal','icc','checkobra','roles','gantt','gastos','remitoia','senales','paraque','diccionario','etiqueta','mitos','metricas','banner','checktienda','preguntame','quees','porobra','organigrama','caja','economia','comprasno','empleados','costo','buscando','excel','rehacer','dia','carritoasi','campos','clics','dudas','postventa','resenas','botones','ficha','mensajes','tresmillones','historia','guion','ganchos','filmar','como','mosseri','errores','semana'];
(async()=>{const b=await chromium.launch(),q=process.argv.length>2?process.argv.slice(2):[...N];
await Promise.all([0,1,2].map(async()=>{const p=await b.newPage({viewport:{width:5400,height:1350}});let n;
while(n=q.shift()){await p.goto('file://'+__dirname+'/perfil.html?c='+N.indexOf(n));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
for(let i=0;i<5;i++)await p.screenshot({path:`${__dirname}/placas/${n}-${i+1}.jpg`,type:'jpeg',quality:88,clip:{x:i*1080,y:0,width:1080,height:1350}})}}));await b.close()})()
