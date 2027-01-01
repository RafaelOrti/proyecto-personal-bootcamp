# Asesorías y contabilidad

Código: `/home/rafa/projects/codeintime/sectores/asesorias-contabilidad/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Recadia | **Empujar** (nº 3, con Tramea) | «Asesoría aumentada»; 6.000-9.000 € + 350 €/mes |
| Tramea | **Paquete** (con Recadia, nº 3) | «Asesoría aumentada» |
| Facturnia | **Paquete** · editada | marca blanca para los clientes de la gestoría; sin venta directa al cliente final |
| Contalia, aqo, AQO-monorepo | Pieza de paquete | «Asesoría aumentada» y «Administración sin teclear» |

## Apps que ya tenemos
- aqo — cliente Aqo
- contalia
- AQO-monorepo

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Facturnia** ✅ construida (17-oct) | Facturador Verifactu y factura B2B que la asesoría da a sus clientes | Laravel propio sobre `nucleo-fiscal` (Verifactu-PHP + Facturae-PHP, MIT) + React/Ant Design | M |
| **Tramea** ✅ construida (18-oct) | Portal del cliente de la asesoría, con calendario fiscal y rentabilidad del despacho | desde cero (papermerge-core opcional, Apache-2.0) | M |
| **Recadia** ✅ construida (20-oct, lista B) | Agente de IA de la asesoría por WhatsApp y correo: expediente, documentos, campañas, avisos | propio sobre el motor conversacional y nucleo-ia (Chatwoot descartado) | L |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Facturnia (construida el 17-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/asesorias-contabilidad/facturnia/` (repo privado `codeintimes/facturnia`)
- Arranque: `cd repo && docker compose up --build` → http://localhost:5130 (correos de demo en http://localhost:5133)
- Usuario demo: asesoría `laura@asesoriaturia.demo`; clientes `josep@fontaneriamarti.demo`, `marta@bicisdelturia.demo`,
  `ana@nexoconsultoria.demo`, `ruben@distalbufera.demo` (contraseña `facturnia2026`)
- Capturas en `facturnia/capturas/`, producto en `facturnia/PRODUCTO.md`.
- 27-oct (tanda 24f): número de DDS de la EUDR en la factura, leído de Lotea por lote (`LOTEA_URL`) o a mano.

## Tramea (construida el 18-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/asesorias-contabilidad/tramea/` (repo privado `codeintimes/tramea`)
- Arranque: `cd repo && make dev` → http://localhost:5390 (API 5391, correos de demo en http://localhost:5393, buzón SMTP 5395)
- Usuarios demo (contraseña `tramea2026`): socia `laura@asesoriaturia.demo`, técnico `pau@asesoriaturia.demo`,
  administrativa `nuria@asesoriaturia.demo`; clientes `josep@fontaneriamarti.demo`, `marta@bicisdelturia.demo`,
  `ana@nexoconsultoria.demo`, `ruben@distalbufera.demo` (misma asesoría y clientes que Facturnia, 40 clientes en total)
- Integración: lee de Facturnia por API el trimestre y los borradores 303/130/111 (con instantánea si está parada);
  reenvía facturas recibidas al buzón de Contalia; firma con el método de Recibí; API `/api/v1/solicitudes` + webhooks para Recadia
  (ampliada el 20-oct con `/obligaciones`, `POST /documentos` y recordatorios externos) y pestaña de Recadia en la ficha del cliente.
- Capturas en `tramea/capturas/`, producto en `tramea/PRODUCTO.md`.

## Recadia (construida el 20-oct-2026) — el agente de IA de la asesoría (lista B)
- Ruta: `/home/rafa/projects/codeintime/sectores/asesorias-contabilidad/recadia/` (repo privado `codeintimes/recadia`)
- Arranque: `cd repo && make dev` → http://localhost:5670 (API 5671, BD 5672, correos de demo en http://localhost:5673);
  todo en Docker con `make up`. Antes de grabar: `make directo` y reiniciar la API (reloj de la demo: 5-ene-2027, 9:40,
  cierre del 4T-2026). Guion de la demo de 10 minutos en `repo/README.md`.
- Usuarios demo (contraseña `recadia2026`): dirección `laura@asesoriaturia.demo`; gestores `pau@`, `carmen@`, `javier@`;
  administrativos `nuria@`, `marc@` (todos `@asesoriaturia.demo`); clientes `josep@fontaneriamarti.demo`,
  `marta@bicisdelturia.demo`, `ana@nexoconsultoria.demo`, `ruben@distalbufera.demo`. Misma asesoría que Tramea, Facturnia
  y Contalia, con 150 clientes (los 40 de Tramea con sus mismos NIF y 110 más).
- Qué hace: WhatsApp oficial y correo del despacho con consentimiento, aviso de IA y encargo del tratamiento (art. 28 RGPD);
  contesta con el expediente (borrador de Facturnia, plazos de Tramea, lo que falta, lo recibido) y respuestas aprobadas;
  el asesoramiento pasa al gestor con resumen; clasifica tickets y facturas y los pasa a Contalia; campañas «Documentos del
  4T», «Renta», «Cierre» con insistencia educada y mosaico que se pone en verde; avisos del calendario por cliente; bandeja
  compartida; panel de retorno; 6 idiomas con el cliente (valenciano incluido) y la app en 5.
- Integración: API v1 de Tramea (ampliada con clientes completos, obligaciones, documentos y recordatorios externos) y
  pestaña «Recadia (WhatsApp)» en la ficha del cliente de Tramea; Facturnia por su API de modelos; Contalia/AQO por su buzón;
  motor conversacional y nucleo-ia. Se vende por AQO (cuota de distribuidor) y como módulo de IA de Tramea.
- Precio: implantación 6.000-9.000 € + 350 €/mes. Coste de funcionamiento ≈ 55-85 €/mes por asesoría de 150 clientes.
- Capturas en `recadia/capturas/`, producto en `recadia/PRODUCTO.md`, origen en `recadia/ORIGEN.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/asesorias-contabilidad/<app>/comercial/`.
