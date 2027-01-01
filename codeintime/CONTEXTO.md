# Contexto: Codeintime (empresa paraguas)

## 1. Qué es esto

Carpeta paraguas de **Codeintime**, la empresa/marca que engloba el resto de proyectos de negocio. Aquí NO vive código de producto: vive el **esquema global de la empresa** (qué somos, qué líneas tenemos, cómo encajan) y el trabajo de **mejora continua** (cómo hacer que la empresa vaya mejor).

Es el nivel "meta" del negocio. Los productos concretos viven en sus propias carpetas hermanas dentro de `/home/rafa/empresa`.

> **Esquema visual:** [`esquema-empresa.drawio`](esquema-empresa.drawio) (ábrelo en VS Code con la extensión Draw.io) — organigrama + proceso de consultoría + red de contactos.
> **Contexto de contactos y equipo:** [`red-contactos.md`](red-contactos.md).
> **Fichas de cliente:** [`clientes/`](clientes/CONTEXTO.md) — una carpeta por cuenta.
> **Landing corporativa (codeintime.com):** [`landing-web.md`](landing-web.md) — infra, despliegue, i18n, contenido.
> **Línea de consultoría:** [`consultoria.md`](consultoria.md) — pipeline, mandatos, portfolio, relación con Aktrion.

## 2. Esquema de empresa (líneas / productos)

> Actualizar esta tabla a medida que evolucione. Cada línea tiene su propia carpeta con detalle.

| Línea | Qué es | Carpeta | Estado | Marca / dominio |
|-------|--------|---------|--------|-----------------|
| **Conectian** | Plataforma de agentes IA (CATI Engine) | [`../archivo/conectian`](../archivo/conectian/CONTEXTO.md) | En desarrollo | — |
| **Nomoredev** | Herramienta/servicio "departamento IT con IA" (agentes de código) | [`../archivo/nomoredev`](../archivo/nomoredev/CONTEXTO.md) | Fase inicial, landing publicada | nomoredev.com · org GitHub `promptemployes` |
| **Forja del Imperio** | App gamificada interna (motivación del trabajo) | [`../archivo/forja-imperio`](../archivo/forja-imperio/README.md) | **Retirada de AWS** (deployment eliminado; código archivado, ya no en uso — el esquema se lleva ahora en draw.io) | repo `codeintimes/forja-imperio` |
| **Sistema de organización** | Sistema propio Todoist/Calendar + diario | [`../sistema-organizacion`](../sistema-organizacion/CONTEXTO.md) | En uso | — |
| **Consultoría** | Desarrollo a medida para cliente final (horas +30%) | [`consultoria.md`](consultoria.md) | **Activa, es la que factura** | codeintime.com |
| **Landing corporativa** | Escaparate de la consultoría + portal de tickets | [`landing-web.md`](landing-web.md) | Publicada | codeintime.com · AWS Amplify |

Relación entre ellas: _(pendiente de definir con claridad — ¿qué es núcleo de negocio, qué es herramienta interna, qué monetiza?)_

## 3. Preguntas abiertas de la empresa

Cosas que hay que ir resolviendo (dejar aquí para no perderlas):

- ¿Cuál es el **modelo de negocio** principal? ¿Qué línea es la que factura y cuál es apoyo/interno?
- ¿Cómo se relacionan Conectian y Nomoredev? ¿Son competencia interna, complementarias o la misma cosa con dos marcas?
- ¿Codeintime es el paraguas legal/marca o solo la org de GitHub? Definir estructura societaria real.
- Equipo: quién hace qué en cada línea.

## 4. Mejora continua (bitácora)

> Registro de decisiones e iniciativas para mejorar la empresa. Añadir entradas nuevas arriba con fecha.

- **2026-07-13** — Se decide llevar el esquema de empresa en **draw.io** (editable en VS Code): se crea [`esquema-empresa.drawio`](esquema-empresa.drawio) con organigrama + proceso de consultoría + red de contactos, y [`red-contactos.md`](red-contactos.md) con el contexto de cada contacto/equipo. Se **elimina la app "Forja del Imperio" de AWS** (instancia, IP y demás borrados → 0 coste); el código queda archivado en `../archivo/forja-imperio`.
- **2026-07-31** — Se documenta el contexto de la **landing corporativa** ([`landing-web.md`](landing-web.md)) y de la **línea de consultoría** ([`consultoria.md`](consultoria.md)), que no estaban recogidos en ninguna parte. Se deja registrada la separación entre los clientes de **Aktrion** (564 empresas en el sistema Arrow/Inspecheck) y los clientes propios de Codeintime, para no mezclarlos en el material comercial.
- **2026-07-13** — Se crea esta carpeta paraguas para centralizar la visión de empresa y la mejora continua, separándola del código de cada producto.

## 5. Cómo usar esta carpeta

- Cuando pienses "cómo mejorar la empresa", ven aquí, no a la carpeta de un producto concreto.
- Detalle de cada línea → su propia carpeta (`../archivo/conectian`, `../archivo/nomoredev`, etc.).
- Ideas sueltas de empresa → sección 4 (bitácora) o sección 3 (preguntas abiertas).
