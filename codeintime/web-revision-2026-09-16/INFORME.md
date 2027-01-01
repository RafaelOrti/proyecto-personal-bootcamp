# Revisión de diseño de codeintime.com (16-sep-2026)

Capturas a página completa en `capturas/` (escritorio 1440 px y móvil 390 px) y todas
juntas en `lamina-web.png`. Referencia que pediste: "turingconsulting". El dominio
turingconsulting.com está en venta y turingconsulting.group no resuelve; he tomado
como referencia turing.com, que es la que ya usamos en el rediseño de septiembre.

## Veredicto en tres líneas

El problema no es el nombre. Es que la web parece una plantilla: foto de archivo con
velo blanco, frases de humo ("innovación y excelencia tecnológica"), seis tarjetas de
"por qué elegirnos" que podría firmar cualquiera, y cifras redondas de relleno. Lo
bueno (precios cerrados, la ley con artículo, capturas reales de tus
productos) queda enterrado bajo diez pantallas de portada.

## Lo que está bien

- Estructura clara: menú corto, cada solución con su página, formularios de dos campos.
- Las cuatro soluciones con ley, sanción y precio cerrado. Eso no lo tiene casi nadie y
  es tu diferencia real.
- Capturas reales de Cesto, Contalia y Synchronex en proyectos y en cada solución.
- Coherencia de color (un solo azul) y de tarjetas. Funciona bien en móvil.
- Velocidad ya trabajada el 14 de septiembre.

## Lo que hace que no parezca una consultora seria

1. **Portada genérica.** Foto de archivo de rascacielos (se lee "COHIVE", un coworking
   de Yakarta) con velo blanco; etiqueta "INNOVACIÓN Y EXCELENCIA TECNOLÓGICA"; frase
   "Soluciones tecnológicas innovadoras que transforman ideas en productos escalables y
   de alto impacto". Ninguna dice qué haces, para quién ni por qué creerte. Turing abre
   con una frase de cuatro palabras, fondo oscuro, sin foto de archivo.
2. **Cifras redondas que suenan a plantilla.** "100+ proyectos activos" y "100 %
   entregas a tiempo". Aunque sean ciertas, las cifras redondas y perfectas se leen
   como relleno. Mejor una cifra real y concreta ("37 proyectos entregados desde 2022",
   "última entrega con retraso: ninguna en 2025") o ninguna.
   *Decisión de Rafa (16-sep):* logos, certificaciones y cifras se quedan como están.
3. **Demasiado largo.** La portada mide 9.400 px en escritorio (unas diez pantallas) y
   30.000 px en móvil (más de treinta). Lleva servicios, soluciones, 17 logos, 9
   proyectos, 6 razones, equipo, contacto y certificaciones. Una consultora resuelve la
   portada en cuatro o cinco pantallas y manda al resto a páginas interiores.
4. **Secciones de plantilla.** "¿Por qué elegir a Codeintime?" con "Innovación
   constante", "Visión a largo plazo", "Flexibilidad y adaptabilidad": texto de
   relleno. La rayita degradada azul-violeta bajo el título es el único violeta de la web.
5. **Noticias desfasadas.** GPT-4o "la nueva frontera", Sora, Claude 3.5 Sonnet,
   Gemini 1.5 Pro, con fechas de agosto y septiembre de 2026. Son noticias de 2024 con
   la fecha cambiada. Cualquiera del sector lo ve, y es justo el público al que quieres
   vender IA.
6. **Detalles de acabado.** Mezcla de "su empresa" (portada) y "tu" (resto); títulos con
   Mayúsculas En Cada Palabra al estilo inglés ("Clientes que Confían en Nosotros");
   fotos de archivo de manos y portátiles en las tarjetas de servicios; logo "CT" que no
   se entiende (ya en marcha).

## Sobre el nombre

"Codeintime" no es pueril. Es un nombre descriptivo de estudio de desarrollo, en inglés,
que promete "código a tiempo": una promesa de programador, no de negocio. Tiene dos
pegas reales que ya conocíamos: se confunde con Code On Time y con una Codeintime
ucraniana, y no suena a consultora (Turing, Sngular, Paradigma, Hiberus, Izertis suenan a
firma; Codeintime suena a taller). Cambiarlo ahora cuesta dominio, Ads, correo, LLC y
posicionamiento, y no arreglaría ninguno de los seis puntos de arriba. Mi consejo:
mantenerlo y añadirle un descriptor cuando haga falta ("Codeintime · Ingeniería de
software"). Si algún día se cambia, que sea con una identidad nueva completa, no solo el
nombre.

## Qué haría, por orden

1. ~~Cifras~~: descartado por Rafa, se quedan las actuales.
2. **Portada nueva de cinco pantallas:** titular concreto ("Software a medida para
   pymes que tienen que cumplir Verifactu, la factura electrónica y el registro
   horario"), sin foto de archivo (fondo liso oscuro o una captura de producto), las
   cuatro soluciones con precio, tres proyectos con captura, los clientes y el
   formulario. Equipo, razones y certificaciones se van a "Sobre nosotros".
3. **Noticias:** o se escriben tres actuales o se quita del menú. Mejor quitarlo.
4. **Tono y estilo:** todo en "tú", títulos en minúscula tipo frase, fuera el violeta,
   fuera las fotos de manos.
5. **Identidad:** cuando el logo esté cerrado, aplicarlo a cabecera, favicon y Ads a la vez.

Los puntos 2 a 5 se hacen en un chat aparte sobre el repo de la web, como acordamos,
leyendo antes TRASPASO-WEB.md.
