# Arma index.html desde carruseles.json y respuestas.json
import json,re
C=json.load(open('carruseles.json'));Q=json.load(open('respuestas.json'))
old=open('index.html').read()
css=old[:old.index('</style>')]
if '.r{' not in css: css+='.r{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:28px;margin-top:24px}.r h3{font:400 21px/1.2 H;color:#FFF750;margin:0 0 8px}.r p{white-space:pre-line;margin:0 0 12px}'
css=re.sub(r'content="Tres carruseles[^"]*"','content="Carruseles de Instagram de SOBRA Studio para revisar, con el texto de cada publicación y las respuestas para los mensajes que lleguen."',css)
D=['Lunes','Martes','Miércoles','Jueves','Viernes','Sábado','Domingo']
import datetime as d
h=css+'</style></head><body><main><h1>Seis carruseles con <b>tu estilo</b></h1><p style="margin:0">Deslizá cada uno. No hay nada programado. Al final están las respuestas para los mensajes.</p>'
for c in C:
    s=c['imagenes'][0].split('/')[1].rsplit('-',1)[0];f=d.datetime.fromisoformat(c['publish_at'])
    h+=f'<section><div class="c" id="{s}" tabindex="0" aria-label="Carrusel {c["titulo"]}">'+''.join(f'<img src="{i}" width="1080" height="1350" alt="{a}">' for i,a in zip(c['imagenes'],c['alt']))+f'</div><div class="x"><h2>{c["titulo"]}</h2><p class="d">{D[f.weekday()]} {f.day} de enero, 20:00 (propuesta)</p><nav><button data-c="{s}" data-d="-1">Anterior</button><button data-c="{s}" data-d="1">Siguiente</button></nav><p>{c["caption"]}</p></div></section>'
h+='<h2>Cuando nos escriben</h2><div class="r">'+''.join(f'<div><h3>{q["cuando"]}</h3><p>{q["texto"]}</p><button data-t>Copiar</button></div>' for q in Q)+'</div></main>'
h+='''<script>{for(const b of document.querySelectorAll('[data-c]'))b.onclick=()=>{const c=document.getElementById(b.dataset.c);c.scrollBy({left:b.dataset.d*c.clientWidth,behavior:'smooth'})};for(const b of document.querySelectorAll('[data-t]'))b.onclick=async()=>{const p=b.previousElementSibling;try{await navigator.clipboard.writeText(p.textContent);b.textContent='Copiado'}catch{getSelection().selectAllChildren(p);b.textContent='Seleccionado'}setTimeout(()=>b.textContent='Copiar',1600)}}</script></body></html>'''
open('index.html','w').write(h)
