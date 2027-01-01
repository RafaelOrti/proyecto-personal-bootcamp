# Programa piloto — candidatos (uso interno)

Punto 14 de `sectores/PLAN.md`. Hecho el 30-oct-2026. Nada se ha enviado: los correos están en
[`CORREOS.md`](CORREOS.md) para que Rafa los revise y los mande él.

- Dossier: [`dossier.html`](dossier.html) → [`Programa-piloto-dossier-comercial.pdf`](Programa-piloto-dossier-comercial.pdf)
  (6 páginas; se regenera con `node build-pdf.mjs`, mismo método que el dossier de Enlace Fiscal).
- Condiciones del piloto tal como van en el dossier: implantación al 50 %, tres meses de cuota incluidos,
  cuota congelada 24 meses, 90 días, cinco plazas (una por producto de salida). A cambio: cifras reales
  medidas antes y después, testimonio firmado y vídeo de un minuto, permiso para usar el caso, una persona de
  referencia una hora a la semana y dos llamadas de referencia al año.
- **Decisión de Rafa antes de enviar nada**: esas condiciones son una propuesta. Cuestan dinero (la mitad
  de la implantación y tres cuotas), así que las valida Rafa y, por la regla de la carpeta, se hablan con
  Christian antes de publicarlas. Si cambian, se tocan en `dossier.html` (páginas 1, 2, 5 y 6) y en los correos.

## Resumen

14 candidatos: **7 reales** (aparecen en los ficheros con nombre de empresa o de contacto) y **7 perfiles a
buscar** (tipo de empresa que hay que pedir a la red; no son empresas concretas).

| # | Candidato | Tipo | Red | Producto del piloto |
|---|---|---|---|---|
| 1 | Aqo Producciones (Iván Iguala León) | Real | AQO / Paula | Enlace Fiscal |
| 2 | Checa Asesores (David) | Real | Gestoría | Enlace Fiscal (multiempresa) |
| 3 | Soluciones Inmobiliaria (Ariadna) | Real | Ariadna | Promotora (comercial IA) |
| 4 | La promotora de la web con catálogo de viviendas | Real, sin nombre en los ficheros | Ariadna | Promotora |
| 5 | Morel (Pablo; María José Morell en copia) | Real | Ariadna (vía Jovempa) | Fabricante 24/7 |
| 6 | Clínica del tío médico de Marcel | Real, sin nombre en los ficheros | Marcel | Clínica llena |
| 7 | Promociones Igualada | Real | Cliente propio de Codeintime | Promotora |
| 8 | La gestoría de Aqo Producciones | Perfil a buscar | AQO / Paula | Enlace Fiscal (multiempresa) |
| 9 | Distribuidor con reparto de la cartera de Paula y AQO | Perfil a buscar | Paula / AQO | Pedidia |
| 10 | Fabricante o distribuidor con oficina de pedidos de Jovempa | Perfil a buscar | Ariadna (Jovempa) | Pedidia |
| 11 | Fabricante de maquinaria de la red de Paula | Perfil a buscar | Paula | Fabricante 24/7 |
| 12 | Clínica o grupo de 2-5 clínicas conocido de Marcel | Perfil a buscar | Marcel | Clínica llena (grupo) |
| 13 | Promotora de obra nueva de la cartera de Ariadna | Perfil a buscar | Ariadna | Promotora |
| 14 | Gestoría de la Marina Alta de las jornadas Verifactu | Perfil a buscar | Gestorías (CREAMA y Cámara de Dénia) | Enlace Fiscal |

Cobertura de las cinco plazas: Enlace Fiscal 4 · Pedidia 2 · Fabricante 24/7 2 · Clínica llena 2 · Promotora 4.
Pedidia es la plaza con menos candidatos reales: ninguno de la red tiene nombre todavía.

Lista rescate: la oferta «Rescate de software» aún no tiene lista (la prepara otro agente). Cuando exista,
sus empresas con programa propio son candidatas naturales a la plaza de Enlace Fiscal.

## Fichas

### 1. Aqo Producciones — Iván Iguala León (real)
- **Red:** AQO; llegó por Paula.
- **Sector:** producción de eventos.
- **Producto:** Enlace Fiscal. Ya trabajamos con ellos (gestión de eventos, facturas con IA, Contalia con
  sincronización con A3): sus facturas salen de programas que conocemos y Enlace Fiscal las deja en Verifactu
  sin cambiar de programa. Además es el cliente que más rápido puede dar cifras y testimonio (ya hay un
  borrador de testimonio suyo) y la puerta a su gestoría (candidato 8).
- **Ojo interno:** en `estrategia-crecimiento-oct-2026.md` la pelota estaba en su tejado para definir el
  módulo principal; el correo del piloto se puede mandar en el mismo hilo.
- **Fuentes:** `~/empresa/codeintime/clientes/aqo/CONTEXTO.md`, `~/empresa/codeintime/clientes/aqo/reunion-25sep-2026.md`,
  `~/empresa/marketing/testimonios-borradores.md` (§1), `~/empresa/marketing/estrategia-crecimiento-oct-2026.md` (l. 148).

### 2. Checa Asesores — David (real)
- **Red:** gestorías. Contestó el 5-oct-2026 a la campaña `gestorias-verifactu` («Re: mi correo anterior»);
  está en `respondidos.txt`. Correo `info@checaasesores.com`, Almoines (Gandia).
- **Sector:** gestoría y asesoría.
- **Producto:** Enlace Fiscal multiempresa: Verifactu de toda su cartera antes de julio de 2027, con cuota
  de reventa para la gestoría (90/150 € por cliente según `PLAN.md` 24a). El piloto con sus primeros
  clientes le da el caso para venderlo al resto.
- **Ojo interno:** leer su respuesta del 5-oct en `info@codeintime.com` antes de enviar; el correo está
  escrito para seguir esa conversación.
- **Fuentes:** `~/empresa/marketing/campanas/c/gestorias-verifactu/lista.csv`, `~/empresa/marketing/campanas/respondidos.txt`,
  `~/empresa/marketing/campanas/logs/revision.log` (2026-10-06).

### 3. Soluciones Inmobiliaria — Ariadna (real)
- **Red:** Ariadna (es la propia red).
- **Sector:** inmobiliaria.
- **Producto:** Promotora, empezando por el comercial con IA (Zaguán) encima del CRM que le está haciendo
  Christian: atiende sus contactos 24 horas por WhatsApp en diez idiomas y agenda visitas.
- **Por qué:** su caso arrastra al resto de su cartera, que es exactamente el canal de la Promotora.
- **Fuentes:** `~/empresa/marketing/testimonios-borradores.md` (§5), `~/empresa/aplicaciones/LEEME.md` (l. 21),
  `~/empresa/aplicaciones/construccion-inmobiliaria/SECTOR.md`.

### 4. La promotora de la web con catálogo de viviendas (real, sin nombre en los ficheros)
- **Red:** Ariadna. El testimonio de Ariadna dice que Codeintime le hace «la web de la promotora con catálogo
  de viviendas y formulario de visita al comercial».
- **Sector:** promoción de obra nueva.
- **Producto:** Promotora completa (Promora + Zaguán + Repasa): el edificio en 3D por estado, comercial IA
  24/7 y la postventa de la entrega de llaves. Encaja de lleno con lo que ya le estamos construyendo.
- **Antes de enviar:** pedir a Ariadna el nombre de la promotora y del director comercial. El correo va a
  Ariadna para que lo reenvíe.
- **Fuente:** `~/empresa/marketing/testimonios-borradores.md` (§5).

### 5. Morel — Pablo (pablo@morel.art), María José Morell en copia (real)
- **Red:** Ariadna, vía Jovempa (primera oportunidad del canal, 27-jul-2026).
- **Sector:** interiorismo, mobiliario y piezas a medida de gama alta (unas 100 referencias); salida a Japón,
  Emiratos, Arabia Saudí, Reino Unido, Marruecos y Miami.
- **Producto:** Fabricante 24/7, por su configurador 3D: el cliente compone la pieza a medida (acabados,
  medidas, materiales) y la oferta sale sola, en su idioma. Pablo ya dijo «Vale estupendo!!!» a enseñar el 3D
  en una web; esto es el paso siguiente.
- **Ojo interno:** se presenta como continuación del visor 3D, no como otro proyecto suelto.
- **Fuente:** `~/empresa/codeintime/clientes/morel/CONTEXTO.md` (§1, §3, §7.bis).

### 6. Clínica del tío médico de Marcel (real, sin nombre en los ficheros)
- **Red:** Marcel.
- **Sector:** clínica privada.
- **Producto:** Clínica llena (Pacientia + Anamnia + Portal Doc + Retoma + Descuelga). Portal Doc ya es su
  piloto; el programa completa el resto del paquete y da a Marcel el caso con euros recuperados para
  venderlo en València.
- **Antes de enviar:** confirmar con Marcel el nombre del médico y de la clínica. El correo va a Marcel.
- **Fuentes:** `~/empresa/CLAUDE.md`, `~/empresa/sociedad/CONTEXTO.md` (l. 57), `~/empresa/aplicaciones/LEEME.md` (l. 22).

### 7. Promociones Igualada (real)
- **Red:** cliente propio de Codeintime (aparece en la sección de clientes de la web; el origen no está anotado).
- **Sector:** por el nombre, promoción; los ficheros no lo detallan.
- **Producto:** Promotora, si su actividad es la promoción de vivienda.
- **Antes de enviar:** confirmar actividad y contacto; en los ficheros no hay ni web ni persona.
- **Fuente:** `~/empresa/codeintime/consultoria.md` (§6), `~/empresa/codeintime/clientes/CONTEXTO.md`.

### 8. La gestoría de Aqo Producciones (perfil a buscar)
- **Red:** AQO. Era una de las peticiones de la reunión del 25-sep: que Iván nos presente a su gestoría.
- **Producto:** Enlace Fiscal multiempresa para la cartera de la gestoría.
- **Cómo se consigue:** el correo 1 pide a Iván la presentación; el correo 8 es el que va a la gestoría
  cuando la presente.
- **Fuente:** `~/empresa/codeintime/clientes/aqo/reunion-25sep-2026.md` (§3).

### 9. Distribuidor con reparto de la cartera de Paula y AQO (perfil a buscar)
- **Red:** Paula / AQO (empresas medianas de Valencia).
- **Perfil:** distribuidor de bebidas, alimentación o material con 20-100 empleados y administrativos
  tecleando pedidos de correo y WhatsApp.
- **Producto:** Pedidia (y, si encaja, el paquete «Distribuidor sin teclear»).
- **Fuentes:** `~/empresa/aplicaciones/CATALOGO-ABRIL-2027.md`, `~/empresa/aplicaciones/LEEME.md` (l. 24),
  `~/projects/codeintime/sectores/_investigacion/OPORTUNIDADES.md` (§5).

### 10. Fabricante o distribuidor con oficina de pedidos de Jovempa (perfil a buscar)
- **Red:** Ariadna, por Jovempa (asociación de jóvenes empresarios de Alicante).
- **Perfil:** empresa socia de Jovempa que recibe pedidos por correo, PDF o WhatsApp y los pasa a mano al ERP.
- **Producto:** Pedidia.
- **Fuentes:** `~/empresa/codeintime/clientes/ari/CONTEXTO.md`, `~/empresa/codeintime/red-contactos.md`.

### 11. Fabricante de maquinaria de la red de Paula (perfil a buscar)
- **Red:** Paula (empresas medianas e industria de Valencia).
- **Perfil:** fabricante de maquinaria o equipos que vende en la UE y necesita el CE del nuevo Reglamento
  (20-ene-2027), con técnicos de asistencia y ofertas hechas a mano.
- **Producto:** Fabricante 24/7.
- **Fuentes:** `~/empresa/aplicaciones/CATALOGO-ABRIL-2027.md`, `~/empresa/aplicaciones/industria-manufactura/SECTOR.md`.

### 12. Clínica o grupo de 2-5 clínicas conocido de Marcel (perfil a buscar)
- **Red:** Marcel.
- **Perfil:** clínica dental, de fisioterapia o de estética, o grupo pequeño, con ausencias y presupuestos sin
  aceptar.
- **Producto:** Clínica llena «grupo» (panel por clínica en Retoma).
- **Fuentes:** `~/empresa/aplicaciones/salud-clinicas/SECTOR.md`, `~/projects/codeintime/sectores/_investigacion/VENDIBILIDAD-ESPANA.md` (l. 442).

### 13. Promotora de obra nueva de la cartera de Ariadna (perfil a buscar)
- **Red:** Ariadna.
- **Perfil:** promotora pequeña o mediana de Valencia y alrededores con una promoción en venta y compradores
  extranjeros.
- **Producto:** Promotora (precio por promoción).
- **Fuentes:** `~/projects/codeintime/sectores/_investigacion/OPORTUNIDADES.md` (l. 92), `~/empresa/aplicaciones/construccion-inmobiliaria/SECTOR.md`.

### 14. Gestoría de la Marina Alta de las jornadas Verifactu (perfil a buscar)
- **Red:** gestorías. CREAMA (ADL Dénia) y Dénia Emprende (Cámara de Alicante) contestaron el 28-sep a la
  propuesta de sesión sobre Verifactu; las gestorías que asistan o colaboren son el perfil.
- **Producto:** Enlace Fiscal multiempresa.
- **Fuente:** `~/empresa/marketing/campanas/logs/revision.log` (2026-10-06), `~/empresa/marketing/campanas/respondidos.txt`.
