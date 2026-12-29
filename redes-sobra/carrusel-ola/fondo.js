// node fondo.js [prev]  -> fondo/1..7.jpg (o vista chica del panorama)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const prev=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage();p.on('console',m=>console.log(m.text()));
const src=fs.readFileSync(__dirname+'/escena.frag','utf8'),moon='data:image/jpeg;base64,'+fs.readFileSync(__dirname+'/moon.jpg','base64');
const jobs=prev?[[0,7560,5]]:[...Array(7)].map((_,i)=>[i*1080,1080,1]);
for(const [k,[x,w,s]] of jobs.entries()){const d=await p.evaluate(async({src,moon,x,w,s})=>{const W=w/s,Hh=1350/s,c=document.createElement('canvas');c.width=W;c.height=Hh;const g=c.getContext('webgl2',{preserveDrawingBuffer:true});
const P=g.createProgram();for(const [t,q] of [[g.VERTEX_SHADER,'#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0,1);}'],[g.FRAGMENT_SHADER,src]]){const h=g.createShader(t);g.shaderSource(h,q);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS))throw g.getShaderInfoLog(h);g.attachShader(P,h)}g.linkProgram(P);g.useProgram(P);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(P,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
const im=new Image();im.src=moon;await im.decode();g.bindTexture(g.TEXTURE_2D,g.createTexture());g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);g.generateMipmap(g.TEXTURE_2D);
g.uniform2f(g.getUniformLocation(P,'off'),x,1350);g.uniform1f(g.getUniformLocation(P,'scale'),s);g.enable(g.SCISSOR_TEST);const px=new Uint8Array(4);
for(let y=0;y<Hh;y+=54)for(let i=0;i<W;i+=270){g.scissor(i,y,270,54);g.drawArrays(g.TRIANGLES,0,3);g.readPixels(i,y,1,1,g.RGBA,g.UNSIGNED_BYTE,px)}
return c.toDataURL('image/jpeg',.94)},{src,moon,x,w,s});
fs.writeFileSync(prev?prev:path.join(__dirname,'fondo',(k+1)+'.jpg'),Buffer.from(d.split(',')[1],'base64'))}
await b.close()})();
