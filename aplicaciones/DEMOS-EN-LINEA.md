# Demos en línea (punto 12 del plan)

Demos de los productos de salida publicadas en un servidor, para abrirlas desde cualquier ordenador con el navegador.
Solo datos de demo: empresas, clientes y facturas inventados; IA en modo demo; Hacienda (AEAT) simulada; WhatsApp simulado;
el correo de la demo no sale del servidor. Puesto en marcha el 30-oct-2026.

## Cómo entrar

1. Abrir la dirección del producto. El navegador pide **usuario y contraseña**: usuario `demo` y la clave del producto
   (tabla de abajo). El navegador la recuerda.
2. Dentro, la pantalla de entrada de la app ya tiene los **usuarios de demo con un botón de un clic** (cada uno ve la app con
   un papel distinto). La contraseña que aparece escrita en esa pantalla es la de la app y solo sirve después de la puerta.

Las claves de la puerta son solo para comerciales: no se mandan a clientes ni se ponen en ningún documento de venta.
Si un cliente quiere probarla solo, se le enseña en una reunión o se le pide a Rafa una clave aparte.

## Productos

| Producto | Dirección | Puerta (usuario `demo`) | Usuarios de la app (botones de un clic) | Qué enseñar |
|---|---|---|---|---|
| **Enlace Fiscal** | https://enlace-fiscal.3-250-235-148.sslip.io | `Ef-5WJp-LvuH-AaVG` | Contraseña `Enlace2026!`. `administracion@plasticsxuquer.demo` (cliente), `informatica@plasticsxuquer.demo` (informático del ERP), `gestoria@valldalbaida.demo` (gestoría con 5 clientes), `soporte@codeintime.demo` (Codeintime), `administracion@juguetescoloma.demo` (tramo «Verifactu»), `administracion@moblescostera.demo` (muebles, DDS de la EUDR) | Guion: `sectores/transversal/enlace-fiscal/repo/docs/DEMO.md` (en GitHub: `codeintimes/enlace-fiscal`, `docs/DEMO.md`) |
| **Pedidia** | https://pedidia.3-250-235-148.sslip.io | `Pd-bwfC-tyQu-seJc` | Contraseña `Pedidia2026!`. `oficina@pedidia.demo` (oficina de pedidos), `admin@pedidia.demo` (dirección), `comercial@pedidia.demo` (consulta) | Guion «Demo de 10 minutos» del `README.md` de `sectores/transversal/pedidia/repo` (en GitHub: `codeintimes/pedidia`); Pedidia no tiene `docs/DEMO.md` |
| Fabricante 24/7 | todavía no está en línea | (reservada `Fb-vksg-ReiR-DtPi`) | | Ver «Lo que falta» |
| Clínica llena | todavía no está en línea | (reservada `Cl-fR83-TSG2-y4FU`) | | Ver «Lo que falta» |
| Promotora | todavía no está en línea | (reservada `Pr-miBd-SUa4-7ndp`) | | Ver «Lo que falta» |

### Enlace Fiscal: qué funciona en línea
- Panel con la cuenta atrás, Verifactu con la cadena de registros, el PDF con el QR, factura electrónica B2B (emitidas,
  recibidas, plazo de 4 días), cartera de la gestoría con el semáforo, tramos y cuotas de reventa, alta de un cliente con el
  tramo recomendado, declaración responsable.
- **Origen → Recibir/Simular la exportación de esta noche** (como `informatica@…`): en unos segundos las facturas salen
  registradas y con el PDF sellado.
- **Diagnóstico** con la muestra de Plàstics Xúquer (AS/400): medidor, errores explicados e informe en PDF.
- Mobles La Costera con el número de DDS de la EUDR en la factura; Juguetes Coloma con «Pasar a Completo B2B».
- La escena del vídeo «Leer de su ERP» (empresa de 12 M€ con **Sage 200**) y la tarjeta «ERP estándar · Sage 200» necesitan
  Conectores ERP con SQL Server y Odoo, que no caben en este servidor: en línea se enseña el diagnóstico con la muestra del
  AS/400 y, para el tramo recomendado, **Cartera → Dar de alta un cliente** con 12.000.000 € y «Sage 200» (el tramo
  «Completo B2B» sale recomendado solo).

### Pedidia: qué funciona en línea
- Bandeja de Hidrotermia Levante con seis semanas de pedidos (389), lo dudoso en rojo y ámbar, clientes con sus
  equivalencias aprendidas, retorno con horas y euros ahorrados.
- **Buzones → Simulador**: el pedido por **correo** llega de verdad al buzón de pruebas del servidor y Pedidia lo recoge
  solo; **WhatsApp** con texto, foto y **nota de voz** («lo de siempre…»), con el móvil del simulador.
- **Aprobar y enviar al ERP**: en línea el ERP de destino es un **fichero CSV** (se ve en la pestaña de envíos con el contenido
  exacto) en lugar de Sensobox. La escena de Hortanova (paquete Distribuidor con Odoo) necesita Conectores ERP y no está en
  línea.

## Reiniciar la demo

- **Cada noche a las 04:30** (hora de Irlanda, 05:30 en España) las dos demos vuelven solas a su estado inicial, con las
  fechas del día. Lo que se toque durante el día desaparece por la noche.
- Para dejarla limpia antes de una reunión, Rafa o Christian (necesitan la clave SSH del servidor y que su IP esté permitida):
  ```
  ~/projects/codeintime/sectores/_demos-en-linea/desplegar.sh reiniciar enlace-fiscal   # ~30 s
  ~/projects/codeintime/sectores/_demos-en-linea/desplegar.sh reiniciar pedidia         # ~70 s
  ~/projects/codeintime/sectores/_demos-en-linea/desplegar.sh reiniciar todos
  ```
- Subir una versión nueva de la app (después de cambiar el código en local): `desplegar.sh enlace-fiscal`, `desplegar.sh
  pedidia` o `desplegar.sh todos`. Estado del servidor: `desplegar.sh estado`.

## Cómo está montado (para quien lo mantenga)

- Servidor: el EC2 de Andex/trading-agent (`t4g.small`, 2 vCPU ARM, 1,8 GB de RAM, eu-west-1), el mismo de Andex y de
  «empresa como código». Caddy con certificado automático y la convención `<app>.3-250-235-148.sslip.io`; cada demo en su
  fichero `/etc/caddy/demos/<app>.caddy` (importado al final del `Caddyfile`; se valida antes de recargar).
- Servicios `demo-nucleo-ia`, `demo-enlace-fiscal`, `demo-enlace-fiscal-fiscal` (PHP, AEAT simulada), `demo-pedidia` y
  `demo-pedidia-correo` (buzón de pruebas), cada uno con su límite de memoria; PostgreSQL 16 del sistema solo en localhost.
  Código en `~/demos/src`, registros en `~/demos/logs` (se recortan solos), reinicio en `~/demos/reiniciar.sh`.
- Scripts: `~/projects/codeintime/sectores/_demos-en-linea/` (`desplegar.sh`, `servidor/*.sh`); claves en `claves-demo.env`
  (no se sube a ningún repo).
- Si cambia la IP del servidor, cambian las direcciones: `IP_GUIONES=<nueva> HOST=ubuntu@<nueva-ip> ./desplegar.sh todos`.

## Lo que falta: Fabricante 24/7, Clínica llena y Promotora

No caben en el servidor actual sin poner en riesgo lo que ya corre. Antes de las demos quedaban 1,25 GB de memoria libres;
con nucleo-ia, Enlace Fiscal y Pedidia quedan unos 730 MB, que son el margen de seguridad de Andex y de «empresa como código».

| Producto | Apps | Memoria aproximada |
|---|---|---|
| Fabricante 24/7 | Conformia + Averix + Ofertec (configurador 3D) | ~450 MB |
| Clínica llena | Pacientia (Next.js + servicio fiscal PHP, con Anamnia dentro) + Portal Doc (Nest + Angular) + Retoma + Descuelga | ~850 MB |
| Promotora | Promora (Nuxt) + Zaguán + Repasa | ~450 MB |

Propuesta: **un segundo servidor `t4g.medium`** (2 vCPU ARM, 4 GB de RAM) en eu-west-1 para los tres, con IP fija (Elastic
IP) para que las direcciones no cambien, disco de 20 GB y el mismo `desplegar.sh` (variables `HOST` e `IP_GUIONES`).
Coste: 26,86 $ (instancia) + 3,65 $ (IPv4) + 1,76 $ (disco) = **~32 $/mes, unos 30 €/mes**. Con lo actual (0 € añadidos)
queda dentro de los 80 €/mes. Alternativa: ampliar el servidor actual a `t4g.large` (8 GB, +40 $/mes, ~37 €), pero obliga a
pararlo (cambia la IP y con ella las direcciones de Andex y de la empresa) salvo que antes se le ponga una IP fija.
Necesita la aprobación de Rafa porque es un recurso de pago nuevo.
