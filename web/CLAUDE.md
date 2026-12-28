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
- Home (`#pg-home`): intro con partículas que forman la notebook → se abre → pantalla con logo
  SOBRA Studio → pregunta "¿Querés una página web como esta?" → carrusel de servicios (`#web`)
  → laboratorio con S de partículas (`#lab`) → ejemplo edificio (`#ejemplo`) → portadas de trabajos (`#trabajos-home`) → Trabajemos juntos (`#contacto`).
- Páginas por hash: `#desarrollo-web` (`#pg-web`: `#trabajos` = notebook 3D que se abre al llegar; el trabajo se elige con botones, y precios web), `#redes-sociales`
  (`#pg-redes`: cómo trabajamos, estadísticas y planes) y `#quienes-somos` (`#pg-quienes`).
  El link viejo `#servicios` lleva a `#desarrollo-web`.
- Barra superior: logo + Diseño web y sistemas a medida + Estrategia para redes sociales
  (en celular: Web y sistemas + Redes sociales; sin menú hamburguesa).

## Servicios y precios (no inventar otros)
- Landing page: desde USD 250
- Web corporativa: desde USD 450
- E-commerce: desde USD 850 (no detallar medios de pago)
- Sistema a medida: desde USD 2.400 (constructoras de 100 a 1000 empleados)
- Redes sociales: Presencia USD 250/mes · Crecimiento USD 500/mes · Marca completa USD 650 (4 reels) / USD 850 (8 reels, "Mejor valor")

## Marca (manual SOBRA v05)
- Azul #283B96 · Negro #111214 · Blanco #FFFFFF
- Títulos: Archivo Black · Texto: Manrope
- Esquinas rectas. Nunca texto azul sobre negro.
- Botones: blanco sobre negro; azul o blanco sobre blanco.
- Tiene que verse perfecto en celular.

## Pendiente
- Estadísticas de redes (`#estadisticas`): hoy explica qué se mide. Sumar números reales de clientes; no inventarlos.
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

## Viralizaciones (`REELS` en `index.html`, capturas en `redes/`)
- Los números salen de las capturas de Instagram que pasó Valentín. No redondear hacia arriba ni inventar datos que falten.
- El reel de 3.177.384 es el mismo que figuraba con 2.201.531, y el de 723.382 parece ser el de 399.569: usar solo la última captura, no sumarlos.
- Los totales de `#estadisticas` son la suma de los 6 reels: si cambia `REELS`, recalcularlos.
- No se nombra al cliente hasta tener su permiso.
