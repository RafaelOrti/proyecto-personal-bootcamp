# Qué estamos haciendo mal — revisión contra el manual

Revisión hecha el 23-sep-2026 contrastando el manual de SCALA VALUE con lo que realmente hay:
extractos de Mercury (oct-2025 a feb-2026), extracto de Revolut (ago-dic 2025), el Profit & Loss de 2025
firmado el 27-feb-2026, una factura emitida a AQO Producciones y el aviso legal publicado en la web.

---

## Urgente

### 1. El annual report de Wyoming venció el 1 de julio

Wyoming disuelve administrativamente la compañía a los 60 días del vencimiento. El plazo de gracia
terminó a principios de septiembre. No hay ni un documento ni un correo en el equipo que acredite que se
presentó. **Comprobarlo en wyobiz.wyo.gov buscando "CODEINTIME"** y, si está caída, reactivarla con el
trámite de *Reinstatement*. Detalle en `datos-empresa.md`.

### 2. La tarjeta de la empresa pagó ropa, y la contabilidad no lo recoge

Entre el 20 de noviembre y el 8 de diciembre de 2025, con la tarjeta de Mercury a nombre de Rafael Oriol
Ortí Carrió: Zara, Zara.com, Mango, Zalando, Pull and Bear, SHEIN, Polo Club, Sevillamo, Clara Moda,
Icon Varsovia y Wallapop. **1.746 $ de compras, 147 $ devueltos: 1.599 $ netos.**

El manual no prohíbe que ocurra — lo que prohíbe es esconderlo: *"Registre el gasto personal; no lo
esconda. Si un gasto ajeno al negocio se paga con la tarjeta de la empresa, debe quedar identificado en
la contabilidad y recibir el tratamiento que corresponda"*, y pide *"identificar en partida separada los
gastos no relacionados con el negocio"*.

En el P&L de 2025 **no existe ninguna partida de gasto personal**. Las cinco partidas son correo
(39,41), oficina (2.082,64), internet (195,24), freelancers (2.340) y comisiones bancarias (48,45).
O esos 1.599 $ se colaron dentro de partidas de negocio, o no se registraron: las dos cosas son un
problema, porque una compra personal pagada por la compañía es en realidad una **distribución al
propietario**, y las distribuciones son justo lo que se informa en el 5472.

Qué hacer: reconstruir esos movimientos, decidir con la asesoría si se reclasifican como distribución o
se reembolsan a la compañía, y no repetirlo. Para lo personal, tarjeta personal.

### 3. Un movimiento de 2.340 $ está como ingreso en el banco y como gasto en la contabilidad

El 23 de octubre de 2025 entraron **2.340 $ de REYNEL FERNANDO BEDOYA RODRIGUEZ** en Mercury Checking.
En el P&L de 2025 figuran exactamente **2.340 $ como gasto** en "Free Lancers / Contratistas
Independientes". El mismo importe, en sentidos opuestos.

Además, el pago de **1.000 $ a Christian Moltó Solar** del 19 de septiembre de 2025 no se ve reflejado en
esa partida. Y si Reynel es un cliente, sus 2.340 $ deberían estar en ingresos, que hoy son 6.734 $.

Esto importa porque el P&L firmado es lo que alimenta el 5472. Hay que conciliarlo antes del cierre de
2026.

---

## Importante

### 4. Los ingresos entran con el concepto "Salary Rafael Oriol"

Los 6.734 $ declarados como ingresos por servicios de 2025 son dos transferencias de **NOVA GLOBAL SPAIN
SL** (3.100 $ el 8-sep y 3.634 $ el 26-sep) cuya referencia bancaria es *"Salary Rafael Oriol - August"*.

Si es facturación de Codeintime, el concepto está mal puesto y contradice todo el principio rector del
manual: la compañía es una entidad distinta del propietario. Un departamento de cumplimiento que lea
"salary" seguido del nombre del dueño entiende que la cuenta de empresa está cobrando la nómina de una
persona física.

Qué hacer: tener archivada la factura de Codeintime LLC a Nova Global por esos importes y pedirles que
en los próximos pagos pongan el número de factura como referencia, no "salary".

### 5. Transferencias a beneficiarios que no existen

En septiembre de 2025 salieron de Revolut cuatro transferencias a "benito benito" y "ben ben" (1 $, 1 $,
1.000 $, 2.000 $, 1.000 $), todas devueltas días después. Parecen pruebas de funcionamiento.

Aunque la intención fuera inocente, el manual lo pone entre las líneas rojas: *"simular operaciones,
fabricar movimientos o realizar pagos circulares"*. Un patrón de transferencias a nombres inventados que
vuelven a la cuenta es exactamente lo que marca un sistema de cumplimiento. No repetirlo: para probar
una transferencia, una real de importe pequeño a un proveedor identificable.

### 6. El aviso legal de la web no identifica a la empresa

En codeintime.com/aviso-legal, publicado, aparecen guiones donde deberían ir los datos:

- Titular del sitio web: —
- Forma jurídica y jurisdicción: —
- Identificación registral: —
- Domicilio social: —

Lo único que se publica es "Oficina del equipo: Paseo de la Alameda 39, 46023 Valencia". Es decir: la web
que vende a clientes españoles no dice quién es la empresa, y la única dirección visible es española,
mientras las facturas salen de Miami Beach. Choca con el manual (*"sea la misma empresa en todas
partes"*) y con lo que exige la Ley 34/2002 a quien presta servicios en España.

Se arregla rellenando `lib/company.ts` en la web: razón social CODEINTIME LLC, constitución en Wyoming
(EEUU), domicilio 407 Lincoln Road Suite 708, Miami Beach FL 33139, y como identificación registral el
**número de registro estatal de Wyoming** — que hay que pedir, porque no lo tenemos.

### 7. El EIN va impreso en todas las facturas

La factura a AQO lleva "EIN: 61-2272641" en la cabecera. El manual pide tratarlo como información
sensible y entregarlo solo cuando procede: bancos, IRS, plataformas, el contable o un cliente obligado a
emitir un formulario fiscal. Para un cliente español no procede. La alternativa que propone el propio
manual es el número de registro estatal.

### 8. La nota de IVA de las facturas dice algo que no es

Texto actual: *"Factura exenta de IVA por tratarse de exportación de servicios (inversión del sujeto
pasivo conforme a la Directiva 2006/112/CE)"*. Mezcla tres cosas distintas y se apoya en una directiva
europea que no se aplica a una compañía estadounidense. El manual avisa: *"no declare lo que no es"*.

Redacción más ajustada: *"Operación no sujeta a IVA español. El destinatario es sujeto pasivo por
inversión, conforme al artículo 84.Uno.2º de la Ley 37/1992."* Conviene que lo confirme la asesoría antes
de cambiarlo en la plantilla.

---

## Menor

### 9. Correo personal en la ficha bancaria

En Mercury, el titular de la tarjeta figura con una dirección de Gmail personal. El manual pide correo
corporativo en las plataformas profesionales. Cambiarlo a la dirección de dominio propio.

### 10. Se factura en euros contra una cuenta en dólares

La factura pide euros por SWIFT a la cuenta USD de Revolut. Cada cobro pasa por una conversión. El manual
avisa de dos cosas aquí: que una cuenta estadounidense opera en dólares, y que conviene *"distinguir una
cuenta bancaria de un identificador de pago"*. Merece la pena confirmar con Revolut qué es exactamente el
número que figura en las facturas y, si el grueso de los clientes es español, tener una vía de cobro en
euros que no coma comisión en cada factura.

---

## Lo que está bien hecho

No todo son fallos, y conviene no tocarlo:

- **Dos entidades financieras** (Mercury y Revolut), como pide el manual, en vez de depender de una.
- **Tarjetas virtuales separadas por proveedor** para Cursor, Cloudflare, Openphone y Openrouter.
- **Los gastos de negocio se pagan desde la compañía**, no se adelantan en personal.
- **Correo corporativo con dominio propio** en las facturas y en la web.
- **Contabilidad hecha y firmada** (el P&L de 2025) para preparar el 5472, con la distribución de 2.000 $
  al propietario declarada. Eso es exactamente lo que el formulario pide informar.
- **Las facturas tienen el contenido mínimo** que exige el manual: denominación, dirección, datos del
  cliente, fecha, número de serie, descripción, importe, moneda e instrucciones de cobro.

---

## Orden en que lo haría

1. Comprobar hoy el estado de la compañía en Wyoming.
2. Pedir a la asesoría el número de registro estatal y el certificado de good standing.
3. Conciliar el movimiento de 2.340 $ y el pago a Christian antes de cerrar 2026.
4. Decidir con la asesoría qué hacer con los 1.599 $ de gasto personal de 2025.
5. Rellenar el aviso legal de la web.
6. Quitar el EIN de la plantilla de facturas y corregir la nota de IVA.
7. Cambiar el correo de la ficha de Mercury.
