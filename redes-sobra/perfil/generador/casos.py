import re
P='/home/user/Sobra-Agencia-de-marketing-digital-/redes-sobra/perfil'
OUT='/tmp/claude-0/s/916756354328/scratchpad/h/c.html'
css=f'''@font-face{{font-family:H;src:url({P}/fonts/playpen-sans-latin-800-normal.woff2)}}@font-face{{font-family:G;src:url({P}/fonts/montserrat-latin-700-normal.woff2)}}@font-face{{font-family:P;src:url({P}/fonts/public-sans-latin-300-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px}}section{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#1b1c1e;color:#fff;font:300 38px/1.38 P;text-align:center}}
section.k{{background:#eceae5;color:#1b1c1e}}.f,.o,.g{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}.f{{filter:grayscale(1) contrast(1.05)}}.g{{background:url({P}/fotos/grano.png);mix-blend-mode:overlay;opacity:.32}}.k .g{{opacity:.14}}
.m{{position:absolute;inset:110px 90px 170px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:52px}}.m>*{{position:relative}}
h1{{font:300 72px/1.24 P;text-wrap:balance;-webkit-text-stroke:.6px}}h2{{font:300 56px/1.28 P;text-wrap:balance;-webkit-text-stroke:.5px}}p{{text-wrap:balance;-webkit-text-stroke:.4px}}.s{{font-size:28px;opacity:.85}}
b{{font-family:H;font-weight:400;-webkit-text-stroke:0;letter-spacing:.01em}}u{{text-decoration:none;position:relative;font-family:H;-webkit-text-stroke:0;white-space:nowrap}}u svg{{position:absolute;left:-2%;bottom:-.2em;width:104%;height:.24em;overflow:visible}}
.n{{font:190px/1 H}}.x{{position:absolute;left:0;right:0;bottom:64px;display:flex;justify-content:center}}.x img{{height:44px}}.k .x img{{filter:invert(1)}}
.q{{background:#fff;color:#1b1c1e;padding:34px 46px;font:300 42px/1.3 P;-webkit-text-stroke:.5px;box-shadow:0 16px 40px #0006}}
ol{{list-style:none;padding:0;width:840px;text-align:left}}li{{display:flex;gap:34px;align-items:baseline;padding:32px 0;border-top:2px solid #0002;font:300 41px/1.32 P;-webkit-text-stroke:.5px}}li:first-child{{border:0}}li i{{font:52px/1 H;font-style:normal;width:44px;-webkit-text-stroke:0}}
.bt{{border-radius:14px;padding:30px 0;width:560px;font:700 42px/1 G}}.in{{border:2px solid #1b1c1e55;width:100%;padding:24px;text-align:left}}.t{{width:760px;border-collapse:collapse;font:300 32px/1 P}}.t td{{border:2px solid #fff5;height:62px;text-align:left;padding:0 22px}}.t td:first-child{{width:170px;opacity:.75}}.fu td{{border-color:#fff2;border-style:dashed;opacity:.42}}'''
U='<svg viewBox="0 0 100 10" preserveAspectRatio="none"><path d="M1 6C25 2 60 1 99 5" fill="none" stroke="#FFF750" stroke-width="5" vector-effect="non-scaling-stroke" stroke-linecap="round"/></svg>'
def t(x):return re.sub(r'_(.+?)_',rf'<u>\1{U}</u>',re.sub(r'\*(.+?)\*',r'<b>\1</b>',x))
def s(foto,cont,o=.62,pos='50% 50%'):
    k=foto=='K'
    bg='' if foto in('K','N') else f'<img class="f" src="{P}/fotos/{foto}.jpg" style="object-position:{pos}"><div class="o" style="background:rgba(20,20,21,{o})"></div>'
    return f'<section class="{"k" if k else ""}">{bg}<div class="g"></div><div class="m">{t(cont)}</div><div class="x"><img src="{P}/fotos/logo-pincel.png"></div></section>'
def ol(*a):return '<ol>'+''.join(f'<li><i>{i+1}</i><span style="text-wrap:balance">{x}</span></li>' for i,x in enumerate(a))+'</ol>'
def F(n,x,c=''):return f'<tr class="{c}"><td>{n}</td><td>{x}</td></tr>'
C={}
C['malapizza']=[
s('x-pizza','<h1>Domino’s pagó publicidad para decir que su pizza era _mala_</h1><p>Y vendió más. Te cuento por qué.</p>',.55),
s('x-pizza2','<h2>En los avisos mostraron las críticas de sus *propios clientes*</h2><div class="q" style="transform:rotate(-3deg)">La masa parecía cartón</div><div class="q" style="transform:rotate(2deg)">La salsa parecía kétchup</div><p class="s">Estados Unidos, diciembre de 2009</p>',.66),
s('x-chef','<h2>Pero *antes* de salir a contarlo cambiaron la receta</h2><p>Masa, salsa y queso nuevos.<br>Probaron 36 combinaciones.</p>',.62),
s('N','<h2>¿El *resultado*?</h2><div class="n">+14,3 %</div><p>de ventas en sus locales de Estados Unidos, contra el mismo trimestre del año anterior.</p><p class="s">Primer trimestre de 2010. La empresa se lo atribuye a la pizza nueva. Fuente: Domino’s</p>'),
s('x-taza','<h2>En psicología se llama<br>*efecto pratfall*</h2><p>Si sos bueno en lo tuyo, admitir un error te hace más humano y caés mejor.</p><p>Si no sos bueno, te _hunde_. Por eso primero arreglaron la pizza.</p><p class="s">Aronson, Willerman y Floyd, 1966</p>',.7),
s('K','<h2>Hacelo en *tu negocio*</h2>'+ol('Buscá la crítica que más te repiten','Arreglala de verdad','Contá cómo era antes, qué cambiaste y mostralo')),
s('x-vidriera','<h1>¿Qué es lo que más te _critican_?</h1><p>Dejalo en los comentarios y pensamos juntos cómo contarlo.</p>',.68)]
C['boton']=[
s('x-tarjeta','<h1>El botón que le costaba 300 millones a una _tienda online_</h1><p>Y capaz que la tuya también lo tiene.</p>',.6),
s('K','<h2>Elegías todo, ibas a pagar y aparecía *esto*</h2><div style="background:#fff;padding:54px 60px;width:760px;box-shadow:0 14px 40px #0002;display:grid;gap:26px;justify-items:center"><div class="in">Tu email</div><div class="in">Tu contraseña</div><div class="bt" style="background:#1b1c1e;color:#fff;width:100%">Registrarse</div></div><p>Para comprar, primero había que hacerse una cuenta.</p>'),
s('N','<h2>Lo que hicieron fue *cambiar el botón*</h2><div class="bt" style="border:3px solid #fff6;color:#fff8;text-decoration:line-through">Registrarse</div><div class="bt" style="background:#fff;color:#1b1c1e">Continuar</div><p>Y una aclaración: no hace falta tener cuenta para comprar.</p>'),
s('x-deposito','<div class="n">+45 %</div><h2>de ventas</h2><p>Y 300 millones de dólares más<br>en el primer año.</p><p class="s">Lo contó Jared Spool, especialista en experiencia de usuario, en 2009. No dijo qué tienda era.</p>',.66),
s('x-compu','<h2>Eso se llama *fricción*</h2><p>Cada cosa que le pedís al cliente antes de pagar es una oportunidad para irse.</p><p>No le faltan ganas de comprar.<br>Le _sobran pasos_.</p>',.68),
s('K','<h2>Entrá a tu tienda desde el celu y *comprá algo*</h2>'+ol('¿Te deja pagar sin crear una cuenta?','¿Te pide sólo lo que necesita para enviarte el pedido?','¿Te ofrece registrarte recién después de pagar?')),
s('x-caja','<h1>¿Cuántos pasos tiene _tu tienda_?</h1><p>Contalos y dejá el número en los comentarios. Mandáselo a alguien que vende online.</p>',.72)]
C['planillacovid']=[
s('x-tablero','<h1>Un Excel dejó afuera _15.841_ casos de covid</h1><p>Pasó en Inglaterra, y tardaron días en darse cuenta.</p>',.62),
s('x-equipo','<h2>Octubre de 2020</h2><p>Los laboratorios mandaban los resultados y Salud Pública los juntaba en planillas.</p><h2>El problema: usaban un formato de Excel *de los 80*</h2>',.7),
s('N','<h2>Cada planilla tenía un *límite de filas*</h2><table class="t">'+F('65.534','caso')+F('65.535','caso')+F('65.536','caso')+F('','afuera','fu')+F('','afuera','fu')+F('','afuera','fu')+'</table><p>Lo que no entraba, no se cargaba.</p><p class="s">Según la BBC. El organismo habló de un “problema técnico”.</p>'),
s('x-oficina','<h2>Los rastreadores de contactos se enteraron *tarde*</h2><p>Eran casos del 25 de septiembre al 2 de octubre. En algunos, el aviso se atrasó hasta una semana.</p>',.7),
s('x-facturas','<h2>Es un *error silencioso*</h2><p>No aparece un cartel rojo. La planilla abre, suma y parece que está todo bien.</p><p>Te enterás cuando _ya es tarde_.</p>',.7),
s('K','<h2>Tres preguntas para *tu planilla*</h2>'+ol('¿Alguien controla que lo que se cargó sea lo mismo que entró?','¿Hay una sola versión o cada uno tiene la suya?','Si falta un dato, ¿te avisa o lo descubrís vos?')),
s('x-reunion','<h1>¿Qué cosa importante depende de _un Excel_?</h1><p>Contanos en los comentarios. Y mandáselo al que maneja la planilla.</p>',.72)]
if __name__=='__main__':
    open(OUT,'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style>'+''.join(x.replace('<section',f'<section data-n="{n}-{i+1}"',1) for n,l in C.items() for i,x in enumerate(l)))
