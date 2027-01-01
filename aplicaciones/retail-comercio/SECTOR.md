# Retail y comercio

Código: `/home/rafa/projects/codeintime/sectores/retail-comercio/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Cajalia | **Retirada** | demo de Verifactu en TPV |
| Vitrinia | **Retirada** | demo |
| Fidelyo | **No construir** (descartada) | fidelización a 30-90 €/mes con decenas de competidores |
| cesto-ai | Fuera del estudio | sin cambios |
| **Estandia** (Visita IA) | Nueva: construida el 27-oct (segunda ronda; estado comercial lo decide Rafa) | a la central de cadenas y franquiciadoras: 12.000-20.000 € + 20-40 €/tienda/mes |

## Apps que ya tenemos
- cesto-ai — Cesto AI (de Patrick Holm, copia en codeintimes)

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Cajalia** · **construida (17-oct)** | TPV con Verifactu y TicketBAI | aryadwiputra/point-of-sales (MIT) + `nucleo-fiscal` (Verifactu-PHP y Facturae-PHP, MIT) | M |
| **Vitrinia** · **construida (18-oct)** | Tienda online con recogida en tienda | medusajs/medusa sin la carpeta Enterprise (MIT) | M |
| **Fidelyo** | Club de clientes por WhatsApp | desde cero | S |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Cajalia — construida (17-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/retail-comercio/cajalia/repo` · repo privado `codeintimes/cajalia`
- Arranque: `docker compose up --build` en `repo/` → http://localhost:5100 (panel fiscal en /fiscal)
- Demo: `admin@cajalia.demo` / `cajalia2026` (también encargada@, caja.moda@, caja.carmen@, caja.mercat@ con la misma clave)
- Datos: Moda Turia (Russafa y El Carmen) y Ultramarinos El Mercat, València; 30 días de ventas. Otros idiomas: `DEMO_LANG=de`.
- Núcleo fiscal compartido: `sectores/transversal/nucleo-fiscal` · repo `codeintimes/nucleo-fiscal` (lo reutilizará Facturnia)
- Capturas: `cajalia/capturas/` · Producto y precio: `cajalia/PRODUCTO.md`

## Vitrinia — construida (18-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/retail-comercio/vitrinia/repo` · repo privado `codeintimes/vitrinia`
- Arranque: `docker compose up --build` en `repo/` → escaparate http://localhost:5280 · panel http://localhost:5281/app · correos http://localhost:5284
- Demo enlazada con Cajalia: con Cajalia en marcha (5100), `CAJALIA_URL=http://host.docker.internal:5100 docker compose up --build`
- Demo: `admin@vitrinia.demo` / `vitrinia2026` (también `tienda@vitrinia.demo`); clienta `lucia.ferrer@example.com` / `vitrinia2026`. Otros idiomas: `DEMO_LANG=de`.
- No solapa con Cajalia: el catálogo, los precios y el stock por tienda vienen de Cajalia; los pedidos online vuelven a Cajalia como venta (ticket/factura Verifactu). Sin Cajalia usa su propio catálogo.
- Base: Medusa 2.18.0 (MIT, anterior a la licencia Enterprise). Capturas en `vitrinia/capturas/`, producto y precio en `vitrinia/PRODUCTO.md`.

## Estandia (antes «Visita IA») — construida (27-oct-2026)
- Primer producto para la **central de una cadena o franquiciadora privada**: auditoría de tiendas con fotos leídas por IA,
  acciones correctivas con foto de cierre verificada, autoevaluación del franquiciado, ruta del supervisor y mapa de la red.
- Código: `/home/rafa/projects/codeintime/sectores/retail-comercio/visita-ia/repo` · repo privado `codeintimes/visita-ia`
- Arranque: `make up` en `repo/` → http://localhost:5860 · antes de grabar `make directo` (IDIOMA=es|en|fr|de|it)
- Demo (contraseña `Bonvei2026!`): central `operaciones@bonvei.demo`, supervisor `jordi.ferrandis@bonvei.demo`,
  franquiciada `russafa@bonvei.demo`. Bonvei, 120 supermercados de proximidad en España, 6 meses de visitas.
- Escena del vídeo: `repo/docs/DEMO.md` (lineal de bebidas de Bonvei Russafa: 92 → 78 → 92). Capturas en `visita-ia/capturas/`,
  producto y precio en `visita-ia/PRODUCTO.md`. Nombre propuesto **Estandia** (sin choques; confirmar en OEPM/EUIPO).
- Integraciones: nucleo-ia (visión), Rumbix (ruta), método de firma de Recibí, modelo de Inspecheck; API v1 para Gobernalle.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/retail-comercio/<app>/comercial/`.
