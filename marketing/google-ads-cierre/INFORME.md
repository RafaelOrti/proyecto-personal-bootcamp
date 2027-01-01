# Google Ads de Codeintime · del 9 al 18 de septiembre de 2026

Campaña **pausada por Rafa el 18-sep**. Se decide invertir en comerciales en
lugar de en anuncios. Este documento guarda todo lo aprendido para no repetir
el trabajo si algún día se retoma.

Cuenta **162-251-8917** (codeintime.dev@gmail.com). Las tres campañas quedan
**en pausa, no eliminadas**: la estructura, las palabras clave y las 400+
negativas siguen ahí y se reactivan en un clic.

---

## 1. El resultado, sin adornos

| Campaña | Días | Impresiones | Clics | CTR | Coste/clic | Gasto | Formularios |
|---|---|---|---|---|---|---|---|
| **RRHH** | 15-18 sep (4) | 682 | 22 | 3,23 % | 1,47 € | 32,35 € | **0** |
| **Verifactu** | 14-18 sep (5) | 301 | 19 | 6,31 % | 1,74 € | 33,10 € | **0** |
| **Facturas** | 9-18 sep (10) | 385 | 12 | 3,12 % | 2,14 € | 25,63 € | **0** |
| **TOTAL** | | **1.368** | **53** | 3,87 % | 1,72 € | **91,08 €** | **0** |

De los 3.000 € presupuestados se gastaron **91,08 €**. No se llegó ni al 4 %.

**Conclusión honesta sobre la muestra**: 53 clics es MUY POCO para concluir que
el canal no funciona. Con una conversión normal en software B2B (2-5 %), lo
esperable con 53 clics era **1 o 2 formularios**; salieron 0. Está por debajo de
lo esperado, pero dentro de lo que el azar explica. Lo que sí quedó demostrado
es otra cosa, y es lo importante: **la mayoría de esos 53 clics no eran
compradores** (ver punto 3).

## 2. Lo que se construyó (sigue ahí, reutilizable)

**Tres campañas de búsqueda**, solo España, en español, con puja «maximizar
clics» y horario de 7:00 a 23:00 hora española.

| Campaña | Presupuesto total | Fechas | Grupos de anuncios |
|---|---|---|---|
| Facturas - Búsqueda - ES | 300 € | 9 sep → 31 oct | Grupo 1 (35 kw activas), Herramienta (15), IA (5) |
| Verifactu - Búsqueda - ES | 1.000 € | 14 sep → 12 dic | Campaña |
| RRHH - Búsqueda - ES | 1.000 € | 15 sep → 4 dic | RRHH - A medida (35 kw activas, 8 pausadas) |

**Anuncios**: uno adaptable por grupo, 15 títulos y 4 descripciones cada uno.
Textos guardados en `../ads-conversiones/anuncios-grupos-facturas.json`.
Eficacia: Facturas «Buena», Verifactu «Media», RRHH «Baja» (quedó sin mejorar).

**Extensiones**: 4-5 enlaces de sitio por campaña, textos destacados, y en
Verifactu una cuenta atrás a la fecha legal.

**Negativas acumuladas** (lo más valioso de todo el trabajo):
Facturas **130**, Verifactu **175**, RRHH **101**. Cubren tres familias:
marcas de la competencia, búsquedas informativas y hardware/papel.

**Seguimiento de conversiones**: etiqueta AW-18432025507 instalada y
verificada de punta a punta el 15-sep. Funciona: cuando alguien envía el
formulario, la conversión se registra.

## 3. Lo que de verdad enseñó esto (vale más que los 91 €)

### Los anuncios traían a quien no puede comprar

De las primeras 78 impresiones de Facturas, **más de 60 eran marcas de la
competencia** (contasimple 24, mifacturae 10, billtonic, kabilio, selfconta,
abakkus, classicconta, factucont…) o basura pura («ecosystems b2b eiffage»,
«simulador artistamente», «claude para contables»). El único clic pagado de esa
tanda (2,49 €) fue «kit digital software facturacion», y **Kit Digital no lo
podemos dar siendo LLC americana**.

En RRHH, su primer día, de 7 clics desglosados:
- «control de presencia seneca» → **profesores** buscando el portal de la Junta
- «control horario usal», «chronos unizar», «ayto control presencial» →
  **empleados públicos** buscando dónde fichan ellos
- «registro diario de jornada para imprimir», «hoja fichaje trabajadores»,
  «hojas para fichar» → gente que quiere **una hoja de papel**

Ni uno era una empresa buscando software. En Verifactu, 2 de los 6 primeros
clics fueron «caja registradora verifactu precio»: no vendemos cajas.

### Los mercados son muy distintos entre sí

Datos del Planificador de Palabras Clave (14-sep, España, español):

| Producto | Búsquedas comerciales/mes | Al día |
|---|---|---|
| RRHH / control horario | **37.630** | 1.254 |
| Facturas / OCR contable | **890** | 30 |

**Facturas se lanzó sobre el mercado más pequeño de los tres**: 42 veces menor
que RRHH. Su techo físico de gasto eran ~3 €/día aunque le dieras más
presupuesto. Fue un error de elección inicial, corregido tarde.

Verifactu tuvo el mejor CTR con diferencia (**6,31 %**) y el clic más barato
después de RRHH. Es el único producto con **fecha legal forzosa**: 1 de enero
de 2027 para sociedades, 1 de julio de 2027 para autónomos. Si algún día se
retoma algo, es por ahí.

### La web no era el problema

Medida en móvil con 4G lento y CPU 4x más lenta:
LCP 834 ms · CLS 0 · interacción más lenta 48 ms. Todo en verde.

El comportamiento de los 53 visitantes (analítica propia sin cookies):
- **94 % entraba desde el móvil**
- Mediana de permanencia: **5 segundos**
- Bajaban de media al **8 % de la página**
- **67 % se iba en la primera pantalla**
- **30 de 65 vieron el formulario. Ninguno escribió una sola letra.**

Que nadie empiece siquiera a escribir, teniendo la web rápida y el formulario a
la vista, encaja con una sola explicación: **venían buscando otra cosa**.

### Un fallo grave que se descubrió por el camino

Los avisos de formulario **llegaban sin la dirección del cliente**. La plantilla
de EmailJS pinta `{{from_name}}`, no `{{user_name}}`, que era lo que enviaba la
web. Si hubiera entrado un lead real durante los primeros días, habría llegado
un correo **al que no se podía contestar**. Arreglado el 15-sep en los cuatro
formularios (portada, producto, tarjeta rápida y candidaturas de empleo).

## 4. Cambios hechos en la web por culpa de esto (se quedan)

- **Tarjeta de captación en la primera pantalla** de cada página de producto.
- Su promesa cambió el 15-sep de «Te damos un precio cerrado + videollamada de
  20 minutos» a **«¿Cuánto costaría en tu caso?» + respuesta por escrito, sin
  llamadas**. Con el cambio, la permanencia subió de 5 a 14 segundos (solo 5
  visitas, muestra mínima).
- Se quitó del bloque de precio de RRHH la frase que mandaba al cliente a la
  competencia («si sólo necesitas fichar, te sale más barato una herramienta ya
  hecha, y te diremos cuál»).
- Rendimiento: el vídeo de portada de 27 MB y la foto de RRHH eran los cuellos
  de botella. LCP de RRHH: 4.152 → 2.404 ms.
- Analítica propia sin cookies, que es lo que permitió ver todo lo anterior.

## 5. Si algún día se retoma

1. **Solo Verifactu.** Es el único con dolor real, fecha legal y buen CTR.
2. **Nunca palabras genéricas.** Solo frases con *software, sistema, app,
   programa, empresa*. «control horario» a secas trae profesores.
3. **Las negativas ya están puestas.** No hay que rehacer ese trabajo.
4. **Presupuesto mínimo de prueba: 300-500 €** y fecha de juicio a 6 semanas.
5. **No mirar los datos a diario.** Con menos de 100 clics no se decide nada, y
   Google reporta con 12 horas de retraso.

## 6. Cómo volver a entrar en la cuenta

Chrome con el perfil copiado y puerto de depuración. Dos detalles que costaron
descubrir:
- Hay que pasar **`--password-store=gnome-libsecret`** o las cookies copiadas no
  descifran.
- Hay que copiar **el directorio `Network/` entero** del perfil, no solo el
  fichero `Cookies`.
- **Crear anuncios** pide «Confirma que eres tú»; nunca pulsar «Saltar» (cierra
  la sesión y descarta el cambio), el botón bueno es «Confirmar». Presupuestos,
  fechas, palabras clave, negativas y pausas **no** piden identidad.
- **Desde el 21-sep-2026 Google ya no deja saltarse ese paso**: conviene activar
  la verificación en dos pasos en codeintime.dev.

## 7. Documentos relacionados

- `../ads-conversiones/` — textos de anuncios, subida de conversiones, README
- `../analitica-web/informe.sh` — analítica de la web con diagnóstico automático
- `../keyword-planner-*.json` — volúmenes de búsqueda por producto (14-sep)
- `../campanas/` — correo en frío, que es el canal que continúa
