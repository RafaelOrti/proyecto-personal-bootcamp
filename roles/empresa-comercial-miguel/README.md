# Plantilla de empresa

La empresa entera descrita como código, con sus automatizaciones. Objetivo: que nadie pierda tiempo
en lo que se puede automatizar, y que el CEO herede todo sin depender de Rafa ni de Paula.
Para la siguiente empresa se copia el repositorio y se cambia `empresa.yaml`.

| Archivo | Qué es |
|---|---|
| `empresa.yaml` | Fuente de verdad: precios, márgenes, roles, mantenimiento… todo sale de aquí |
| `./empresa` | Las automatizaciones (`./empresa -h`) |
| `.claude/commands/` | `/presupuesto`, `/facturar`, `/cobros`, `/informe`, `/material` para Claude Code |
| `docs/guias/ceo.md` | La guía de una página para quien lleva el día a día |
| `docs/guias/nube.md` · `cliq.md` | Conectar Google Drive y Zoho Cliq (una vez) |
| `docs/guias/nueva-empresa.md` | Aplicar la plantilla a otra empresa cambiando solo el YAML |
| `install.sh` · `install.ps1` | Instalación en Linux (cron) o en Windows (tareas programadas + acceso directo) |
| `./empresa web` | La herramienta en el navegador: simulador, panel, comandos y archivos |
| `archivo/` | Documentos generados; se sube a Drive, nunca a git |
| `diagramas/` | Mapa de la empresa en draw.io, generado desde el YAML |
| `docs/estructura-fiscal.md` | Holding + una SL por negocio, IVA, por qué la LLC va aparte |

## Empezar

```bash
./install.sh                                     # Linux, una vez por equipo (Windows: install.ps1)
./empresa web                                    # abre la herramienta en el navegador (Windows: empresa.bat web)
```

En el navegador, cada equipo ve solo los comandos de su rol. Administración y CEO tienen además el
**simulador**: elige cliente (España, UE o fuera), quién lo trae, horas, rebaja, desvío, horas extra,
cobro (puntual, tarde o impago) y fase, y recorre el proyecto entero hasta el reparto del dinero en una
empresa temporal, sin tocar los datos reales.

## Probarlo todo

```bash
.venv/bin/python tests/prueba_completa.py          # 66 comprobaciones: un paquete por rol, datos reales y simulador
.venv/bin/python tests/prueba_completa.py --dejar  # y conserva la carpeta para ver PDF y paneles
```

## Comandos

| Área | Comandos |
|---|---|
| Comercial | `lead`, `leads`, `lead-estado`, `presupuesto`, `importar`, `contrato`, `firmado`, `material`, `pdf` |
| Reuniones | `grabar`, `vigilar-reuniones`, `transcribir` (lo normal: Meet graba solo, ver docs/guias/reuniones.md) |
| Operaciones | `horas`, `avance`, `hito`, `ticket`, `ticket-horas`, `ticket-cerrar` |
| Dirección | `aprobar`, `factura`, `cobrada`, `cobros`, `cuotas`, `horas-extra`, `renovaciones`, `liquidacion`, `aprobar-pagos`, `factura-llc`, `impuestos`, `calendario`, `informe`, `kpi` |
| Todos | `panel`, `paquete`, `subir`, `avisar` |

## Regenerar el diagrama

```bash
.venv/bin/python tools/generar_drawio.py --preview
```

Coste: cero, salvo la cuenta de Claude Code de cada persona (Chrome para los PDF, rclone para Drive,
Zoho Cliq gratis para los avisos).
