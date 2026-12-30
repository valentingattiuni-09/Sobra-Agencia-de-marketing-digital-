# Arma index.html desde carruseles.json y respuestas.json
import json,re
C=json.load(open('carruseles.json'));Q=json.load(open('respuestas.json'))
old=open('index.html').read()
css=old[:old.index('</style>')]
css+='.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:18px 10px;margin:28px 0 10px}.g a{color:#fff;text-decoration:none;line-height:1.35}.g img{width:100%;height:auto;display:block;margin-bottom:8px}.g b{font:400 21px/1 H;color:#FFF750}.g a:focus-visible{outline:3px solid #FFF750}section{scroll-margin-top:12px}@media(max-width:760px){.g{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px 5px;font-size:14px}}' if '.g{' not in css else ''
if '.r{' not in css: css+='.r{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:28px;margin-top:24px}.r h3{font:400 21px/1.2 H;color:#FFF750;margin:0 0 8px}.r p{white-space:pre-line;margin:0 0 12px}'
css=re.sub(r'content="Tres carruseles[^"]*"','content="Carruseles de Instagram de SOBRA Studio para revisar, con el texto de cada publicación y las respuestas para los mensajes que lleguen."',css)
D=['Lunes','Martes','Miércoles','Jueves','Viernes','Sábado','Domingo']
import datetime as d
if 'video{' not in css: css+='video{width:100%;max-width:400px;aspect-ratio:9/16;display:block;margin:auto;background:#000}.g img{aspect-ratio:4/5;object-fit:cover}'
h=css+f'</style></head><body><main><h1>Enero en <b>SOBRA</b></h1><p style="margin:0">{len(C)} posts, 2 por día (12:30 y 20:00), del 2 al 31 de enero: 23 de sistemas, 17 de e-commerce, 18 de redes y 2 de presentación. Tocá uno para verlo entero. No hay nada programado.</p><nav class="g" aria-label="Publicaciones">'
for c in C:
    s=c['imagenes'][0].split('/')[1].rsplit('-',1)[0];n=c['publish_at'][8:10].lstrip('0')+'/'+c['publish_at'][6];h+=f'<a href="#v-{s}"><img src="{c["imagenes"][0]}" width="1080" height="1350" alt=""><span><b>{n}</b> {c["titulo"]}</span></a>'
h+='</nav>'
for c in C:
    s=c['imagenes'][0].split('/')[1].rsplit('-',1)[0];f=d.datetime.fromisoformat(c['publish_at'])
    h+=f'<section id="v-{s}">'+(f'<video src="{c["video"]}" poster="{c["imagenes"][0]}" controls playsinline preload="none" aria-label="{c["titulo"]}"></video>' if 'video' in c else f'<div class="c" id="{s}" tabindex="0" aria-label="Carrusel {c["titulo"]}">'+''.join(f'<img src="{i}" width="1080" height="1350" loading="lazy" alt="{a.replace(chr(34),'&quot;')}">' if i!=c.get('portada_poster') else f'<video src="{c["portada_video"]}" poster="{i}" autoplay muted loop playsinline controls aria-label="{a}" style="flex:0 0 100%;max-width:none;width:100%;aspect-ratio:4/5;margin:0;scroll-snap-align:start"></video>' for i,a in zip(c['imagenes'],c['alt']))+'</div>')+f'<div class="x"><h2>{c["titulo"]}</h2><p class="d">{D[f.weekday()]} {f.day} de {"enero" if f.month==1 else "febrero"} {f:%H:%M} · {c["foco"]}</p>{"<p>Borrador: la portada es un video tuyo saltando, tomado de una grabación de pantalla. Para publicarlo hace falta el original.</p>" if s in ("hola",) else "<p>Borrador: la placa de servicios espera el texto que me vas a pasar.</p>" if s=="tres" else ""}'+("" if 'video' in c else f'<nav><button data-c="{s}" data-d="-1">Anterior</button><button data-c="{s}" data-d="1">Siguiente</button></nav>')+f'<p>{c["caption"]}</p></div></section>'
h+='<h2>Cuando nos escriben</h2><div class="r">'+''.join(f'<div><h3>{q["cuando"]}</h3><p>{q["texto"]}</p><button data-t>Copiar</button></div>' for q in Q)+'</div></main>'
h+='''<script>{for(const b of document.querySelectorAll('[data-c]'))b.onclick=()=>{const c=document.getElementById(b.dataset.c);c.scrollBy({left:b.dataset.d*c.clientWidth,behavior:'smooth'})};for(const b of document.querySelectorAll('[data-t]'))b.onclick=async()=>{const p=b.previousElementSibling;try{await navigator.clipboard.writeText(p.textContent);b.textContent='Copiado'}catch{getSelection().selectAllChildren(p);b.textContent='Seleccionado'}setTimeout(()=>b.textContent='Copiar',1600)}}</script></body></html>'''
open('index.html','w').write(h)
