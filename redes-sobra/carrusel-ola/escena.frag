#version 300 es
precision highp float;
uniform vec2 off; uniform float scale; uniform sampler2D moon; out vec4 o;
// Panorama continuo de 7 placas de 1080x1350: del mar al espacio.
const float PX=0.000614; // radianes por pixel
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.1;a*=.5;}return s;}
float azOf(vec2 p){return atan(p.x,p.y);}
float ridge(vec2 p){ // la ola grande, placa 2
  float d=length(p),a=azOf(p); float k=a+1.50; float w=k<0.?exp(-k*k/.022):1./(1.+pow(k/.30,2.)*1.6); w*=smoothstep(-.35,-.9,a); w*=1.+.10*(ns(vec2(a*34.,3.))-.5)+.05*(ns(vec2(a*95.,8.))-.5);
  float c=24.+1.6*sin(a*5.)+1.2*(ns(p*.25)-.5); float x=d-c;
  float xx=x+.9*sin(a*9.)*w; float prof=xx<0.?mix(exp(-xx*xx/3.2),exp(-xx*xx/30.),.22):exp(-xx*xx/60.);
  return w*prof;}
float H(vec2 p,int n){float s=0.,a=.42,f=.16;vec2 q=p;for(int i=0;i<n;i++){vec2 w=q*f+float(i)*1.7;w+=ns(w)*1.6;vec2 s1=1.-abs(sin(w));s+=a*pow(1.-pow(s1.x*s1.y,.65),3.)*1.0;q=mat2(.8,.6,-.6,.8)*q;a*=.42;f*=1.95;}
  return -s*1.0+.45+6.4*ridge(p);}
vec3 SUN=normalize(vec3(sin(-1.86),.085,cos(-1.86)));
vec3 sky(vec3 r,float X){
  float a=atan(r.x,r.z), e=asin(clamp(r.y,-1.,1.)); float n=smoothstep(1300.,5600.,X); float el=max(e,0.);
  vec3 dayLow=vec3(1.0,.56,.30),dayMid=vec3(.93,.42,.43),dayHi=vec3(.24,.27,.50);
  vec3 nLow=vec3(.42,.20,.36),nMid=vec3(.10,.07,.19),nHi=vec3(.018,.018,.045);
  vec3 lo=mix(dayLow,nLow,n),mi=mix(dayMid,nMid,n),hi=mix(dayHi,nHi,n);
  vec3 c=mix(lo,mi,smoothstep(0.,.22,el));c=mix(c,hi,smoothstep(.12,.75,el));
  float sd=max(dot(r,SUN),0.);c+=vec3(1.,.62,.3)*(pow(sd,14.)*.35+pow(sd,180.)*.7);c+=vec3(1.,.93,.75)*smoothstep(.99935,.9996,sd)*3.;
  vec2 u=vec2(a*2.2,e*9.);float cl=smoothstep(.5,.85,fbm(u+vec2(0,fbm(u*1.3))))*smoothstep(.02,.12,e)*smoothstep(.75,.3,e)*(1.-n);
  c=mix(c,mix(vec3(.55,.28,.42),vec3(1.,.72,.5),pow(sd,3.)),cl*.55);
  return c;}
vec3 stars(vec2 s,float X){float n=smoothstep(1500.,5400.,X);vec3 c=vec3(0);
  for(int k=0;k<3;k++){float g=k==0?16.:k==1?34.:80.;vec2 i=floor(s/g),f=fract(s/g);float r=h1(i+float(k)*17.);if(r>.9){vec2 p=.3+.4*vec2(h1(i+3.),h1(i+7.));float d=length(f-p)*g;float b=k==2?1.9:k==1?1.25:.8;c+=mix(vec3(1.,.82,.65),vec3(.75,.85,1.),h1(i+9.))*exp(-d*d/(b*b))*(.35+.65*h1(i+5.));}}
  float t=(s.x-5900.)*.42+(s.y-620.);float band=exp(-t*t/130000.);float f=fbm(s*.0035);float f2=fbm(s*.007+9.);
  vec3 neb=mix(vec3(.55,.18,.36),vec3(.95,.50,.28),f2)*pow(f,2.2)*1.7;neb*=1.-.75*smoothstep(.5,.72,fbm(s*.005+30.));
  return n*(c*(.75+band)+neb*band*smoothstep(3400.,6000.,X));}
vec3 scene(vec2 s){ float X=s.x;
  float hz=860.+1100.*pow(smoothstep(3300.,7000.,X),1.5);
  float a=(X-3780.)*PX,e=(hz-s.y)*PX;
  vec3 r=vec3(sin(a)*cos(e),sin(e),cos(a)*cos(e)); vec3 c=sky(r,X); c+=stars(s,X)*smoothstep(0.,.18,e);
  // luna
  vec2 m=(s-vec2(4330.,470.))/330.;float d2=dot(m,m);
  if(d2<1.02){vec3 N=vec3(m.x,-m.y,sqrt(max(0.,1.-d2)));vec3 t=texture(moon,vec2(.5+atan(N.x,N.z)/6.2831,.5+asin(N.y)/3.1416)).rgb;
    float l=max(dot(N,normalize(vec3(-.75,.18,.62))),0.);vec3 mc=pow(t,vec3(1.35))*vec3(1.35,1.12,.98)*(l*1.7+.03)+c*.35;c=mix(c,mc,smoothstep(1.005,.985,d2));}
  c+=vec3(.95,.5,.4)*.13*exp(-max(length(m)-1.,0.)*3.)*step(1.,d2);
  // mar
  vec3 ro=vec3(0,2.5,0);float t=1.5,pt=t;bool hit=false;
  for(int i=0;i<260;i++){vec3 p=ro+r*t;float hh=p.y-H(p.xz,4);if(hh<.002*t){hit=true;break;}if(p.y>9.&&r.y>0.)break;pt=t;t+=clamp(hh*.42,.02+.004*t,6.);if(t>420.)break;}
  if(hit){for(int i=0;i<7;i++){float q=.5*(t+pt);vec3 p=ro+r*q;if(p.y-H(p.xz,4)<0.)t=q;else pt=q;}
    vec3 p=ro+r*t;float ep=.0012*t+.004;float h0=H(p.xz,8);vec3 N=normalize(vec3(h0-H(p.xz+vec2(ep,0),8),ep,h0-H(p.xz+vec2(0,ep),8)));
    N=normalize(mix(N,vec3(0,1,0),smoothstep(60.,400.,t)*.75));
    float F=.03+.97*pow(1.-max(dot(N,-r),0.),5.);vec3 R=reflect(r,N);R.y=abs(R.y);vec3 rc=sky(normalize(R),X);
    float n=smoothstep(1300.,5600.,X);float rg=ridge(p.xz);
    vec3 deep=mix(vec3(.02,.15,.17),vec3(.02,.03,.07),n);vec3 thin=mix(vec3(.10,.55,.46),vec3(.12,.12,.25),n);
    float pa=azOf(p.xz);float str=fbm(vec2(pa*46.+p.y*.9,p.y*.55-pa*7.));float str2=fbm(vec2(pa*150.+p.y*2.5,p.y*1.6));float inw=smoothstep(.12,.4,rg);float up=smoothstep(.6,6.,p.y);vec3 b=deep+thin*(up*.85+.18*smoothstep(-.1,.7,p.y))*(.45+.55*pow(max(dot(r,SUN),0.),2.));b*=mix(1.,.35+1.0*str+.35*str2,inw);b+=vec3(1.,.55,.32)*inw*smoothstep(.55,.8,str2)*.10*up;
    vec3 w=mix(b,rc,clamp(F,0.,.85));w+=vec3(1.,.75,.5)*pow(max(dot(R,SUN),0.),240.)*3.*(1.-n);
    float fm=fbm(p.xz*vec2(1.3)+vec2(0,p.y*.8));float d=length(p.xz);
    float brk=smoothstep(-1.38,-1.62,pa+.10*(fbm(p.xz*.7)-.5));float lip=6.4*rg/max(.01,1.);float crest=smoothstep(.86,1.02,rg*mix(1.25,1.,smoothstep(-1.5,-.9,pa))+.35*(fbm(vec2(pa*60.,p.y*1.1))-.5))*smoothstep(-.75,-1.1,pa);crest=max(crest,brk*smoothstep(.10,.32,rg+.30*(fbm(vec2(pa*40.,p.y*1.4)+p.xz*.5)-.5)));float lace=smoothstep(.60,.72,fbm(p.xz*1.9+fbm(p.xz*.9)*2.))*smoothstep(.10,.3,rg)*smoothstep(.75,.35,rg)*.75;
    float cap=smoothstep(.30,.55,h0-6.4*rg+.35*(fm-.5))*.22*smoothstep(80.,15.,t);
    vec3 foam=mix(vec3(1.,.87,.78),vec3(.42,.34,.5),n)*(.42+.85*fbm(vec2(pa*130.,p.y*4.)));w=mix(w,foam,clamp(crest+lace+cap,0.,1.));
    c=mix(w,sky(normalize(vec3(r.x,.004,r.z)),X),1.-exp(-t*t/90000.));}
  {float dd=24.;float top=0.;vec2 q=vec2(sin(a),cos(a));float rg=0.;for(int i=0;i<8;i++){rg=max(rg,ridge(q*(21.+float(i))));}
   float eTop=atan((6.4*rg-2.3)/24.);float dy=(e-eTop)/.16;float sp=smoothstep(.35,.8,rg)*smoothstep(-.12,.05,dy)*exp(-max(dy,0.)*3.2);
   float f=fbm(vec2(a*38.+e*30.,e*52.-a*8.));sp*=smoothstep(.40,.78,f);c=mix(c,vec3(1.,.80,.66),clamp(sp*.85,0.,.8));}
  return c;}
void main(){vec3 c=vec3(0);for(int i=0;i<2;i++)for(int j=0;j<2;j++){vec2 s=off+(vec2(gl_FragCoord.x,-gl_FragCoord.y)+(vec2(i,j)-.5)*.5)*scale;c+=scene(s);}
  c/=4.;c=c/(1.+c*.18);c=pow(c,vec3(.92));vec2 s=off+vec2(gl_FragCoord.x,-gl_FragCoord.y)*scale;c+=(h1(s*.731)-.5)*.045;o=vec4(c,1);}
