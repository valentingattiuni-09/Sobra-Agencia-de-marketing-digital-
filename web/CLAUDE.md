# SOBRA Studio — web inmersiva

Sitio de una sola página: HTML, CSS y JS están en `index.html`. Los videos de trabajos van aparte,
en `trabajos/` (un .mp4 y un .jpg de portada por proyecto). Al publicar hay que subir las dos cosas.
Las imágenes (logo, S de aerosol) y el modelo 3D de la MacBook están embebidos en base64
dentro del archivo. No los borres ni los reescribas: editá solo el texto, el CSS y el JS.

## Librerías (por CDN)
- three.js r147 + GLTFLoader + meshopt_decoder (jsdelivr)
- GSAP 3.12.5 + ScrollTrigger (cdnjs)
- Lenis 1.1.13 (jsdelivr)

## Estructura
- Home (`#pg-home`): intro con partículas que forman la notebook → se abre → pantalla con logo
  SOBRA Studio → pregunta "¿Querés una página web como esta?" → carrusel de servicios (`#web`)
  → laboratorio con S de partículas (`#lab`) → ejemplo edificio (`#ejemplo`) → trabajos en video (`#trabajos`) → Trabajemos juntos (`#contacto`).
- Páginas por hash: `#servicios` (`#pg-servicios`) y `#quienes-somos` (`#pg-quienes`).
- Barra superior: logo + Servicios + Trabajemos juntos (sin menú hamburguesa).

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
- WhatsApp: todos los botones usan el número de prueba 5490000000000 → reemplazar por el real
  (buscar y reemplazar `5490000000000` y el texto `+54 9 XXXX XXX-XXXX`).
- El crédito del modelo de la MacBook (CC BY 4.0) tiene que seguir visible en algún lugar.

## Publicar
`npx vercel` (prueba) y `npx vercel --prod` (definitivo).
