# Logo de Codeintime — propuestas (15-sep-2026)

Motivo: el logo actual de la web es un monograma "CT" que no se entiende (¿CD? ¿CT?)
y no dice de qué empresa es. Para eventos hace falta un logo que lleve el nombre
completo, con la estética de la web (azul #1a73e8, gris #202124, tipografía Roboto Bold).

Abre `previsualizacion.html` en el navegador (o mira `previsualizacion.png`) para ver
las tres propuestas en claro, en azul, en oscuro y a tamaño de cabecera (32 px).

## Propuestas

- **A · C abierta con chevrón + Codeintime** (`propuesta-A/`). La marca es una C
  (la inicial, y la esfera de un reloj) con un `>` de código que apunta hacia la
  abertura: avanzar, entregar a tiempo. La palabra lleva "in" en azul para que se lea
  Code · in · time. Es la más completa: tiene marca para favicon y redes.
- **B · Solo palabra** (`propuesta-B/`). "Codeintime" en gris con los puntos de las
  dos íes convertidos en anillos azules. Máxima legibilidad en eventos; el icono
  (anillo) es flojo por sí solo.
- **C · Ficha azul + Codeintime** (`propuesta-C/`). Icono tipo app (cuadrado
  redondeado azul) con la C y manecillas de reloj en blanco, y la palabra en gris.
  Es la más parecida a cómo está hoy la cabecera (icono + texto).

## Archivos por propuesta

Cada archivo existe en **SVG** (vector, para imprenta, roll-ups y la web) y **PNG**
con fondo transparente (2400 px de ancho; iconos 1024×1024).

| Sufijo | Uso |
|---|---|
| `-horizontal` / `-palabra` | versión principal sobre fondo blanco o claro |
| `-apilado` | marca arriba y palabra debajo, para cuadrados (redes, roll-up estrecho) |
| `-icono` | solo la marca: favicon, avatar, app |
| `-negativo` | blanco sobre azul, con el fondo azul incluido |
| `-blanco` | todo en blanco SIN fondo, para ponerlo sobre fotos o fondos oscuros |
| `-mono` | todo en negro, para impresión a una tinta, sellos, grabado |

El texto está convertido a trazados: los SVG no dependen de tener Roboto instalada.

## Regenerar o retocar

`_generador/gen_logo.py` dibuja todo (colores, grosores, separaciones están al
principio y en cada función). Necesita Python con `fonttools` y `uharfbuzz`:

```bash
python3 -m venv venv && venv/bin/pip install fonttools uharfbuzz
venv/bin/python _generador/gen_logo.py salida/
_generador/render_png.sh salida/ salida-png/     # PNG con Chrome sin cabeza
```

## Pendiente (decisión de Rafa)

- Elegir propuesta (A, B o C) o pedir ajustes.
- Sustituir `public/logo.png` y el favicon en la web (`codeintime-web`, rama `prod`),
  y la imagen de Google Ads (`marketing/logo-google-ads-1200.png`).

## Segunda tanda (15-sep-2026, misma tarde): estilo del "CT" actual

Rafa pidió conservar la estética del logo actual (los dos azules #1a9be8 y #0d6fb3,
formas geométricas, remates afilados) pero con "Codeintime" completo y letras de
distinto color. Están en `estilo-ct/` (SVG + PNG transparente) y se ven todas juntas
en `estilo-ct/previsualizacion-estilo-ct.png`. Generador: `_generador/gen_ct.py`.

- ct1 Montserrat, "Code" claro / "in" oscuro / "time" claro, plano.
- ct2 Montserrat con banda oscura diagonal en cada letra (cinta plegada, como el CT).
- ct3 Montserrat, dos azules y corte afilado en la C y la t. ct3b = cinta + corte.
- ct5 Exo 2 (angulosa), dos azules. ct6 Rajdhani mayúsculas (afilada). ct7 Saira "CodeInTime".
- ct8 Montserrat mayúsculas con cinta y cortes: la más parecida al CT.
- ct9 la marca CT actual (PNG incrustado, no vector) + palabra en dos azules.
- ct10 cinta invertida (oscuro arriba, claro abajo).

## Tercera tanda (15-sep-2026): alfabeto geométrico propio, estilo CT

Rafa pidió que TODAS las letras tuvieran el estilo del CT y que el color fuera de
más oscuro (Code) a más claro (time). En `letras-geometricas/` hay un alfabeto
dibujado a mano (`_generador/gen_alfabeto.py`, sin tipografía): anillos con media
luna oscura interior, astas con el remate cortado en diagonal, cuñas de pliegue bajo
barras y arcos, la t con la barra rematada como la T del logo. Variantes g1-g6:
degradado letra a letra (marino→claro, oscuro→claro, marino→celeste), por bloques
(Code/in/time) y todo claro solo con sombras. Para retocar grosor, separación o
profundidad de sombras, cambiar las constantes S, GAP, WEDGE y CRES al principio del script.
