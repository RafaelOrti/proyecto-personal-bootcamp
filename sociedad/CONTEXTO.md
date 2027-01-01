# Sociedad — plan de la empresa nueva

Contexto de todo lo decidido el 17-oct-2026. Leer antes de tocar los PDF o de hablar del plan.

## Estado

**En pausa.** Rafa descansa primero: salud, sueño, psicóloga y pareja. El plan arranca cuando él
diga «mes 1»; las fases van en meses relativos por eso. Mientras tanto solo se mantiene lo mínimo
(ver «Durante el descanso»).

## El modelo

- **Socios:** Rafa y Paula, 50 % cada uno.
- **Equipo:** Christian (tecnología) y Miguel (comercial), colaboradores con retribución mensual,
  **sin participación** en la empresa, en su fondo ni en los negocios que se monten con él. Los dos
  han dicho que con 1.000-2.000 € al mes les sirve. Esto va **escrito** en su contrato de
  colaboración: nada de prometer un porcentaje que no se tiene.
- **Vehículo:** la SL de Antonio González-Barros (presidente de Grupo Intercom; Idealista no es de
  Intercom, es de Jesús Encinar). Antonio no es socio, ni sustituto, ni árbitro. No hay inversores.
- **Cómo cobran:** Rafa y Paula, desde la SL por contrato de cuentas en participación (art. 239-243
  del Código de Comercio), con retención en origen. Christian y Miguel, desde la LLC por Mercury,
  con contrato de colaboración y factura mensual.
- **Reparto mensual** (sobre lo cobrado): 30 % comerciales → costes (≈17 %) → hasta 1.000 € para cada
  uno de los cuatro → el resto al fondo. De cada 100 € cobrados quedan ≈53 € de beneficio.
- **Fondo:** 50 % funcionamiento (colchón de 3 meses, contrataciones, comisiones), 50 % nuevos
  negocios de Rafa y Paula (modelo fábrica de empresas).

## Roles

| Persona | Qué hace |
|---|---|
| Rafa (socio) | Estrategia: sectores, precios, material de venta y automatización con Claude Code. Definir la parte legal con Paula. Apoyo: visto bueno al margen de cada propuesta |
| Paula (socia) | Abrir y escalar el negocio. Plan financiero, facturas, transferencias y pagos de la SL y la LLC. Definir la parte legal con Rafa |
| Christian (equipo) | Desarrollo y entregas con Claude Code. Estimar plazos y precio. Fichar y dirigir a los programadores (anuncios, filtro, contrato, onboarding) |
| Miguel (equipo) | Fichar y dirigir a los comerciales. Llevar a los clientes hasta el cierre. Facturas y contratos de clientes y de comerciales |

Rafa **no firma nada**, no es administrador de nada y no tiene acceso a las cuentas. Solo Paula opera
las cuentas, con su propio acceso de usuaria autorizada.

## Objetivos

| Mes | Facturado acumulado | Ritmo |
|---|---|---|
| 3 | 0 € | Montaje |
| 6 | 8.000 – 12.000 € | ≈5.500 €/mes |
| 9 | 25.000 – 35.000 € | ≈8.300 €/mes (100.000 €/año) |
| 12 | 50.000 – 65.000 € | ≈12.000 €/mes |
| 15 | 85.000 – 110.000 € | ≈15.000 €/mes (180.000 €/año) |
| 21 | 170.000 – 215.000 € | ≈19.000 €/mes |
| 27 | 270.000 – 340.000 € | ≈23.000 €/mes |

Con 100.000 €/año la empresa solo se paga a sí misma (ahorro ≈5.000 €/año). Para invertir hace falta
180.000-200.000 €/año. El siguiente negocio arranca con 10.000-20.000 € de la parte de inversión,
hacia el mes 20-21, y solo si la empresa 1 cumple sus hitos. Se invierte por tramos.

Productos de la empresa 1: desarrollo a medida, CRM inmobiliario (el de Ari, como paquete) y Portal
Doc (piloto con la clínica del tío de Marcel; se para en el mes 12 si no hay clínica de pago).
La exportación de aceite, almendra y naranja queda para **después** de la empresa 1.

## Idea de Rafa (2-nov-2026, pendiente de cerrar)

**Ojo: este documento es del 17-oct; la estructura vigente es la del 1-nov (Codeintime 50/25/25
Rafa/Christian/Miguel por la SL de Ari, CRM 50/50 con Ari, Paula fuera).**
Cuando el CRM de Ari y AQO estén terminados, venderlos a otros clientes como herramientas más del
catálogo, dentro de la SL junto con Codeintime. Miguel lleva el marketing y Christian el desarrollo.
Christian y Miguel ayudan también a José María en la línea industrial. Rafa solo monta la estructura.
Antes de vender: permiso por escrito de Ari y de AQO para revender (el código lo pagaron ellos), y
ver con Scala Value cómo pasar contratos y cobros de la LLC a la SL.

## Durante el descanso

- **Codeintime LLC** (a nombre de Rafa) **no se cierra**: la necesita para AQO y el CRM de Ari.
  Ponerla al día con Scala Value: estado en wyobiz.wyo.gov (annual report de julio), 5472 + 1120 de
  2025 (multa de hasta 25.000 $) y la contabilidad de 2025. Fechas fijas: 1 de julio y 15 de abril.
- AQO y el CRM de Ari los lleva Christian.

## Líneas rojas (ya habladas)

- Nada de operar cuentas con la contraseña de otra persona ni con VPN.
- Nada de ocultar ingresos a Hacienda: se cobra con retención y se declara.
- Nada de dar a Christian y Miguel un porcentaje en papel que no se respeta.

## Archivos

| Ruta | Qué es |
|---|---|
| `build.py` | Genera todos los PDF. Uso: `.venv/bin/python build.py` (el venv tiene pypdf) |
| `pdf/00-plan-general.pdf` | Plan general: roles, estructura legal, circuito, reparto, ausencias, pacto, 90 días |
| `pdf/01…04-rol-*.pdf` | Un documento de una página por persona |
| `pdf/05-plan-de-negocio.pdf` | Plan de negocio de la empresa 1: productos, precios, fases e hitos |
| `html/` | HTML intermedio de cada PDF |
| `alternativa-tres/` | Versión descartada: tres socios al 33 % (sin Paula) |
| `alternativa-cuatro-socios/` | Versión descartada: cuatro socios al 25 % |

Nota del reconocimiento de voz de Rafa: «Pablo» suele ser Paula o Claude, y «Meru» es Mercury.
