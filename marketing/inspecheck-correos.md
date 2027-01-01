# Inspecheck — correos de venta (instalación por empresa)

> Todo listo para copiar y pegar. Lo que va entre `[corchetes]` se cambia siempre.
> Creado 14-sep-2026. Producto: Inspecheck, sistema de inspecciones y control de calidad.
> Modelo: instalación por empresa (sin multi-tenant), no suscripción.

---

## 0. Antes de enviar nada

- **Versión sin vídeo (14-sep-2026).** El correo no enseña producto: pide una conversación
  corta. Ventaja: se puede enviar hoy. Coste: las demos las haces tú en directo.
- **Margen antes de la primera reunión.** Entre que envías y alguien te contesta pasan días.
  Úsalos para dos cosas: levantar el backend y **quitar los logos de Aktrion y Arrow del front**
  (`inspections-front/src/assets/img/logo/`). El saneado de mayo fue solo del backend.
- **Un solo sector por tanda.** Los correos de abajo no son intercambiables: cambian el dolor,
  el vocabulario y el ejemplo. Mezclar sectores en la misma tanda no deja aprender nada.
- **Destinatario correcto:** responsable / director de **calidad**. No gerente, no IT, no compras.
  El de calidad tiene el dolor; el gerente firma después.
- **De dónde salen los nombres:** LinkedIn (filtro por sector + cargo "calidad"), directorios de
  asociaciones sectoriales, expositores de ferias del sector. Siempre datos profesionales públicos.
- **Nunca adjuntes PDF en el primer correo.** Va a spam y nadie lo abre. Enlace al vídeo y ya.
- **Tanda de 10, no de 100.** Mandas 10, ves qué contestan, ajustas el asunto, mandas los 10 siguientes.

### Precio — DECIDIR ANTES DE LA PRIMERA TANDA `[CONFIRMAR CON RAFA]`

Propuesta coherente con la tabla de `marketing/campana-captacion/01-oferta.md`:

| Concepto | Precio |
|---|---|
| Piloto: 1 centro / 1 línea, 4 semanas, con vuestros defectos reales cargados | 2.500 € cerrado |
| Instalación completa | 9.000 – 18.000 € según centros y usuarios |
| Mantenimiento | 290 – 490 €/mes |

Cliente cero: piloto a mitad de precio a cambio de caso de éxito con nombre y cifras.
No lo regales entero — lo gratis no se usa.

---

## 1. Correo en frío · Metal, plástico, automoción (proveedores Tier)

**Para quién:** empresas que fabrican piezas para otros y tienen retrabajo. Es donde
el producto rinde más, porque nadie más modela el retrabajo.

> **Asunto:** Partes de inspección en papel — cómo lo resuelven en [sector]
>
> *(alternativas de asunto para probar:)*
> - *Las horas de retrabajo que no se facturan*
> - *Inspección y retrabajo en [empresa]: una pregunta*

```
Hola [nombre],

Te escribo porque en empresas como [empresa] la inspección y el retrabajo se
siguen apuntando en papel o en Excel, y luego alguien pasa dos días al mes
montando el informe para el cliente.

Hemos desarrollado Inspecheck, un sistema donde el inspector registra desde el
móvil o la tablet: piezas OK, NOK y retrabajadas, el defecto concreto de una lista
que configuráis vosotros, la foto y las horas. El informe para el cliente sale solo.

Es un sistema que lleva años funcionando en planta en control de calidad
industrial, no un prototipo.

Antes de proponerte nada: ¿cómo lo lleváis ahora, papel o Excel? Con eso te digo
en dos líneas si esto os aporta algo o no.

Y si lo prefieres directamente, te lo enseño en 20 minutos con vuestras propias
listas de defectos cargadas.

Un saludo,
Rafael Orti
Codeintime · codeintime.com
[teléfono]
```

**Por qué funciona:** nombra el dolor en la primera frase (el informe mensual a mano),
da la prueba en la tercera (años en planta) y cierra con una **pregunta**, no con una
petición de reunión. Sin vídeo que enseñar, la pregunta es tu mejor activo: se responde
en diez segundos y abre conversación. Pedir media hora de entrada convierte mucho menos.

---

## 2. Correo en frío · Agroalimentario

**Para quién:** control de calidad por lotes, no conformidades, trazabilidad.

> **Asunto:** Control de calidad por lotes sin papel — [empresa]

```
Hola [nombre],

En la mayoría de plantas de [sector] el control de calidad de cada lote acaba en
un parte de papel que alguien transcribe después. Y cuando llega una auditoría o
una reclamación, encontrar el registro de un lote concreto cuesta más de lo que
debería.

Inspecheck es un sistema de inspecciones donde cada control queda registrado desde
el móvil: lote, no conformidad de una lista que configuráis vosotros, foto,
responsable y hora. Buscar el histórico de un lote es un clic.

Está construido sobre un sistema de control de calidad industrial que lleva años
en planta, con trazabilidad completa de quién hizo cada registro y cuándo.

Una pregunta antes de nada: ¿los partes de control los seguís pasando a mano
después? Según lo que me digas te ahorro la reunión o te propongo una.

Si lo prefieres directo, te lo enseño en 20 minutos con vuestros propios
controles cargados.

Un saludo,
Rafael Orti
Codeintime · codeintime.com
[teléfono]
```

---

## 3. Correo en frío · Instalaciones y mantenimiento

**Para quién:** mantenimiento de PCI, extintores, ascensores, climatización, instalaciones
industriales. `Part` = equipo, inspección periódica con vencimiento.

> **Asunto:** Las revisiones de [tipo de equipo] y el papeleo de después

```
Hola [nombre],

Cuando un técnico de [empresa] termina una revisión, lo normal es que la hoja
vuelva a oficina en papel y alguien la pase a sistema. Y el certificado para el
cliente sale días después.

Inspecheck es un sistema de inspecciones donde el técnico registra la revisión
desde el móvil, en el sitio: equipo, checklist que configuráis vosotros,
incidencias, fotos y firma. El certificado sale en el momento y queda el histórico
de cada equipo.

Funciona sin cobertura y sincroniza al recuperarla, que en sótanos y cuartos
técnicos es media batalla.

¿Cuánto tarda hoy en salir un certificado desde que el técnico termina? Con ese
dato te digo si esto os cambia algo o no.

Y si lo prefieres directo, te lo enseño en 20 minutos con vuestros checklists
cargados.

Un saludo,
Rafael Orti
Codeintime · codeintime.com
[teléfono]
```

> ⚠️ Ojo: lo de «funciona sin cobertura» **solo se dice si es verdad**. Verifica el modo
> offline del front antes de mandar esta variante.

---

## 4. Seguimientos

Dos, no más. El que no contesta al segundo, no contesta.

### Toque 2 — a los 4 días laborables

```
Hola [nombre],

Te escribí hace unos días sobre Inspecheck, el sistema para llevar las
inspecciones sin papel. Por si se traspapeló.

No hace falta que te plantees nada: con que me digas cómo lo lleváis hoy me vale.
Y si ahora no es el momento, dímelo y no te escribo más.

Un saludo,
Rafael
```

### Toque 3 — a los 10 días. El de cierre

```
Hola [nombre],

Cierro el tema por mi parte, que no quiero ser pesado.

Si en algún momento os planteáis quitar el papel de las inspecciones, escríbeme y
lo retomamos donde lo dejamos.

Un saludo,
Rafael
```

**Por qué el de cierre funciona:** es el que más respuestas genera de los tres. La gente
contesta a lo que se va a acabar.

---

## 5. Correo a clusters y asociaciones sectoriales

**Esto es lo más rentable que hay: uno a muchos, sin llamadas y con credibilidad prestada.**
Candidatos en tu zona (verifica nombres y contactos antes): AVIA (automoción, Valencia),
FEMEVAL (metal), AIMPLAS (plásticos), AINIA e ITENE (alimentación y envase), AIJU (Ibi).

> **Asunto:** Propuesta de jornada técnica para asociados — digitalización del control de calidad

```
Hola [nombre],

Soy Rafael Orti, de Codeintime. Llevo años desarrollando sistemas de control de
calidad e inspección para industria, y me consta que la digitalización del área de
calidad es de las cosas que más se preguntan y menos se resuelven en las pymes
industriales.

Os propongo dos formatos, el que mejor os venga:

1. Una jornada técnica de 45 minutos para asociados: cómo se digitaliza el control
   de calidad en planta, qué se gana y qué sale mal cuando se hace a medias. Sin
   presentación comercial: casos reales y preguntas.
2. Un artículo para vuestro boletín sobre lo mismo.

No busco patrocinio ni coste para vosotros. Es contenido técnico, y si alguno de
los asociados quiere después hablar de herramientas concretas, ya se verá.

¿Os encaja alguno de los dos? Si queréis, os paso primero un guion de la sesión
para que lo valoréis.

Un saludo,
Rafael Orti
Codeintime · codeintime.com
[teléfono]
```

**Clave:** no pidas vender. Ofrece contenido. La asociación existe para dar servicio a sus
asociados, y una charla técnica gratis es servicio. La venta viene sola después.

---

## 6. Respuestas a lo que te van a contestar

### «Mándame precio / información»

```
Hola [nombre],

Te lo mando, pero con una advertencia: el precio depende de cuántos centros y
cuántos inspectores, y decirte un número sin saberlo sería mentirte.

El formato es este:
- Piloto en un centro, 4 semanas, con vuestras listas de defectos reales
  cargadas: [PRECIO] cerrado.
- Si funciona, instalación completa: entre [X] y [Y] según alcance.
- Mantenimiento después: desde [Z] €/mes.

Con media hora de conversación te doy el número exacto en vez de una horquilla.
¿Te va bien el [día] a las [hora]?

Un saludo,
Rafael
```

### «Ya tenemos Excel / ya tenemos un ERP»

```
Hola [nombre],

Casi todos los que instalan esto venían de Excel, y el ERP normalmente sí lleva
la producción pero no la inspección al detalle: el defecto concreto, la foto, las
horas de retrabajo y el informe que espera vuestro cliente.

No sustituye al ERP, se apoya en él. Lo que quita es el paso intermedio: el papel
y la transcripción.

En la demo lo ves en 10 minutos y decides si os aporta o no. Si la respuesta es
que no, me lo dices y tan amigos.

Un saludo,
Rafael
```

### «Ahora no es el momento»

```
Hola [nombre],

Entendido, sin problema.

¿Te parece si te escribo en [mes concreto]? Y si mientras tanto os surge, aquí
estoy.

Un saludo,
Rafael
```

> Regla: cuando te digan «ahora no», pon fecha concreta. «Ya te escribiré» no vuelve nunca.

---

## 7. Petición de referidos — al cliente cero, cuando ya funciona

**El correo más rentable de todo el documento y el que casi nadie manda.**
Enviarlo cuando lleven 4-6 semanas usándolo y haya ido bien.

```
Hola [nombre],

Ahora que lleváis unas semanas con el sistema y va rodado, te pido un favor de
dos minutos.

¿Se te ocurren dos personas en otras empresas a las que esto les vendría bien?
No hace falta que les escribas tú ni que me presentes: con que me digas los
nombres, yo me encargo, y les digo que hablé contigo.

Y si prefieres no hacerlo, cero problema, seguimos igual.

Gracias,
Rafael
```

**Por qué dos y no «alguien»:** pedir un número concreto y pequeño es lo que hace que
la gente conteste. «¿Conoces a alguien?» no se responde nunca.

---

## 8. Reglas de forma (las que deciden si se abre o no)

- **Asunto:** en minúsculas, 4-8 palabras, sin signos de exclamación ni «gratis» ni
  «revolucionario». Que parezca un correo de una persona, no de una campaña.
- **Longitud:** que quepa en una pantalla de móvil sin hacer scroll. Si no cabe, sobra algo.
- **Nada de negritas, colores, logos ni banners.** Texto plano. El correo con maquetación
  grita «esto es publicidad» y se borra.
- **Una sola llamada a la acción.** La pregunta del final. No pongas además la web, el
  catálogo y el calendario: si hay tres opciones, no se elige ninguna.
- **Envío:** martes a jueves, 8:00-9:30 o 14:30-15:30. Lunes y viernes, no.
- **Uno a uno.** Nada de copia oculta con 40 direcciones: acaba en spam y encima se nota.
- **Firma:** nombre, empresa, web y teléfono. El teléfono da confianza aunque no llame nadie.

### Aviso legal (correo comercial en frío en España)

Para B2B con datos profesionales de fuente pública, la base es el interés legítimo
(RGPD art. 6.1.f). Para estar limpio:

- Identifícate siempre con nombre y empresa reales — ya está en la firma.
- Incluye una salida clara. Basta con la frase que ya llevan los seguimientos:
  *«Si no te interesa, dímelo y no te escribo más.»*
- **Si alguien dice que no, se borra de la lista y no se vuelve a escribir nunca.**
  Esto no es opcional.
- Lleva la lista en un sitio donde puedas marcar las bajas. Un CSV vale.

---

## 9. Qué medir en cada tanda de 10

| Métrica | Qué esperar | Qué significa si falla |
|---|---|---|
| Aperturas | 40-60% | El asunto no funciona |
| Respuestas | 10-20% | El primer párrafo no toca el dolor real |
| Demos | 1-2 por tanda | El destinatario no es el que sufre el problema |
| Cliente cero | 1 cada 30-40 correos | Normal. No te agobies antes de los 30 |

Si a los 30 correos no hay ni una demo, el problema no son los correos: es el sector
o el destinatario. Cambia una de las dos cosas, no el texto.
