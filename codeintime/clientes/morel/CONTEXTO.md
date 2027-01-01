# Morel (antes MJMorell Outsourcing)

> Oportunidad **activa y grande**. Interiorismo y mobiliario a medida de gama alta.
> Web: https://morel.art · Creado: 2026-08-06.

## 1. Quién es

Empresa de interiorismo, mobiliario y piezas a medida (iluminación, mobiliario, espejos,
señalética, panelados, tiradores, mallas — unas **100 referencias**).

El año pasado hicieron un **rebranding completo**: de MJMorell Outsourcing a Morel — web,
logo, imagen corporativa, paleta, tipografías y concepto visual. Está bien resuelto y **no
se toca**: cualquier trabajo parte de respetarlo.

**Referencias de proyecto:** Four Seasons Madrid, ZEM Altea, Ushuaia, Sotogrande,
Conde de Aranda. Son referencias que abren puertas.

**Interlocutores:**
- **Pablo** — `pablo@morel.art` · interlocutor principal, también en Jovempa
- **María José Morell** — `mariajose@morel.art` · en copia en todo

## 2. Cómo llegó

Por **Ari** ([`../ari/CONTEXTO.md`](../ari/CONTEXTO.md)), vía **Jovempa**. Primer contacto
por WhatsApp el 27-07-2026. Es la primera oportunidad real que produce ese canal.

## 3. Qué quiere el cliente

**Objetivo:** internacionalización. Mercados: **Japón (prioridad), Emiratos, Arabia Saudí,
Reino Unido, Marruecos y Miami**.

**Fecha crítica: feria de Tokio en NOVIEMBRE 2026.** Todo lo urgente cuelga de ahí.

1. Incorporar **todo el catálogo** a la web como escaparate — sin venta online y **sin
   precios**. Referencias que dio él: bocadolobo.com/en/products y coleccionalexandra.com.
   "Simple y elegante."
2. Generar tráfico y visibilidad para captar clientes potenciales.
3. Campaña de marketing para Tokio (**no la hacemos nosotros**, ver §6).

## 4. Diagnóstico enviado (correo del 29-07-2026)

Auditoría de la web en contexto internacional:

1. Servidor compartido en España, sin red global → lento desde Japón y Emiratos, y Google
   penaliza.
2. Catálogo entero dentro de **dos PDF, uno de 33 MB** → invisible para Google.
3. Ninguna pieza tiene página propia (buscar "tirador de latón a medida" no lleva a ellos).
4. Los proyectos tampoco: solo ocho imágenes en una galería, sin página ni texto.
5. Google solo conoce **ocho páginas** por idioma.
6. El PDF de 33 MB desde un móvil en Japón es inviable — justo el visitante de la feria.
7. Dependencia de varios plugins de terceros → riesgo de disponibilidad.
8. Idiomas insuficientes: hoy ES/EN/JA. Falta **árabe** (Arabia Saudí, y suma credibilidad
   en Emiratos) y **francés** (idioma de negocio en arquitectura en Marruecos).

**Respuesta de Pablo (30-07):** de acuerdo, quiere empezar "ya o en septiembre" y **pide
presupuesto de todo lo hablado**.

## 5. Presupuesto propuesto

**Enfoque técnico:** rehacer el front respetando el diseño actual (Next.js + CMS headless),
no parchear el WordPress. Con 100 referencias, 5 idiomas y árabe en RTL, seguir sobre
plugins cuesta más en mantenimiento que hacerlo bien.

### Estimación de horas

| Partida | Horas |
|---------|-------|
| Arquitectura, infraestructura global (CDN), entornos, despliegue | 40–60 |
| Catálogo: modelo de datos, listado con filtros, plantilla de ficha | 60–80 |
| Carga y estructuración de ~100 referencias | 40–60 |
| Páginas de proyecto (5–8 con texto y galería) | 25–35 |
| SEO técnico: indexación, sitemaps, datos estructurados, hreflang | 25–35 |
| Idiomas: francés + árabe con RTL (la partida cara) | 40–60 |
| Rendimiento, imágenes, sustituir los PDF | 15–25 |
| QA, formación y documentación | 25–35 |
| **Total** | **270–390 h** |

### Precio DECIDIDO por Rafa (2026-08-10)

| Concepto | Importe |
|----------|---------|
| **Fase 1** — precio de entrada a la cuenta | **4.000 €** |
| **Mantenimiento** | **300 €/mes** |
| Fase 2 (catálogo completo + árabe y francés) | Sin cerrar, post-feria |

**Alcance que SÍ cabe en 4.000 € (~70–90 h) — acotarlo por escrito o pedirán todo:**
infraestructura global con CDN, rendimiento, SEO técnico e indexación, retirada de los PDF,
y las piezas y proyectos principales con página propia.
**Fuera:** las 100 fichas de catálogo, el árabe con RTL y el francés → Fase 2.

**Mantenimiento (300 €/mes):** hosting, CDN, actualizaciones, copias, monitorización y
disponibilidad. **Los cambios y el contenido nuevo van aparte**, salvo cosas pequeñas.

### Precio de mercado, para referencia

Estimación original antes de la decisión de Rafa: **21.000 – 27.000 €** por el alcance
completo del correo (270–390 h), en dos fases de 12.000–15.000 € y 9.000–12.000 €, con
mantenimiento de 400–600 €/mes. Comparar con los mandatos previos (`../../consultoria.md`
§3): gestión de eventos 15.510 € y facturas con IA 15.255 €.

> **Argumentario acordado para presentar los 4.000 €** (10-08): anclar en "esto en el
> mercado está en 10–12 mil euros", y justificar el precio por (1) base ya construida de
> otros proyectos, (2) que queda reaprovechable para lo que venga —catálogo 3D, más
> idiomas— y (3) que es la primera colaboración y interesa entrar bien.
>
> ⚠️ **NO decir "conozco a alguien más profesional que cobra 10k".** Afirma delante del
> cliente que lo bueno cuesta 10.000 y que lo nuestro no lo es; con presupuesto y feria en
> noviembre, Pablo puede pedir ese contacto y se pierde la cuenta. El ancla de los 10–12k
> se usa como valor de lo entregado, nunca como comparación con un tercero mejor.
>
> ⚠️ **Riesgo del precio bajo:** los 4.000 € anclan la relación entera — la Fase 2, el 3D y
> el catálogo 3D (7.000–12.000 €) se negociarán desde ahí. Presentarlo explícitamente como
> **precio de primera colaboración** para poder subir después.

### Exclusiones obligatorias del presupuesto

1. **Producción de contenido**: textos y fotos de las 100 referencias los entrega Morel.
   Si los redactamos nosotros, partida aparte. Es donde más se desvían estos proyectos.
2. **Traducciones profesionales** a árabe y francés: aparte, o como coste con el +30%.
   Nosotros entregamos el sistema multiidioma, no la traducción.
3. **Marketing y publicidad**: ya excluido por escrito en el correo del 29-07.

## 6. Marketing (fuera de alcance)

Rafa pasó a Pablo dos contactos para la campaña de Tokio: **Melina Germinario** y **Radha**
(05-08). Pablo habla con ellas directamente. Sin comisión pactada.

## 7. Infografía 3D — hotel de Casablanca

Pablo la necesita **para finales de septiembre**. Es subcontrata, no lo hacemos nosotros.

**Alcance sin definir.** En el WhatsApp hay dos peticiones mezcladas que difieren en un
orden de magnitud, así que **no se puede cotizar todavía**.

### Las 3 preguntas a hacer (almuerzo del 11-08)

1. ¿Existe ya el modelo 3D del hotel, o al menos los planos del arquitecto?
2. ¿Cuántas vistas para la presentación? ¿Cuántas piezas de Morel hay que modelar?
3. ¿Es para el cliente final o para uso interno? (el nivel de acabado es lo que cuesta)

Frase: *"Del 3D no te doy número hasta saber esto, que va de quinientos euros a cinco mil
según lo que necesitéis. Dime esos datos y te lo paso en 48 horas."* Dar la horquilla
completa evita que se ancle en el número bajo.

### Precios por escenario

| Escenario | Coste freelance | Precio a Morel (+30%) |
|-----------|-----------------|------------------------|
| Modelar 5–10 piezas para un 3D que ya existe | 600 – 1.200 € | **800 – 1.600 €** |
| 3–5 renders de estancias con mobiliario de Morel | 1.500 – 4.000 € | **2.000 – 5.200 €** |
| Infografía completa de presentación del proyecto | 4.000 – 7.000 € | **5.200 – 9.000 €** |

Referencias unitarias: modelado de una pieza 80–150 €; render de estancia 400–900 €/vista.

### ⚠️ Aquí NO hay descuento (a diferencia de la web)

En la web lo que se descuenta son horas propias: fastidia, pero no sale dinero de la caja.
**En el 3D se paga a un freelance de nuestro bolsillo** — cotizarlo barato significa poner
dinero encima de la mesa para trabajar. El +30% es el mínimo y cubre algo real: coordinación,
revisión y responder si el render llega mal.

Alternativa legítima: pasar el contacto y no cobrar nada (como con marketing, §6). Pero que
sea una decisión, no inercia.

### ⚠️ Plazo

Lo necesita a finales de septiembre y un buen 3D artist tarda 2–4 semanas. A 10-08 el sector
está de vacaciones en España: si el lunes se cierra alcance, hay que buscar a la persona esa
misma semana o el plazo no sale.

## 7.bis Web visor 3D — la oportunidad buena (lectura de Rafa, 10-08)

**Interpretación:** lo que Pablo realmente quiere no es un render, es **una web para mostrar
el 3D a su cliente**. Rafa ya lo propuso en WhatsApp el 05-08 ("os lo podríamos hacer en una
web para que ellos lo tuvieran disponible") y **Pablo respondió "Vale estupendo!!!"** → el
interés está confirmado.

**Qué es:** una sala de presentación digital. Enlace privado que Morel abre delante de su
cliente: el proyecto en 3D, se gira, zoom, cambio de acabados y materiales de sus piezas.

**Por qué es la mejor pieza de la cuenta:**
1. Reutilizable en cada proyecto suyo → se vende la plataforma una vez y se cobra el montaje
   de cada proyecto nuevo.
2. **En un iPad en la feria de Tokio**: enseñar el catálogo en 3D en el stand. Conecta con
   noviembre.
3. Construye la Fase 2 de la web: el catálogo 3D de morel.art sale casi gratis después.

### Precio DECIDIDO por Rafa (10-08)

| Concepto | Importe |
|----------|---------|
| **Plataforma visor 3D + proyecto de Casablanca montado** | **5.000 €** |
| **Cada proyecto nuevo** que suban encima | **1.000 €** |
| Alojamiento de la plataforma 3D | **100 €/mes** (o declararlo incluido en los 300 €/mes de la web) |

Modelo correcto: se construye una vez y se cobra varias. Con 4–5 proyectos al año, el primer
año ronda los 9.000–10.000 €.

**Tres cosas que hay que cerrar por escrito:**
1. **Casablanca va incluido en los 5.000.** Decirlo explícito o se discutirá si era el primero
   de los de mil. Frase: *"Cinco mil la plataforma con Casablanca montado, y mil por cada
   proyecto nuevo."*
2. **Acotar el 1.000 €:** incluye **hasta 10 h de adaptación del modelo**. Si el siguiente
   llega en 2 GB o sin materiales, se presupuesta aparte — si no, la optimización se come el
   importe entero.
3. **No olvidar el alojamiento.** O se mete en los 300 €/mes de la web (y entonces decirlo,
   porque es valor entregado) o son 100 €/mes aparte.

### Coste real de la infraestructura (comprobado 10-08)

**Three.js corre en el navegador, no en el servidor** — la RAM y la GPU las gasta el
dispositivo del cliente. El servidor solo sirve estáticos (`.glb` + JS). No se paga RAM: se
paga **almacenamiento y transferencia**.

| Partida | Coste/mes |
|---------|-----------|
| Almacenamiento de modelos (pocos GB) | céntimos (~0,02 $/GB) |
| CDN y transferencia | 0 – 10 € (en Cloudflare R2 el egreso es gratis) |
| Backend del panel de subida + BD | 15 – 30 € |
| **Total realista** | **20 – 40 €** |

→ Los 100 €/mes son rentables con holgura. Sin panel de subida, el coste baja de 10 €/mes.

**El riesgo de coste no es la RAM, es el egreso** si se sirven modelos gordos a mucha gente.
Se controla en desarrollo: compresión Draco + KTX2 para dejar cada modelo en **3–8 MB** en vez
de 60, caché en CDN y carga progresiva. Con R2 el riesgo desaparece de raíz.

Límite real que sí existe: **el dispositivo**. Un iPad no traga un modelo de hotel sin
optimizar → de ahí que las 15–40 h de adaptación sean la partida importante del proyecto.

_Referencia de mercado descartada: la plataforma completa con AR y panel de subida estaba en
9.000–12.000 €; se entrega a 5.000 € apostando al recurrente por proyecto._

### ✅ Morel YA TIENE los modelos 3D (confirmado por Rafa, 10-08)

Consecuencias: **desaparece la subcontrata de §7**, el proyecto es 100% Codeintime y todo
margen, y el plazo de finales de septiembre pasa a ser factible.

Pero aparece la pregunta que decide el precio: **¿en qué estado están los modelos?** Un
modelo de arquitectura (3ds Max, SketchUp, Revit) no se sirve en web tal cual: millones de
polígonos y cientos de MB. Hay que reducir geometría, hornear iluminación y convertir a glTF
comprimido para dejarlo en pocos MB sin pérdida visible. **De 15 a 40 horas** según cómo
venga el archivo — la diferencia entre un proyecto cómodo y uno que se come el presupuesto.

**Qué pedir antes de cerrar precio:**
1. **Un archivo de muestra.** Cinco minutos mirándolo dicen si esto es fácil o es un pozo.
2. Formato (.skp, .max, .rvt, .fbx, .obj, .glb) y peso.
3. Si llevan **texturas y materiales** aplicados o es geometría desnuda (si no, partida aparte).

Frase: *"Si ya tenéis los modelos, esto lo hacemos nosotros enteros. Mándame uno de muestra
y te cierro el precio; según cómo venga el archivo hay más o menos trabajo de adaptación para
que abra rápido en un iPad."*

### La otra cosa crítica
**⚠️ Que NO se meta dentro de los 4.000 € de la web.** Riesgo real del almuerzo: que Pablo
   salga pensando que por 4.000 € tiene la web internacional *y* el visor 3D. Decirlo
   explícito: *"Esto es un presupuesto aparte, no tiene nada que ver con lo de la web."*

**Oportunidad mayor (idea del propio Rafa, 05-08):** una web donde tengan su **catálogo en
3D disponible** para arquitectos e interioristas. **7.000 – 12.000 €**, y encaja con el
catálogo de la Fase 2.

## 8. Riesgo principal: la entrega, no el precio

300 horas con fecha tope de feria. Christian es el único responsable de propuesta, factura
y desarrollo (`../../consultoria.md` §7) y está quemado; Paula fuera; agosto de por medio.
**Antes de firmar fecha de noviembre, decidir quién lo hace.** Si no da, se recorta la
Fase 1 — no se estira el plazo.

## 9. Estado y próximos pasos

- **11-08-2026, 11:30 — almuerzo con Pablo en Dénia.** Ahí se cierra el alcance.
- Enviar presupuesto por escrito después del almuerzo, con las dos fases desglosadas.
- Cotizar el 3D aparte, en 48 h.
- Pedir **recomendación en LinkedIn** si el proyecto sale bien
  (`../../../marketing/linkedin-perfil-ceo.md` §7).

## 10. Bitácora

> Entradas nuevas arriba, con fecha.

- **2026-08-06** — Se crea la ficha con el histórico de correo y WhatsApp, el diagnóstico
  enviado y la propuesta de precio.
- **2026-08-05** — Rafa pasa contactos de marketing. Pablo pregunta por infografía 3D de un
  hotel en Casablanca para finales de septiembre.
- **2026-07-30** — Pablo confirma el diagnóstico y **pide presupuesto**. Quiere empezar ya
  o en septiembre. Pide contactos de marketing internacional (Japón / Oriente Medio).
- **2026-07-29** — Codeintime envía la auditoría de la web (§4).
- **2026-07-27** — Primer contacto por WhatsApp, vía Ari.
