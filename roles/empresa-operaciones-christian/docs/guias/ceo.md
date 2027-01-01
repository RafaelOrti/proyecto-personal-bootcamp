# Guía del CEO: la empresa en 10 minutos al día

Casi todo va solo. Lo que te toca a ti está en **negrita**.

## Lo que pasa sin que hagas nada

| Cuándo | Qué hace el sistema | Te llega a Cliq |
|---|---|---|
| L-V 9:00 | Revisa los cobros y prepara los recordatorios de los días 7 y 15 | Lista de lo pendiente y **las llamadas que tocan (30 días)** |
| Día 1 | Factura las cuotas de mantenimiento | Facturas emitidas |
| Día 10 | Informe del mes con KPI y qué mejorar | Resumen y PDF en Drive |
| Día 1 y a diario | Renovaciones: aviso 30 días antes y subida con IPC en el aniversario | Avisos de renovación |
| Lunes 8:00 | KPI de la semana de cada rol | Resumen con ✅ y ❌ |
| Día 5 | Liquidación con los pagos preparados | **Aprueba otra persona** (`./empresa aprobar-pagos`) |
| Último día del mes | Factura de la LLC y horas extra de mantenimiento | Facturas emitidas |
| Días 10 de ene, abr, jul y oct | Resumen de IVA del trimestre para la gestoría | PDF en Drive |
| Cada noche | Copia todo a Google Drive | — |

## Lo que haces tú, en Claude Code (abre la carpeta del repositorio)

| Situación | Escribe | Tiempo |
|---|---|---|
| Hay reunión grabada con un cliente | `/presupuesto ruta/de/la/transcripción` | 1 min |
| Llega un aviso 🟠 de presupuesto | **Revisa `interno.md` y** `./empresa aprobar PRES-…` | 2 min |
| El cliente firma, hay hito o entrega | `/facturar Clínica X ha firmado` | 30 s |
| Entra un pago en el banco | `/facturar Clínica X ha pagado F-2026-0003` | 30 s |
| Recordatorios preparados | `/cobros` → **lee y envía los borradores** | 2 min |
| El cliente firma: contrato | `./empresa contrato PRES-…` | 30 s |
| Un cliente abre una incidencia | Operaciones: `./empresa ticket PRES-… "qué pasa" --gravedad grave` | 30 s |
| Hace falta un panfleto o dossier | `/material panfleto para clínicas dentales` | 2 min |

## Dónde está cada cosa

- Google Drive → `Empresa/`: `presupuestos/`, `facturas/AAAA/`, `informes/`, `material/`, `clientes/`, `correos/borradores/`.
- Claves (Drive, Cliq): en `config.local.yaml` de tu equipo; nunca en el repositorio.
- Reglas de precios, márgenes y mantenimiento: `empresa.yaml`. Si cambian, se cambian ahí y todo lo demás las sigue.

## Reglas que el sistema ya aplica por ti

Precio mínimo = coste ÷ 0,30 (30 % del comercial + 40 % de margen) · nunca menos de 1.450 € ·
pagos 40/30/30 · facturas a 15 días · ningún correo sale sin que alguien lo lea.
