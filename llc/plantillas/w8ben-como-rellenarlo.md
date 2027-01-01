# El W-8BEN: qué es y cómo se rellena

**Qué es**: una declaración que firma el colaborador diciendo "no soy estadounidense a efectos
fiscales". Es el papel que justifica por qué Codeintime LLC le pagó el 100 % sin retenerle nada.

**Quién lo firma**: el colaborador, no Codeintime. Una hoja, cinco minutos.

**Dónde va**: se queda en el archivo de Codeintime. **No se envía al IRS.** Nadie lo sella ni lo
registra: es prueba documental, y solo aparece si algún día alguien pregunta.

**Formulario**: `fw8ben-oficial-irs.pdf` en esta misma carpeta (revisión de octubre de 2021, la vigente).
Si el colaborador factura a través de una sociedad en vez de como autónomo, el formulario es el
**W-8BEN-E**, que es más largo.

**Caducidad**: vale desde la firma hasta el **31 de diciembre del tercer año siguiente**. Uno firmado
en 2026 cubre hasta el 31 de diciembre de 2029. Si el colaborador cambia de país de residencia hay que
pedirle uno nuevo.

---

## Línea por línea, para un autónomo español

**Parte I**

| Línea | Qué pone |
|---|---|
| 1 | Nombre y apellidos completos, como en el DNI |
| 2 | Country of citizenship: **Spain** |
| 3 | Domicilio fiscal en España: calle, número, ciudad, código postal y **Spain** como país. No vale un apartado de correos ni la dirección de una gestoría |
| 4 | Solo si recibe el correo en otra dirección. Si no, en blanco |
| 5 | **En blanco.** Es el número fiscal estadounidense y un autónomo español no lo tiene |
| 6a | **El NIF español** (el DNI con su letra) |
| 6b | **Sin marcar.** Esa casilla es para quien vive en un país que no emite número fiscal. España sí lo emite |
| 7 | Opcional. Se puede poner el número del contrato de colaboración, o dejarlo en blanco |
| 8 | Fecha de nacimiento en formato **MM-DD-AAAA** (mes primero, a la americana) |

**Parte II — se deja entera en blanco**

Esa parte sirve para reclamar una rebaja de retención al amparo del convenio España-EEUU, y solo tiene
sentido cuando la renta es de fuente estadounidense. El trabajo de un colaborador que presta sus
servicios desde España no es renta estadounidense: no hay retención que rebajar. Rellenarla sin
necesidad solo genera preguntas.

**Parte III — firma**

- Firma del colaborador (manuscrita escaneada o firma electrónica, las dos valen).
- Nombre en letra de imprenta.
- Fecha en formato **MM-DD-AAAA**.
- La casilla de "I certify that I have capacity to sign" se marca solo si firma en representación de
  otra persona. El propio interesado no la marca.

---

## Cómo pedirlo sin que parezca raro

El colaborador nunca ha visto este papel y va a preguntar qué es. Sirve este texto:

> Te paso un formulario del IRS, el W-8BEN. Como Codeintime es una compañía estadounidense, necesito
> tenerlo firmado en el archivo: es la declaración de que no eres residente fiscal en Estados Unidos, y
> es lo que permite pagarte el importe íntegro de tus facturas sin ninguna retención. No se envía a
> ninguna administración ni tiene efecto en tu declaración española: se queda en nuestros archivos.
> Solo hay que rellenar la primera parte y firmar; la segunda se deja en blanco. Te marco dónde va cada
> dato si lo necesitas.

## Qué hacemos con él

1. Se guarda en `empresa/llc/colaboradores/` junto al contrato firmado.
2. Se anota la fecha de firma y la de caducidad (31 de diciembre del tercer año siguiente).
3. Se pide uno nuevo si el colaborador cambia de residencia o cuando caduque.
