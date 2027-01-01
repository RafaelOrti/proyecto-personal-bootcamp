# LLC — Codeintime

Carpeta de referencia para la operativa de la LLC americana.

| Archivo | Qué es |
|---|---|
| `revision-practicas-2026-09.md` | **Qué estamos haciendo mal**: revisión de la operativa real contra el manual |
| `datos-empresa.md` | Ficha de Codeintime LLC: Wyoming, EIN, fechas, calendario y qué documentos faltan |
| `como-contratar.md` | Cómo incorporar colaboradores desde la LLC y los dos riesgos que hay que vigilar |
| `plantillas/` | W-8BEN oficial del IRS, cómo se rellena y los dos contratos listos para firmar |
| `manual-buenas-practicas-llc.md` | Transcripción íntegra del manual de SCALA VALUE Architecture (edición 2026) |
| `originales/` | PDF original tal cual lo enviaron |

**La compañía en una línea**: CODEINTIME LLC, constituida en **Wyoming** el 8 de julio de 2025, EIN
61-2272641, miembro único Rafael Oriol Ortí Carrió, dirección en Miami Beach FL.

---

## Resumen en una página

**La idea central**: la LLC es una entidad distinta de Rafa. Casi todos los problemas graves
nacen de un solo hábito — usarla como una cuenta personal con otro nombre.

**Las cuatro cosas que hay que hacer sí o sí cada año**

1. **5472 + 1120 pro forma ante el IRS**, entre finales de enero y el **15 de abril**.
   Se presenta aunque no haya habido facturación. No se paga impuesto: se informa de los
   movimientos entre la compañía y el propietario. Multa de hasta **25.000 $** por no
   presentarlo bien o por no tener registros suficientes.
2. **Renovación estatal** (informe anual y/o tasa), independiente de la anterior. Florida el
   30 de abril, Delaware el 1 de junio, Wyoming en el mes de aniversario de la constitución.
3. **Contabilidad interna trimestral**: conciliar extractos, clasificar gastos, archivar
   facturas y contratos. No se deposita en ningún sitio, pero debe existir y poder enseñarse.
4. **Agente registrado y direcciones vigentes** todo el año.

**Las cinco reglas de dinero**

- Todo lo que factura la compañía se cobra en la cuenta de la compañía. Sin atajos.
- Todo gasto de empresa se paga desde la empresa. Si se adelanta en personal, se registra como
  reembolso con justificante.
- Cada movimiento entre Rafa y la LLC lleva nombre: aportación, préstamo, reembolso,
  distribución o contraprestación por servicios. No son sinónimos.
- Se documenta **en el momento**, no después. Un soporte creado a posteriori se nota.
- El saldo a 31 de diciembre no hay que dejarlo a cero. Es un mito y encima estropea la operativa.

**Lo que más nos afecta en el día a día**

- **Clientes americanos**: piden formulario fiscal antes de pagar. Como la LLC es *disregarded
  entity* de propietario español, lo que corresponde es el **W-8BEN de Rafa** más los datos de
  la compañía como receptora del pago. **Nunca un W-9**: lleva certificación bajo pena de
  perjurio y firmarlo sin ser *U.S. person* es un error grave.
- **Facturas**: sin formato oficial, pero con serie numerada coherente, datos completos y
  coincidencia exacta entre lo facturado y lo cobrado. Nunca inventar un número de IVA europeo
  ni atribuirse un régimen que no se tiene.
- **EIN**: información sensible. Se da a bancos, IRS, pasarelas, contable y al cliente obligado
  a emitir formulario fiscal. No va de serie en cada documento comercial. Cuando un cliente
  solo necesita un identificador, suele bastar el número de registro estatal.
- **Perfil bancario**: describir la actividad con exactitud, aunque sea modesta. Procesar
  cobros reales por pasarela americana construye historial; recibir solo transferencias del
  exterior deja a la cuenta sin explicación ante cumplimiento.
- **Retiradas hacia España**: es la decisión con mayor impacto fiscal de todo el manual. Cada
  abono del exterior a una persona física lo registra el sistema bancario español. Definir el
  concepto y la periodicidad antes de mover nada, y consultarlo con el asesor.

**Diez líneas rojas** — están en el capítulo 12 del manual. Las que nos pueden tocar de cerca:
firmar un W-9, transferir fondos a Rafa sin concepto ni soporte, omitir la presentación anual
por no haber facturado, ceder a un tercero el control de las cuentas y declarar ante un cliente
o un banco una condición o identificador que no se tiene.

---

## Contratar personas desde la LLC

El manual no lo trata. Está resuelto en `como-contratar.md`: la vía buena es el **colaborador autónomo
con contrato, W-8BEN archivado y factura mensual** — sin retención, sin 1099 y sin entrar en el 5472.
Los dos riesgos a vigilar son que un comercial con poder de firma cree **establecimiento permanente** en
España y que la **dirección efectiva** de la LLC esté aquí.

Los papeles están en `plantillas/`: el formulario W-8BEN oficial, la guía de cómo se rellena y los
contratos de prestación de servicios y de colaboración comercial a comisión, con los datos de Codeintime
ya puestos. Los contratos firmados y los W-8BEN se archivan en `colaboradores/`.
