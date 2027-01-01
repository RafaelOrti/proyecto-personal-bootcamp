# Material para los comerciales

Movido aquí desde `projects/comerciales` el 3-oct-2026. Herman Chocron queda fuera (descartado).
El generador de leads que estaba aquí (`scrapping-app`) es un proyecto y ahora está en
`projects/crm/scrapping-app`.

## Estructura

```
Comerciales/
├── Guia-CTO.pdf                    todo resumido para Christian: carpetas, comerciales, precios y ficha de cada herramienta
├── Todos/<Idioma>/<herramienta>/   todas las herramientas, aunque no sean del sector de nadie, una carpeta por idioma
│                                   (Español, English, Deutsch, Français, Italiano): vídeos, dossier y puntos de dolor
│                                   (traducciones: <original>-en|de|fr|it.pdf junto a cada original); se rellenan solas
│     │   (cada herramienta, aquí y en Agentes/, en tres subcarpetas con el nombre en su idioma: Vídeos sin voz /
│     │    Vídeos con voz / Documentación; en inglés Videos without voice-over / Videos with voice-over / Documents)
│     ├── <herramienta> - PC.mp4
│     ├── <herramienta> - Movil.mp4
│     ├── <herramienta> - PC con voz.mp4 / Movil con voz.mp4   locución: Amazon Polly: Raúl en español; Brian, Daniel, Rémi y Lorenzo en en/de/fr/it
│     ├── <herramienta> - Dossier comercial.pdf
│     └── <herramienta> - Puntos de dolor.pdf    para el comercial: qué le duele al cliente, cuánto le cuesta (con fuentes) y cómo lo resuelve la herramienta
│                                   (en cada idioma, ambos con el título traducido: Sales brochure / Pain points,
│                                   Vertriebsbroschüre / Pain Points, Dossier commercial / Points de douleur,
│                                   Dossier commerciale / Punti critici)
│                                   Los vídeos también: Mobile / with voice-over (en), Mobil / mit Sprecher (de),
│                                   Mobile / avec voix off (fr), Mobile / con voce (it); en Inspecheck-Auto, Client /
│                                   Technician (en), Kunde / Techniker (de), Client / Technicien (fr), Cliente / Tecnico (it)
├── scripts/                        los scripts que generan todo (ver abajo)
└── Agentes/<Comercial>/
      ├── Descripcion-<Comercial>.pdf   quién es, sus sectores y qué herramientas le tocan en cada uno
      ├── Como-vender-<Comercial>.pdf   dossier para él: proceso, ficha de cada sector y de cada herramienta
      ├── Resumen-<Comercial>.pdf       USO INTERNO (valoración y apuntes de la entrevista): no se le envía
      └── <Sector>/<Herramienta>/       solo Daniel van der Vlag: vídeos, dossier y puntos de dolor en inglés de cada sector (enlaces a Todos/English)
```

Los vídeos, dossieres y puntos de dolor son **enlaces duros** a los originales de cada proyecto (índice en
`projects/codeintime/videos/DONDE-ESTAN-LOS-VIDEOS.md`): no ocupan espacio de más. Si se regraba un
vídeo o se cambia un dossier, hay que volver a ejecutar `python3 scripts/montar_carpetas.py`, que rehace
las carpetas y avisa de lo que falte.

## Scripts (en `scripts/`)

Se ejecutan desde cualquier sitio (`python3 scripts/<script>`); escriben en esta carpeta.

| Script | Qué hace |
|---|---|
| `datos_sectores.py` | Sectores de cada comercial, herramientas por sector y ficha de cada sector |
| `herramientas.py` | De dónde sale el vídeo de PC, el de móvil y el dossier de cada herramienta, y qué carpetas le tocan a cada sector |
| `montar_carpetas.py` | Monta `Todos/<Idioma>/<Herramienta>/`, también el español (el 9-oct se probó ordenarlo por sector y se deshizo el mismo día). Ya no hay `Todos-Sectores/` ni subcarpetas en `Agentes/`, salvo `Agentes/Daniel-van-der-Vlag/<Sector>/<Herramienta>/` (vídeos, dossier y puntos de dolor en inglés) |
| `generar_puntos_dolor.py` | `<Herramienta>-puntos-de-dolor.pdf` (y su HTML fuente) junto al dossier de cada proyecto; textos en `puntos_dolor_datos.py`, fuentes con enlace en `puntos_dolor_fuentes.py`. Después, `montar_carpetas.py` |
| `generar_formacion_daniel.py` | Documentación de Formación de Daniel Granell (cómo organizarla, dossier y puntos de dolor para vender cursos, sin precios ni FUNDAE, con capturas de la plataforma) en `scripts/salida-formacion-daniel/`; `montar_carpetas.py` la pone en `Agentes/Daniel-Granell/Herramientas/Formación/Documentación` en lugar de los PDF genéricos |
| `generar_descripcion.py` | `Descripcion-<Comercial>.pdf` |
| `generar_como_vender.py` | `Como-vender-<Comercial>.pdf` (precios de `empresa/marketing/precios-oficiales.md`) |
| `generar_resumen.py` | `Resumen-<Comercial>.pdf` (interno) |
| `generar_guia.py` | `Guia-CTO.pdf`: resumen de todo para Christian |
| `subir_drive.sh` | Sube la carpeta a Drive con rclone (opcional; también se puede arrastrar) |

## Comerciales

| Carpeta | Sectores |
|---|---|
| `Agentes/Lorenzo-Morbiani/` | Automoción, Mudanzas, Retail |
| `Agentes/Pedro-Latorre/` | Alquiladoras de maquinaria, Industria e ingeniería, Construcción y reformas, Contabilidad |
| `Agentes/Daniel-Granell/` | `Herramientas/Formación/` (socio de la plataforma) y `Herramientas/Agente comercial/`: Banca, Gestorías y asesorías, Pymes |
| `Agentes/Manuel-Duenas/` | Telecos, Distribuidores, Contabilidad, Banca (Ecuador) |
| `Agentes/Aleix-Aracil/` | Concesionarios, Talleres (Alicante). Desde el 14-oct-2026 solo recibe las versiones **-mod** (`Herramientas/<app>-mod/`) |
| `Agentes/Daniel-van-der-Vlag/` | Instalaciones y mantenimiento, Logística y transporte, Inmobiliarias (Madrid; provisional, sacado del CV hasta la entrevista del 7-oct) |

## Herramientas (carpetas de `Todos/<Idioma>/`)

| Carpeta | Qué es | Sale en |
|---|---|---|
| `Inspecheck` | Inspecciones de calidad: checklists, fotos, defectos, informe | Inspecheck en todo lo que no es automoción |
| `Inspecheck-Auto` | Taller: entrada, inspección, presupuesto aprobado en el móvil, factura | Automoción, concesionarios, talleres |
| `Synchronex` | RRHH: fichajes, cuadrantes, vacaciones | RRHH |
| `Contalia` | Facturas automáticas | Facturas automáticas |
| `Sensobox` | «Tu negocio sin Excels» | «Sin Excels» |
| `Formacion` | Teleformación FUNDAE | Formación |
| `Cesto` | Pedidos restaurante-proveedor (proyecto de un cliente: se enseña como ejemplo) | Retail |
| `Llamadas`, `Archivo` | Recepcionista telefónica con IA y asistente interno | Chatbots (no hay app propia de chatbot: se enseñan como ejemplo) |
| `Advisa`, `Test-MiFID`, `Informe-de-costes`, `Compilo`, `Fondia` | Productos de banca (Banca Labs): asesoramiento y carteras, test MiFID II, informe ex post de costes, boletas de suscripción (solo italianas) y datos de fondos. Dossieres en `projects/banca/banca/comercial/productos/dist/` (`build.sh`) | Banca |
| `Portal-Doc`, `Sentia` | Salud | Solo en `Todos/` (ningún comercial tiene ese sector) |
| `Enlace-Fiscal` | Verifactu y factura electrónica entre empresas para el ERP propio del cliente, sin cambiar de programa (solo vídeo de PC) | Verifactu (Contabilidad, Gestorías y asesorías) |

Verifactu se enseña con Enlace Fiscal (carpeta `Enlace-Fiscal`).

## Avisos antes de enseñar

- **Inspecheck, Inspecheck Auto y Synchronex** son código de Aktrion con otra marca: nunca nombrar
  Arrow ni Aktrion delante de nadie.
- **Cesto** (Patrick Holm) y **Contalia** (Aqo) son apps de clientes con otra marca: se enseñan
  como ejemplo de lo que hacemos.
- **Banca**: viene de código de Finametrix/Allfunds. Se ha cambiado la marca y se han quitado
  Allfunds y los clientes reales del código, pero el historial de git todavía los contiene: no dar
  acceso al código a terceros. Compilo solo tiene boletas italianas; Advisa solo está traducido de
  verdad al español.
- **Portal Doc**: confirmar con Marcel que se puede enseñar.
- **Llamadas** no hace llamadas reales todavía (faltan Vapi y Zadarma).
- **Archivo** (antes Cerebro): cada pregunta envía al modelo de IA los trozos de documento que usa; no prometer anonimización.
- **Sentia**: no repetir los sellos de su portada (ISO 27001, HIPAA, «+10.000 usuarios»).
- Lo que las apps aún no hacen (detalle en el LEEME de los vídeos de cada proyecto): Synchronex no
  planifica turnos (aprobar ausencias sí, desde oct-2026); en Inspecheck Auto la factura solo suma bien con una línea;
  en Formación la empresa no matricula sola a su plantilla y el pago es simulado; en Contalia la
  lectura con IA iba precargada en la demo.

## Versiones -mod (14-oct-2026)

`Todos/Español/Inspecheck-mod`, `Inspecheck-Auto-mod` y `Synchronex-mod`: las mismas apps con otro diseño (barra superior,
secciones renombradas, otra paleta, otro 3D y otro plano del coche), otros datos de demo y sin precios. Solo español y
sin voz. Son para comerciales a prueba (Aleix): no se pueden relacionar con los vídeos de los demás. Rama `mod` (local,
sin push) de cada copia propia; cómo se regraban, en la sección «Versión -mod» del LEEME de los vídeos de cada app.
`montar_carpetas.py` las monta (`MOD` y `SOLO_MOD`). **Ojo**: ese script borra `Todos/` entero, incluidos zips o
copias que se dejen dentro.
