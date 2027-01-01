# Contratos de agencia comercial

Creados el 9-oct-2026 y **reescritos como contrato estándar el 14-oct-2026** siguiendo lo que dijo Scala Value (comprobación punto por punto en `Revision-Scala-2026-10-14.md`; textos anteriores en `textos.py.bak-2026-10-14`). Daniel Granell queda fuera (Rafa, 9-oct; el 14-oct tenía reunión para volver a entrar: si entra, quitar el filtro de `AGENTES`). **No se ha enviado ninguno**: primero faltan NIF y domicilio fiscal de cada uno, después los firma el Manager de la LLC a través de Scala, y por último se mandan a cada agente desde info@.

| Fichero | Para |
|---|---|
| `Contrato-agencia-Pedro-Latorre.pdf` / `.docx` | Pedro Latorre (Jaén) |
| `Contrato-agencia-Lorenzo-Morbiani.pdf` / `.docx` | Lorenzo Morbiani (Barcelona) |
| `Agency-agreement-Daniel-van-der-Vlag.pdf` / `.docx` | Daniel van der Vlag (Madrid), en inglés |
| `Contrato-colaboracion-Manuel-Duenas.pdf` / `.docx` | Carlos Manuel Intriago Dueñas (Quito). Versión para Ecuador: contrato de colaboración comercial (no le aplica la Ley 12/1992), RUC en las facturas, un mes de preaviso, ley española y juzgados de Valencia |

Para cambiar el texto: `textos.py` (español e inglés) y `python3 generar_contratos.py`. Para añadir un comercial, una línea en `AGENTES` con `direccion` y `nif` (si `nif` va vacío, el contrato dice que lo indicará en cada factura).

## Qué dice

- Contrata **Codeintime LLC** (Wyoming, 8-jul-2025, 407 Lincoln Road, Suite 708, Miami Beach), **representada por Dña. Andrea Donoso, Manager** (la misma que firmó el presupuesto de Aqo y el NDA de LIS Data), con la firma en blanco para que la ponga ella a través de Scala. Rafa no aparece. Sin EIN ni nombre de banco. El comercial comparece con su dirección completa y su NIF (o lo indica en cada factura mientras no lo haya dado).
- Estructura estándar: reunidos, exponen y trece cláusulas (objeto, ausencia de representación, independencia y no exclusividad, cliente aportado, comisión, gastos, facturación y pago, forma de trabajar, material y propiedad intelectual, confidencialidad y datos, duración, disposiciones generales, ley y tribunales).
- **Sin poder de firma**: el agente no negocia en firme, no firma, no fija precios ni cobra. Se presenta como agente independiente, nunca como empleado o apoderado (contra el riesgo de establecimiento permanente de `llc/como-contratar.md`).
- **30 % del proyecto**, sin impuestos. **Mantenimiento y suscripciones: 10 % durante los doce meses siguientes al primer pago del proyecto** (Rafa, 14-oct; el porcentaje es el que se barajaba, no confirmado por él). Se devenga con el primer pago del cliente (el 40 %); la Empresa lo comunica en cinco días hábiles, el agente factura **sin IVA (art. 69 LIVA) y sin retención**, con NIF, domicilio fiscal e IBAN, y la Empresa paga en euros **desde una cuenta a nombre de Codeintime LLC** en quince días. Si el proyecto se cancela, se recalcula sobre lo cobrado.
- **Canal:** si trae a una gestoría, agencia o profesional que nos derive clientes, 20 % para el canal y 10 % para él (30 % en total).
- **Sin fijo, sin horario, sin exclusividad.** Gastos a su cargo salvo autorización previa por escrito.
- Cliente aportado = el que registra por correo y la Empresa no conocía; vale doce meses (Rafa, 14-oct-2026).
- Correo de empresa, solo correos uno a uno, nada de envíos masivos ni promesas no confirmadas. Informa con la periodicidad que se acuerde y las reuniones de seguimiento son de común acuerdo (no se escribe «reunión semanal» para que no parezca control laboral).
- Tres meses iniciales; si seguimos, pasa a indefinido. Preaviso de un mes el primer año. Tres meses de cola de comisiones tras terminar.
- Confidencialidad durante el contrato y dos años después. Ley española y juzgados de su domicilio.

## Lo que NO lleva (pendiente de hablar con Christian)

- Los **«gastos»** del «30 % más gastos»: solo los autorizados por escrito.
- El **10 % del primer año** sobre ampliaciones de sus clientes.

## Antes de firmar, que lo mire un abogado

- Es un contrato de **agencia** (Ley 12/1992): esa ley da al agente una **indemnización por clientela** al terminar (art. 28) que no se puede quitar por contrato. El abogado debe confirmar cómo afecta.
- La facturación **sin IVA** a la LLC: que lo confirme el asesor.
- Quién firma por la LLC: el Manager, a través de Scala, si el servicio de manager sigue en vigor y quedan firmas del cupo de 6 al año (Rosa Valle, 13-oct-2026).
