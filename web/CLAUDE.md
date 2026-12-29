# SOBRA Studio — web inmersiva

Sitio de una sola página: HTML, CSS y JS están en `index.html`. Los videos de trabajos van aparte,
en `trabajos/` (por proyecto: `-pantallas.mp4`, `-pantallas.jpg`, `-portada.jpg`, y el video completo `.mp4` con su `.jpg`). Al publicar hay que subir las dos cosas.
Las imágenes (logo, S de aerosol) y el modelo 3D de la MacBook están embebidos en base64
dentro del archivo. No los borres ni los reescribas: editá solo el texto, el CSS y el JS.

## Librerías (por CDN)
- three.js r147 + GLTFLoader + meshopt_decoder (jsdelivr)
- GSAP 3.12.5 + ScrollTrigger (cdnjs)
- Lenis 1.1.13 (jsdelivr)

## Estructura
- Home (`#pg-home`), en este orden (pedido de Valentín: que elijan rápido):
  1. `#intro`: una sola pantalla que se reproduce sola, sin scroll: partículas → notebook que se abre → logo → pregunta. Es un video grabado a 60 fps de la escena 3D (`intro/compu.mp4` horizontal, `intro/celular.mp4` vertical); los textos van en HTML por encima y siguen los tiempos de `GUION`. Si el video no puede reproducirse, corre la escena 3D en vivo (`laptopScene`). Si se cambian los tiempos de `GUION` antes del segundo 9, hay que volver a grabar los videos.
     Los otros 3D de la home cargan recién al terminar la intro (`tarde` / `soltar`), para que no la traben.
     Al terminar aparece el aviso `#baja` ("Deslizá para elegir"); en celular el WhatsApp flotante espera a que pase la intro.
  2. `#elegir`: Web y sistemas / Redes sociales. El botón atrás del navegador vuelve acá.
  3. `#lab`: quiénes somos y cómo trabajamos, con la S de partículas y scroll. Los mensajes son los `.msg` (rótulo en `data-l`, texto en `data-p`).
  4. `#contacto`.
- Cada rama es una home propia y las dos arrancan igual: hero → "Nosotros" (`#web-nosotros`, `#redes-nosotros`) → ejemplos. El edificio 3D (`#ejemplo`) está en `#pg-web`.
- La clase `.sub` es solo de la barra de secciones: no reutilizarla en textos.
- Páginas por hash: `#desarrollo-web` (`#pg-web`: `#trabajos` = notebook 3D que se abre al llegar; el trabajo se elige con botones, y precios web), `#redes-sociales`
  (`#pg-redes`: cómo trabajamos, estadísticas y planes) y `#quienes-somos` (`#pg-quienes`).
  El link viejo `#servicios` lleva a `#desarrollo-web`.
- Barra superior: logo + Diseño web y sistemas a medida + Estrategia para redes sociales
  (en celular: Web y sistemas + Redes sociales; sin menú hamburguesa).

## Servicios y precios (no inventar otros)
- Landing page: desde USD 250
- Web corporativa: desde USD 450
- E-commerce: desde USD 850
- Sistema a medida: desde USD 2.400
- Qué incluye cada servicio web: texto aprobado por Valentín, en `#web-precios` (`.serv`).
- Redes sociales: Presencia USD 250/mes · Crecimiento USD 500/mes · Marca completa USD 650 (4 reels) / USD 850 (8 reels, "Mejor valor")

## Marca (manual SOBRA v05)
- Azul #283B96 · Negro #111214 · Blanco #FFFFFF
- Títulos: Archivo Black · Texto: Manrope
- Esquinas rectas. Nunca texto azul sobre negro.
- Botones: blanco sobre negro; azul o blanco sobre blanco.
- Tiene que verse perfecto en celular.

## Pendiente
- Estadísticas de redes (`#estadisticas`): totales reales de los 6 reels y qué se mide. No inventar números.
- WhatsApp: todos los botones usan el número de prueba 5490000000000 → reemplazar por el real
  (buscar y reemplazar `5490000000000` y el texto `+54 9 XXXX XXX-XXXX`).
- El crédito del modelo de la MacBook (CC BY 4.0) tiene que seguir visible en algún lugar.

## Publicar
`npx vercel` (prueba) y `npx vercel --prod` (definitivo).

## Escena de trabajos (`worksScene`)
- Cada `trabajos/<proyecto>-pantallas.mp4` mide 1516x704 y trae las dos pantallas juntas, sin fondo:
  notebook a la izquierda (1190 px de ancho, 604 de alto; Animal Breathwork 654) y celular a la derecha (320x704, desde x=1196).
- Para sumar un trabajo: agregar sus cinco archivos, un `<article class="tr-panel" data-work="proyecto">` y un botón más en `.tr-tabs` (mismo orden).
- No volver a mostrar los videos sobre fondo claro: van dentro de la notebook, sobre negro. El video completo se abre aparte con "Ver video completo" (`#trVer`).
- Sin WebGL, o abriendo el archivo con doble clic, se ve la versión quieta (`.plano`).

## Navegación dentro de las secciones
- El scroll inmersivo es solo del inicio. En `#pg-web` y `#pg-redes` el scroll es libre (Lenis no actúa ahí): no sumar escenas que atrapen el scroll.
- Cada página tiene su barra fija (`.sub`); los botones apuntan a un id con `data-ir`. Si se suma una sección, sumar su botón.

## Viralizaciones (`#viralizaciones`, capturas en `redes/`)
- Se muestran las capturas reales de Instagram, enteras y a la vista. No reemplazarlas por gráficos propios ni esconderlas detrás de un botón (pedido de Valentín).
- Las capturas van enteras, sin recortes: se probó recortarlas y a Valentín no le gustó. Tampoco se retocan (ni fechas ni números).
- La de 2.201.531 es el mismo reel que llegó a 3.177.384: mantener esa aclaración y no sumarla a los totales.
- Los totales de `#estadisticas` suman 6 reels distintos. Si se agrega uno, recalcularlos.
- No se nombra al cliente hasta tener su permiso.
- No decir cuántas personas son en el equipo ("un equipo de especialistas") ni usar "3 millones" como titular: a Valentín le suena a techo.
