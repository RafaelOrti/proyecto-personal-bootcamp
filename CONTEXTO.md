# Codeintime — mapa de la carpeta `empresa`

Organizada así el 30-sep-2026. Si buscas algo y no sabes dónde está, empieza aquí.

## Cómo se gana dinero aquí (leer antes de proponer nada)

Todos los clientes han llegado por **socios comerciales**: alguien que conoce un
sector y una cartera, trae el cliente y se lleva un porcentaje. Paula trajo a Aqo,
Ari está en marcha, Marcel trabaja un proyecto con su tío médico. La venta directa
—anuncios, puerta fría, SaaS propio— no ha traído un solo cliente.

Dos límites que no se discuten:

- **Nada de tickets pequeños en volumen.** No hay infraestructura para atender a
  muchos clientes a la vez. Uno o dos proyectos medianos, que es lo que aguantan
  las horas disponibles.
- **Nada de SaaS propio.** Se intentó (chat, marketplace) y no se vendió: mercado
  copado y venta muy difícil.

Por tanto, el trabajo de captación sirve para **encontrar socios comerciales**, no
para perseguir clientes finales uno a uno.

## Las carpetas

| Carpeta | Qué hay | Estado |
|---|---|---|
| `codeintime/` | El paraguas: fichas de clientes, logo, web corporativa, consultoría, red de contactos | Vivo |
| `canal/` | Todo lo que trae socios: `socios/` (hoja de socios, correo a informáticos, WhatsApp a conocidos), `comerciales/` (candidatos a agente), `asociaciones/` (Jovempa), `adopta-ia/` (formación con Ari y Jovempa) | Vivo, es la prioridad |
| `Comerciales/` | Material para los comerciales: una carpeta por comercial (descripción, «Cómo vender», resumen interno y una carpeta por sector con sus herramientas) y `Todos/` con cada herramienta (vídeo de PC, vídeo de móvil y dossier). Se monta con `montar_carpetas.py` | Vivo |
| `aplicaciones/` | Catálogo de software por sector (14 sectores + transversal): contexto, reglas de origen del código, apps existentes y propuestas por sector. Código en `~/projects/codeintime/sectores/` | Vivo, en construcción |
| `marketing/` | Campañas de correo, analítica web, estudios de competencia, precios oficiales, charlas locales, cierre de Google Ads | Vivo, con automatismos |
| `llc/` | La sociedad americana: manual de buenas prácticas, obligaciones fiscales, cómo contratar desde ella | Vivo |
| `sociedad/` | Plan de empresa: Rafa y Paula socios al 50 %, Christian y Miguel colaboradores con retribución; opera por la SL de Antonio González-Barros. Plan general y un PDF de rol por persona en `pdf/`; se regenera con `.venv/bin/python build.py`. Versiones anteriores en `alternativa-tres/` y `alternativa-cuatro-socios/` | Borrador, oct-2026 |
| `freelance/` | Perfil de Rafa como freelance y los bots de ofertas | Vivo, con automatismos |
| `sistema-organizacion/` | Diario, chequeo diario y plan semanal | Vivo, con cron |
| `archivo/` | Lo retirado: `conectian/`, `nomoredev/`, `forja-imperio/` | Cerrado, no volver salvo decisión nueva |

## Lo que no se puede mover de sitio

Tres rutas están escritas dentro de servicios que corren solos. Moverlas rompe el
automatismo sin avisar:

- `marketing/campanas/` → timers de systemd `campanas-envio` y `recolector`.
- `freelance/*-bot/` → servicios de systemd de ofertas y LinkedIn.
- `sistema-organizacion/bin/` → cron del chequeo diario y el plan semanal.

Si alguna vez hay que moverlas, hay que actualizar a la vez
`~/.config/systemd/user/*.service` y el `crontab -l`.

## Dónde está lo que más se busca

- **Precios en vigor**: `marketing/precios-oficiales.md`.
- **Qué decir a un cliente o a una gestoría**: `marketing/campanas/c/<campaña>/respuestas-tipo.md`.
- **Candidatos a comercial**: `canal/comerciales/LEEME.md`.
- **Fichas de cliente**: `codeintime/clientes/`.
- **Logo definitivo**: `codeintime/logo/DEFINITIVO/`.
- **Obligaciones de la LLC**: `llc/`.
