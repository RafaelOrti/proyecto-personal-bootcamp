# Aplicaciones de Codeintime por sector

Todo el contexto del catálogo de software por sectores. Empezó el 16-oct-2026.

## Qué vender (21-oct-2026)
Las 10 apps que se empujan, en este orden, con el vídeo primero (detalle, mensajes y cifras en [VENDIBILIDAD.md](VENDIBILIDAD.md)):

1. **Enlace Fiscal**: Verifactu y factura electrónica B2B sin cambiar el programa de facturación.
2. **Pedidia**: los pedidos de los clientes entran solos en el ERP.
3. **Recadia + Tramea**: el WhatsApp de la gestoría contesta y recoge documentos.
4. **Cobria**: cobro de facturas vencidas por correo, WhatsApp y voz.
5. **Retoma** (con Pacientia): presupuestos, ausencias y huecos recuperados en la clínica.
6. **Promora + Zaguán + Repasa**: comercial 24/7 y postventa para promotoras.
7. **Ofertec**: ofertas técnicas en 24 horas desde el correo del cliente.
8. **Tresmin**: atención a la clientela de la Ley 10/2025, lista antes del 28-dic-2026.
9. **Averix**: asistencia técnica con IA sobre los manuales del fabricante.
10. **Ritmia + Sensobox + Lotea**: control de planta, OEE y lotes.

| Canal | Paquete | Apps | Ticket |
|---|---|---|---|
| Ariadna | «Promotora que vende de noche» | Promora + Zaguán + Repasa + Diligens; Arrendia para alquiler | 10.000-14.000 € + 550-750 €/mes |
| Marcel | «Clínica llena» | Pacientia + Portal Doc + Retoma (+ Anamnia y Descuelga) | 8.000-12.000 € + 500-700 €/mes |
| Paula/AQO y gestorías | «Asesoría aumentada» | Facturnia en marca blanca + Tramea + Recadia + Contalia; Cobria y Enlace Fiscal para sus clientes | 8.000-12.000 € + 500-700 €/mes |
| Paula/AQO, empresas medianas | «Administración sin teclear» | Contalia + Pedidia + Cobria + conciliación de AQO | 12.000-15.000 € + 700-850 €/mes |
| Paula/AQO, 50 o más empleados | «Cumplimiento 50+» | Synchronex + Paritas + Recibí + Sigilo + Alfabetiza + Trayecta | 6.000-9.000 € + 300-500 €/mes |
| Lista industrial | «Planta y pedidos» | Enlace Fiscal + Pedidia + Sensobox/Ritmia/Lotea + Trazalia + DocRuta; Averix y Ofertec en maquinaria | 12.000-20.000 € + 600-900 €/mes |
| Instaladoras y constructoras | «Constructora que licita» | Ofertec + Pliegia + Obradoc + Obrafy | 11.000-15.000 € + 600-800 €/mes |
| Servicios básicos (eléctricas, aguas, autobuses) | «Ley 10/2025 a tiempo» | Tresmin + Descuelga | 9.000-15.000 € + 400-900 €/mes |
| Revendedores (agencias y digitalizadores) | Marca blanca | Descuelga, Cobria, Recadia y Enlace Fiscal | 20 % para el canal |
| Comercial agrario | «Cooperativa» | Cooperia + Parcelia + Trazalia | 8.000-12.000 € + 3.000-5.400 €/año |

El estado comercial de cada app está en el `SECTOR.md` de su sector.

## Qué buscamos
Tener 2-3 aplicaciones propias en cada uno de los sectores que más software compran en España.
Cada una con demo, dossier PDF, puntos de dolor y vídeo, para que los socios comerciales tengan
algo que enseñar en cualquier sector.

## De dónde sale el código
- **Repos open source de GitHub con licencia permisiva** (MIT, Apache, BSD, ISC o MPL). Se copian,
  se les pone nuestra marca y diseño y se completan. Se conserva su licencia y un `ORIGEN.md` con la
  procedencia.
- **Herramientas comerciales líderes** (Holded, A3, Sage, Doctoralia…): solo sirven de referencia de
  funcionalidades públicas. No se copia su código ni su diseño.
- **REA** («Reverse Engineer Anything», github.com/morluto/rea): servidor MCP instalado en Claude
  Code el 16-oct. Se usa para entender rápido el código de los repos elegidos y de nuestras apps.
  Comando: `rea --help`.

## Los sectores
| Carpeta | Sector |
|---|---|
| `retail-comercio/` | Retail y comercio |
| `hosteleria-restauracion/` | Hostelería y restauración |
| `salud-clinicas/` | Salud y clínicas |
| `construccion-inmobiliaria/` | Construcción e inmobiliaria |
| `industria-manufactura/` | Industria y fabricación |
| `logistica-transporte/` | Logística y transporte |
| `automocion/` | Automoción |
| `asesorias-contabilidad/` | Asesorías y contabilidad |
| `legal-despachos/` | Despachos legales |
| `educacion-formacion/` | Educación y formación |
| `banca-seguros/` | Banca y seguros |
| `agroalimentario/` | Agroalimentario y cooperativas |
| `rrhh/` | Recursos humanos |
| `turismo/` | Turismo y alojamientos |
| `transversal/` | Herramientas que sirven a todos |

En cada carpeta, `SECTOR.md` recoge las apps que ya tenemos y las nuevas, e `investigacion.md`
abre el estudio del sector: mercado, normativa, líderes, repos y propuesta.

## Dónde está cada cosa
- Código de las apps: `~/projects/codeintime/sectores/<sector>/<app>/`
- Plan de trabajo y estado: `PLAN.md` (enlace a `~/projects/codeintime/sectores/PLAN.md`)
- Reglas para los agentes: `COMUN.md`
- Notas de cada agente: `~/projects/codeintime/sectores/_notas/`
- Material para comerciales: `~/empresa/Departamento comercial/` (se monta con `scripts/montar_carpetas.py`)

## Requisitos de todas las apps nuevas
- **Cada app con su propio diseño**: librería de UI, colores, tipografía y navegación distintos. La
  asignación está en `~/projects/codeintime/sectores/DISENO.md`.
- **Multidioma**: español, inglés, francés, alemán e italiano, con datos de demo en cada idioma para
  grabar los vídeos.

## Siguiente fase: lo más vendible
`OPORTUNIDADES.md` recoge el top 10 de apps nuevas con más demanda, poca competencia y encaje con nuestros canales,
más los paquetes para vender ya lo construido. `IA-TICKET-ALTO.md` recoge el top 10 de apps de IA de ticket medio-alto
(5-10 k€ o más). Se construyen intercaladas con las previstas: en cada hueco entra una prevista y una de las más
vendibles (orden en PLAN.md).

## Fases
1. Reorganizar las apps existentes por sector e investigar los 14 sectores (hecho el 17-oct).
2. Construir 2-3 apps por sector, 3 sectores a la vez.
3. Dossier PDF, puntos de dolor y vídeo de cada app.
4. Idiomas (ES, EN, DE, FR, IT y NL) y montaje en las carpetas de los comerciales.

## Calendario normativo (comprobado el 17-oct-2026)
- **Verifactu**: según el RDL 15/2025, obligatorio el 1-ene-2027 para sociedades y el 1-jul-2027 para el resto.
  Hacienda anunció el 5-oct-2026 un aplazamiento a octubre de 2028, que aún no está publicado en el BOE.
- **Factura electrónica B2B**: octubre de 2027 para empresas de más de 8 M€ y octubre de 2028 para el resto (pendiente de confirmar en el BOE).
- **Documento de control electrónico de transporte (DeCA/eCMR)**: obligatorio desde el 5-oct-2026.
- **Registro único de alquiler turístico**: anulado por el Supremo en mayo de 2026.
