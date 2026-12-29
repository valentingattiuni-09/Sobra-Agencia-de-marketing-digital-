# Genera serie-01.json (calendario + textos) e index.html (vista para aprobar)
import json,datetime as d,html
INICIO=d.date(2027,1,2)
P=[
("Redes","La etiqueta de IA",
"""Si subís una imagen hecha con IA que parece una foto real, Instagram ahora te pide avisarlo.

Desde el 2 de diciembre, lo realista sin etiqueta puede quedar afuera de las recomendaciones, y si se repite, también la cuenta. Ponerla no te baja el alcance. Lo que es claramente ilustración o un retoque menor no la necesita.

Seguir estos cambios es parte de manejar bien las redes de una marca.

¿Querés que veamos cómo está tu cuenta? Escribinos por mensaje.

#InstagramParaNegocios #RedesSociales #MarketingDigital""",
"Título: ¿La hiciste con IA? Decilo. Dos interruptores comparan: con etiqueta se recomienda igual, sin etiqueta Instagram deja de recomendarla.",
[("Instagram, 2/12/2026 (TechCrunch)","https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/")]),
("E-commerce","181,5 millones de compras",
"""181,5 millones de compras online en Argentina, solo en el primer semestre. Un 21% más que el año anterior.

La gente ya compra así. La pregunta es si cuando busca lo que vendés, encuentra una tienda tuya o la de otro.

Hacemos e-commerce que administrás vos: productos, stock, pedidos, pagos y envíos en un mismo lugar.

Escribinos TIENDA por mensaje y te contamos qué incluye.

Dato: CACE, estudio Mid Term 2026.

#Ecommerce #TiendaOnline #VentasOnline""",
"181,5 millones de compras online en Argentina en el primer semestre de 2026, 21% más que un año antes. Fuente: CACE.",
[("CACE Mid Term 2026 (MDZ)","https://www.mdzol.com/dinero/2026/8/20/el-comercio-electronico-crecio-28-mas-el-primer-semestre-1975163.html"),("CACE, estadísticas","https://cace.org.ar/pages/estadisticas")]),
("Sistemas","WhatsApp cobra por responder",
"""¿Tu empresa atiende por WhatsApp con un sistema o un bot conectado? Esto te toca.

Desde el 1 de octubre, Meta cobra los mensajes de atención de la API. Los primeros 1.000 de cada mes, por número, son gratis. Del 1.001 en adelante se pagan, y sin un medio de pago cargado no se entregan.

Si usás la app gratuita de WhatsApp Business, para vos no cambia nada.

Un sistema bien pensado no manda cinco mensajes para resolver lo que entra en uno. Escribinos SISTEMA y vemos cómo está armado el tuyo.

#WhatsAppBusiness #SistemasAMedida #Pymes""",
"WhatsApp ya cobra por responder. El mensaje 999 y el 1.000 son gratis; el 1.001 se paga. Solo para la API.",
[("Meta, precios oficiales","https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages"),("Twilio","https://help.twilio.com/articles/53100462475931")]),
("Redes","Copia, copia, copia",
"""Repostear lo de otros te llenaba el feed. Ahora te puede sacar de las recomendaciones.

Instagram ya lo hacía con los reels y este año lo extendió a fotos y carruseles: si la mayor parte de lo que publicás es ajeno, dejás de aparecer en Explorar y en las sugerencias. Agregar un marco o nombrar al autor no alcanza. Tener permiso o una licencia, sí.

Lo que funciona es mostrar lo tuyo: tu producto, tu gente, cómo lo hacés. De eso nos ocupamos nosotros.

Escribinos REDES y armamos tu estrategia.

#EstrategiaDeContenido #InstagramParaNegocios #RedesSociales""",
"La palabra COPIA repetida cuatro veces, cada vez más borrosa. Si tu cuenta vive de repostear, Instagram deja de recomendarla.",
[("Instagram para creadores","https://creators.instagram.com/blog/rewarding-original-creators-on-instagram"),("TechCrunch, 30/4/2026","https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/")]),
("E-commerce","El botón obligatorio",
"""Entrá a tu tienda y buscá el botón de arrepentimiento. ¿Está?

En Argentina es obligatorio para quien vende online. Quien compra tiene 10 días corridos para arrepentirse, y el botón tiene que estar a la vista.

En las tiendas que hacemos, los pedidos y los arrepentimientos se gestionan desde el mismo panel.

¿Tu tienda no lo tiene? Escribinos y lo vemos.

#Ecommerce #TiendaOnline #VenderOnline""",
"Tu tienda online necesita este botón: botón de arrepentimiento. Es obligatorio en Argentina, con 10 días corridos para devolver.",
[("argentina.gob.ar, Ley simple","https://www.argentina.gob.ar/justicia/derechofacil/leysimple/boton-arrepentimiento")]),
("Sistemas","La IA y tu stock",
"""Meta ya tiene un agente de IA que contesta por vos en WhatsApp Business. Usa lo que encuentra: tu catálogo, tu perfil, tu web y lo que le cargues.

Ahí está el punto. Si tu stock y tus precios están repartidos entre un cuaderno, una planilla y la memoria de alguien, la IA no lo resuelve.

Primero se ordena la información. Después se automatiza. Hacemos sistemas a medida para que todo eso viva en un solo lugar.

Escribinos SISTEMA y charlamos cómo trabajás hoy.

#InteligenciaArtificial #SistemasAMedida #WhatsAppBusiness""",
"La IA ya atiende tu WhatsApp. ¿Sabe qué te queda en stock? Un chat pregunta por una campera en M y la respuesta es: Dejame ver.",
[("WhatsApp, ayuda oficial","https://faq.whatsapp.com/291930066973116"),("La Nación, llegada a Argentina","https://www.lanacion.com.ar/tecnologia/whatsapp-business-como-funciona-el-agente-de-ia-que-ahora-te-respondera-siempre-y-que-promete-nid24022026/")]),
("Redes","15 minutos",
"""Subiste la historia y viste el error de tipeo. Ya no hace falta borrarla.

Instagram ahora deja editarla durante 15 minutos: texto, música, stickers y dibujos. Conserva las vistas y le aparece la marca de editada. La foto o el video no se pueden cambiar. Si todavía no te aparece la opción, actualizá la app: puede tardar en llegar.

Un error se corrige en 15 minutos. Qué contar cada mes lleva un poco más, y ahí entramos nosotros.

Escribinos REDES y te contamos cómo trabajamos.

#HistoriasDeInstagram #RedesSociales #MarketingDigital""",
"15 minutos para corregir una historia de Instagram. Se puede cambiar texto, música, stickers y dibujos, no la foto o el video.",
[("Gizmodo","https://gizmodo.com/instagram-now-lets-you-edit-stories-you-already-posted-2000841943")]),
("E-commerce","El descuento que no pusiste",
"""Un cliente te reclama un 20% que vos no anunciaste. Puede haber salido de tu propia web.

Meta puede detectar códigos de descuento en tu tienda y mostrarlos en tus anuncios. Si te aparece, se revisa en Commerce Manager, en Configuración, Offer merchandising, opción Detected offers. No está en todas las cuentas.

Tu tienda y tus anuncios tienen que decir lo mismo. Cuando se piensan juntos, eso pasa.

Escribinos TIENDA y revisamos la tuya.

#MetaAds #Ecommerce #PublicidadDigital""",
"¿Quién puso ese descuento en tu anuncio? Un cupón de 20% encontrado en tu web. Se revisa en Commerce Manager, Detected offers.",
[("Jon Loomer","https://www.jonloomer.com/meta-ads-promotions-email-sign-up-offers/"),("PPC Land","https://ppc.land/meta-can-add-website-offers-to-copied-ads-even-with-promotions-turned-off/")]),
("Sistemas","No entra en una planilla",
"""La planilla servía cuando eran diez clientes.

Este es uno de los sistemas que hicimos: reservas, cobros y gastos en una sola pantalla, desde la compu o el celular. Los números que ves son de ejemplo.

Lo armamos según cómo trabaja cada empresa: primero nos juntamos, vemos qué se pierde en el camino y definimos qué conviene ordenar.

Escribinos SISTEMA y contanos qué tenés hoy en el aire.

#SistemasAMedida #GestionDeNegocios #Pymes""",
"Tu negocio no entra en una planilla. Pantalla de un sistema de gestión hecho por SOBRA, con datos de ejemplo.",
[("Trabajo propio, publicado en la web de SOBRA",None)]),
]
D=["lunes","martes","miércoles","jueves","viernes","sábado","domingo"]
E={"Redes":"r","E-commerce":"e","Sistemas":"s"}
out=[];cards=""
for i,(f,n,c,a,s) in enumerate(P):
    dia=INICIO+d.timedelta(2*i); img=f"posts/0{i+1}.png"
    out.append(dict(foco=f,nombre=n,publish_at=f"{dia}T20:00:00",timezone="America/Argentina/Buenos_Aires",content_type="IMAGE",imagen=img,caption=c,alt_text=a,fuentes=[x for x in s]))
    fu=", ".join(f'<a href="{u}">{html.escape(t)}</a>' if u else html.escape(t) for t,u in s)
    cards+=f'''<article id="post-{i+1}"><img src="{img}" width="1080" height="1350" alt="{html.escape(a)}"><div><p class="m">{D[dia.weekday()].capitalize()} {dia.day} de enero, 20:00 · {f}</p><h3>{html.escape(n)}</h3><p class="c">{html.escape(c)}</p><p class="m">Fuentes: {fu}</p></div></article>'''
json.dump(out,open("serie-01.json","w"),ensure_ascii=False,indent=1)
grid="".join(f'<a href="#post-{i}"><img src="posts/0{i}.png" alt="Ver post {i}"></a>' for i in range(1,10))
open("index.html","w").write(f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Serie 01 de SOBRA</title>
<meta name="claude:search" content="Vista de aprobación de nueve posts estáticos de Instagram de SOBRA Studio, con imagen, texto, fecha y fuentes. Grilla azul, negra y blanca y calendario de contenido cada dos días.">
<meta name="viewport" content="width=device-width"><style>
@font-face{{font-family:AB;src:url(assets/archivo-black.woff2)}}@font-face{{font-family:M;font-weight:500;src:url(assets/manrope-500.woff2)}}@font-face{{font-family:M;font-weight:700;src:url(assets/manrope-700.woff2)}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:#111214;color:#fff;font:500 16px/1.55 M,sans-serif;color-scheme:dark}}
main{{max-width:1240px;margin:auto;padding:40px 16px 80px}}img{{display:block;width:100%;height:auto}}a{{color:inherit}}
h1,h2{{font:400 clamp(34px,5vw,52px)/1 AB,sans-serif;letter-spacing:-.04em;text-transform:uppercase;margin:0 0 16px}}h2{{font-size:32px;margin-top:80px}}h3{{font:700 24px/1.2 M,sans-serif;margin:4px 0 14px}}
.top{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center}}.g{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3px}}
.f{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}}.f div{{padding:24px}}.f p{{margin:0}}.e{{background:#283B96}}.r{{background:#fff;color:#111214}}.s{{background:#24262b}}
article{{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);gap:40px;padding:32px 0;border-top:1px solid #ffffff24}}.c{{white-space:pre-line;max-width:62ch}}.m{{color:#ffffffa8;font-size:14px;margin:0}}
@media(max-width:760px){{.top,.f,article{{grid-template-columns:minmax(0,1fr);gap:24px}}.f{{gap:0}}}}</style></head><body><main>
<div class="top"><div><h1>Nueve posts, listos para tu ok</h1><p>Del 2 al 18 de enero de 2027, cada dos días a las 20:00 de Argentina. Las fechas son una propuesta: todavía no hay nada programado.</p><p>Tocá un post para ver su texto y sus fuentes.</p></div><div class="g">{grid}</div></div>
<h2>Los tres estilos</h2><div class="f"><div class="r"><h3>Manejo de redes</h3><p>Blanco con la S en aerosol. Cuenta qué cambió en Instagram y qué hacer. Tono de aviso entre colegas. Llama a escribir REDES.</p></div><div class="e"><h3>E-commerce</h3><p>Azul pleno con un objeto o un número enorme. Habla de ventas, clientes y tienda. Llama a escribir TIENDA.</p></div><div class="s"><h3>Sistemas a medida</h3><p>Negro con retícula e interfaces. Muestra el desorden de todos los días y cómo se ordena. Llama a escribir SISTEMA.</p></div></div>
<h2>Post por post</h2>{cards}</main></body></html>''')
assert all(len(o["caption"])<2200 for o in out)
