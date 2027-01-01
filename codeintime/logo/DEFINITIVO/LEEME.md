# Logo definitivo de Codeintime (16-sep-2026)

La marca CT **de la web actual** arriba, con un único retoque pedido por Rafa: la zona
oscura de la C va en un solo azul oscuro plano (#0e72b2) desde el centro hasta el remate
derecho, sin las facetas del original; la zona algo más clara de la izquierda (donde la
cinta gira), la cara clara y la T quedan tal cual (`comparativa-antes-despues-sombra-C.png`). Debajo, "Codeintime" en ese
mismo azul oscuro, en Montserrat ExtraBold.

Fuente: `ORIGINAL-ct-web-500.png` (el `public/logo.png` de la web, 500 px, con
transparencia real). Existen otras dos versiones del CT (Descargas 1024 px y Google Ads
1200 px) que NO son iguales: la cinta de la C y los remates cambian; se ven lado a lado en
`comparativa-web-vs-descargas.png` y `comparativa-versiones-ct.png`. Rafa eligió la de la
web. No existe versión vectorial del CT.

Para llegar a 4000 px desde 500 px: se usa la transparencia del PNG como silueta, se
escala x4 con el color corregido en el borde y se recorta el contorno nítido. Los pliegues
interiores quedan como en el original (algo suaves si se mira al 100 % a 4000 px; es el
límite de una fuente de 500 px).

| Archivo | Para qué |
|---|---|
| `codeintime-logo.png` | **El logo**, 4000 px de ancho, fondo transparente. Es el que se envía. |
| `codeintime-logo-fondo-blanco.png` | El mismo con fondo blanco. |
| `codeintime-logo-negativo.png` | Blanco sobre azul, fondo incluido. |
| `codeintime-logo-blanco.png` | Blanco sin fondo, para fotos y fondos oscuros. |
| `codeintime-logo-mono.png` | Negro a una tinta. |
| `codeintime-marca-ct-sola.png` | Solo el CT, 2000 px, fondo transparente. |
| `*.svg` | Mismas composiciones; palabra vectorial, marca incrustada como imagen. |

Generador: `../_generador/gen_raster_final.py` (variables `CT_SRC` fuente, `CT_ESC` escala,
`CT_FLAT=0` sombras originales, `1` toda la zona oscura plana, `2` la actual; `CT_LIGHT=1` cara clara plana al azul de la T #199aeb). Descartes en `../descartado-*/`.
