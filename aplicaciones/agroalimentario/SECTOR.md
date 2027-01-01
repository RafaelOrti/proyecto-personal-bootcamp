# Agroalimentario y cooperativas

Código: `/home/rafa/projects/codeintime/sectores/agroalimentario/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Cooperia | Empujar como nicho cuando haya comercial agrario; si no, **Paquete** | «Cooperativa» (Cooperia + Parcelia + Trazalia) |
| Parcelia | **Paquete** | «Cooperativa»: la cooperativa la reparte a sus socios |
| Trazalia | **Paquete** | «Planta y pedidos» (alimentación, con Lotea) y «Cooperativa» |
| Turnia (cola) | **No construir** | salvo cliente firmado |
| Collita (cola) | **No construir** | ahora; módulo de Cooperia si esta vende |

## Apps que ya tenemos
- (mockup de cooperativas en codeintime/mockups/mockup-cooperativas)
- **Trazalia** — **construida** (17-oct-2026). Trazabilidad de lotes un paso atrás y uno adelante con eventos GS1 EPCIS 2.0 (recepción por finca,
  mezcla y división, expedición con SSCC), árbol navegable, retiradas y simulacros con clientes y kilos al momento, etiquetas GS1-128 y QR Digital Link,
  APPCC de industria con PCC y exportación EPCIS 2.0 JSON-LD validada. 5 idiomas. No hace previsión ni pedidos (Cesto AI) ni liquidaciones a socios (Cooperia).
  - Ruta: `/home/rafa/projects/codeintime/sectores/agroalimentario/trazalia/` (repo privado `codeintimes/trazalia`)
  - Arranque: `cd trazalia/repo && docker compose up --build` → http://localhost:5250
  - Demo: Cítricos Ribera del Xúquer (Alzira), 3 meses de lotes y una retirada en curso. `pilar@trazalia.demo` / `trazalia2026` (calidad: `alex@trazalia.demo`).
    Antes de grabar: `docker compose exec app npx tsx src/demo/seed.ts --lang=es`.

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Parcelia** ✅ construida (17-oct) | Cuaderno de campo digital conectado al SIEX | desde cero | L |
| **Trazalia** ✅ construida | Trazabilidad de lotes, APPCC y plan antidesperdicio | OpenEPCIS / epcis2.js (Apache-2.0); reutiliza Lotea e Higiena | M |
| **Cooperia** ✅ construida (21-oct) | Entregas y liquidaciones de cooperativas | desde cero (+ mockup-cooperativas) | L |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Parcelia — construida (17-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/agroalimentario/parcelia/` (repo privado `codeintimes/parcelia`)
- Arranque: `cd .../parcelia/repo && make dev` → web http://localhost:5230 · API 5231 · PostgreSQL 5232 (`make directo` recarga la demo con fechas de hoy; `make pwa` para probar sin conexión)
- Usuario demo: `amparo.ferrer@riberenca.coop` / `Parcelia2026!` (técnica de cooperativa; hay también titulares de cítricos y de huerta, aplicador y auditora: ver README)
- Qué hace: parcelas SIGPAC en mapa (importación por referencia desde el FEGA), tratamientos validados con el registro de fitosanitarios (dosis, cultivo, plazo de seguridad, carné, ITEAF), balance de N en zona vulnerable, riegos, labores, cosechas con lote, registro sin conexión, envío al SIEX (simulador del Interfaz Único Común), informes PAC/ecorregímenes/GlobalG.A.P. y PDF, en 5 idiomas.

## Cooperia — construida (21-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/agroalimentario/cooperia/` (repo privado `codeintimes/cooperia`)
- Arranque: `cd .../cooperia/repo && make dev` → web http://localhost:5460 · API 5461 · PostgreSQL 5462 · servicio fiscal 5463 · indicador simulado 5464
  (`make directo` recarga la demo con las fechas de hoy antes de grabar; `make seed LANG=va` en otro idioma; `make parar`)
- Usuarios demo (clave `Cooperia2026!`): gerencia `salvador.peris@riberenca.coop`, administración `empar.soler@riberenca.coop`, basculista
  `toni.vercher@riberenca.coop`, técnica `amparo.ferrer@riberenca.coop`, socios `josep.bataller@hortbataller.es` (valenciano, enlazado con Parcelia),
  `mcarmen.llopis@gmail.com` y `sat.elsarcs@gmail.com` (autofacturas)
- Qué hace: báscula en tablet con lectura del indicador de peso y tique, calidades y análisis con valoración al momento, precios por calidad y campaña,
  anticipos y liquidaciones con REAGP, IVA, retención de IRPF, recibos y autofacturas VERI*FACTU, SEPA y UBL B2B, acuerdo de campaña y contratos de la
  Ley de la Cadena Alimentaria con exportación para la AICA, app y portal del socio en 6 idiomas, estadísticas de campaña y API v1.
- No solapa: parcelas y cuaderno en **Parcelia** (sincroniza socios y parcelas por API y lee el plazo de seguridad), cada entrada crea el lote EPCIS en
  **Trazalia**, contabilidad en **Facturnia** (303 casilla 42 y 111). Collita y Verdalia reutilizarán su API v1 de entregas y liquidaciones.
- Precio orientativo: implantación 6.000-9.000 € + cuota 3.000-5.400 €/año según socios (primer año 9.000-14.400 €).

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/agroalimentario/<app>/comercial/`.

## Módulo Bodegas de Cooperia — construido (28-oct-2026)
- Código: dentro de Cooperia (`sectores/agroalimentario/cooperia`, repo `codeintimes/cooperia`) y API v1 nueva en Trazalia (transformaciones y expediciones EPCIS).
- Arranque: `cd .../cooperia/repo && make bodega` → web http://localhost:5466 · API 5467 (base `cooperia_bodega`, Riberenca sigue en 5460). Antes de grabar: `make directo-bodega`.
- Demo: Vinícola del Magro, Coop. V. (Utiel, DOP Utiel-Requena), 300 socios, vendimia 2026 cerrada. Usuarios (clave `Cooperia2026!`): enóloga `lucia.monteagudo@vinicolamagro.coop`, administración `rosa.garcia@vinicolamagro.coop`, socia `pilar.ortiz@gmail.com`.
- Qué hace: uva con grado y sanidad al depósito, elaboración, trasiegos, coupages, embotellado, ventas con e-DA, trazabilidad parcela→botella, INFOVI mensual automática, bodega en 3D, «Mi vino» del socio. Se vende como módulo de Cooperia: +4.000-7.000 € y +100-200 €/mes.
