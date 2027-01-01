# Landing corporativa — codeintime.com

> Contexto completo de la web pública de Codeintime: qué es, dónde vive, cómo se
> despliega y qué decisiones se han tomado. Actualizado a **2026-07-31**.

---

## 1. Qué es

Landing corporativa de Codeintime (empresa paraguas). Es el escaparate de la
**consultoría**: presenta servicios, proyectos desarrollados, filosofía de
trabajo, certificaciones y formulario de contacto. Es la puerta de entrada del
paso 1 del pipeline de consultoría ("flujo de clientes", ver
[`red-contactos.md`](red-contactos.md) §3).

Además del sitio público, la misma app incluye un **portal de tickets** con
área de admin y de cliente (rutas `/admin/*`, `/portal/*`, `/login`), que no
forma parte de la landing pero comparte el despliegue.

## 2. Dónde vive

| Cosa | Valor |
|------|-------|
| Dominio | `codeintime.com` (raíz y `www`), certificado ACM, estado `AVAILABLE` |
| Repo | `github.com/codeintimes/codeintime` |
| Código de la web | `apps/platform` (monorepo pnpm) |
| Stack | Next.js 15.4.10, React, Tailwind, `lucide-react`, TypeScript |
| Hosting | **AWS Amplify Hosting**, app `d33w3xttlf2rff`, región `eu-west-1` |
| Cuenta AWS | `477975426573` (usuario IAM `rafa`) |
| Plataforma Amplify | `WEB_COMPUTE` (SSR de Next.js, no estático) |
| Build spec | [`amplify.yml`](../../projects/codeintimes/codeintime-web/amplify.yml) en la raíz del repo |
| Clon local | `~/projects/codeintimes/codeintime-web` |

**Ojo con el repo:** el proyecto nació como `chmolto/codeintime` (cuenta
personal) y se **transfirió a la org `codeintimes`**. La URL antigua responde
`301` y git la sigue, pero cualquier integración que guarde la URL vieja se
rompe. Existe además otro clon local, `~/projects/codeintimes/codeintime`, que
apunta al remote antiguo — **el bueno es `codeintime-web`**.

## 3. Flujo de despliegue (desde 2026-07-31)

```
trabajo → main  (desarrollo, NO despliega)
              ↓ merge cuando quieres publicar
           prod  (producción, despliega solo a codeintime.com)
```

| Rama | Stage en Amplify | Auto-build | Sirve el dominio |
|------|------------------|-----------|------------------|
| `prod` | `PRODUCTION` | **Sí** | Sí (raíz + `www`) |
| `main` | `DEVELOPMENT` | No | No |

Un push a `prod` dispara el build automáticamente (webhook que Amplify crea en
el repo, evento `push`). Verificado end-to-end. Para publicar:

```bash
git checkout prod && git merge main && git push origin prod
```

Antes del 31/07/2026 era `main` la rama de producción; se invirtió para poder
llevar trabajo a `main` sin publicarlo.

### Requisito no obvio: deploy keys de la organización

Amplify clona por **SSH con una deploy key** que crea en el repo. La org
`codeintimes` tenía `deploy_keys_enabled_for_repositories: false`, lo que
**rompe el build por completo**. Debe seguir en `true`:

```bash
gh api /orgs/codeintimes | grep deploy_keys_enabled_for_repositories
```

**Síntoma engañoso:** cuando falla, Amplify no dice nada de claves; el log del
build muestra `!!! Unable to assume specified IAM Role`, que hace pensar en un
problema de IAM y no lo es. Si vuelve a aparecer ese error, comprobar primero
las deploy keys y la URL del repo, no el rol. El rol de servicio correcto es
`AmplifySSRLoggingRole-2b432a68-a062-4491-a669-442f91823662`.

## 4. Idiomas (i18n)

- **Seis idiomas**: español (por defecto), inglés, francés, italiano, alemán y portugués.
- Todo el texto vive en [`apps/platform/lib/content.ts`](../../projects/codeintimes/codeintime-web/apps/platform/lib/content.ts), un objeto por idioma.
- El idioma activo lo lleva `lib/language-context.tsx` (`useState<Language>('es')`).
- El selector es `components/language-switcher.tsx`: desplegable propio con
  **banderas en SVG inline**. No se usan emoji de bandera porque Windows no trae
  esos glifos y mostraría "ES"/"GB" como letras.
- **Añadir un idioma** = traducir su bloque en `content.ts`, ampliar el tipo
  `Language` y añadir una línea con su bandera en `LANGUAGES`.

Cuidado al tocar el formulario de contacto: los placeholders, las etiquetas y
los mensajes de estado (enviando / éxito / error) **también** salen de
`content.ts`. Estuvieron fijos en inglés hasta el 31/07/2026.

## 5. Contenido

- **Proyectos**: 9 tarjetas. El orden y las imágenes están en
  `components/projects.tsx`; los títulos y descripciones en `content.ts`, y se
  emparejan **por nombre** (no por índice), así se puede reordenar la cuadrícula
  sin tocar los seis idiomas. Capturas en `public/`.
- **Clientes**: sección `components/clients.tsx` con logos en `public/clients/`.
  Solo existe en `main`, aún no publicada. Ver §7.
- **Contacto**: `info@codeintime.com` · Paseo de la Alameda 39, Valencia (España).
  El teléfono del footer es `(786) 838-4819` (número de EEUU, de la LLC).

### Observación sobre las capturas de proyectos

Varias capturas tienen fotos de fondo con aspecto de **generadas por IA** (manos,
aulas, interiores), lo que resta profesionalidad. El problema está en las
landings de los productos retratados, no en codeintime.com: aquí solo se puede
cambiar la captura. Pendiente de decidir.

La captura de Inspecheck es la de `/login` porque la landing pública del producto
ya no es accesible (la raíz redirige al login por JavaScript).

## 6. Historial de decisiones

- **2026-07-31** — `prod` pasa a ser la rama de producción; `main` queda como
  desarrollo sin auto-build.
- **2026-07-31** — Inspecheck sustituye a ConectianHub en la cuadrícula.
  Formulario de contacto traducido a los 6 idiomas y dirección real de Valencia
  en contacto y footer (antes "Remote First / Worldwide").
- **2026-07-31** — Se arregla el despliegue, roto desde el 27/07: la
  transferencia del repo a la org dejó a Amplify sin deploy key. Se habilitan
  las deploy keys en la org y se reconecta la app al repo nuevo.
- **2026-07-29** — Español pasa a ser el idioma por defecto (cliente objetivo
  español) y el toggle EN|ES se sustituye por un desplegable escalable con banderas.
- **2026-07-27** — Primer deploy en AWS Amplify (antes había restos de Vercel).

## 7. Pendientes

- **Sección de clientes**: está en `main` con clonai y decoditive. Pendiente
  añadir Promociones Igualada y AQO (faltan los archivos de logo) y decidir qué
  empresas pueden figurar legítimamente — ver la nota de abajo.
- **No confundir clientes de Aktrion con clientes de Codeintime.** El sistema
  `arrowcheck.aktrion.com` (Arrow Quality System, de Aktrion) tiene 564 empresas
  registradas — Danfoss, JCB, AGC, IMS Gear, Scherdel, Antolin… Son clientes de
  **Aktrion**, no de Codeintime, y ese sistema **no almacena logos**. Publicarlos
  como "clientes que confían en nosotros" sería inexacto y usaría marcas de
  terceros sin permiso.
- Revisar las capturas con estética de IA (§5).
- Rotar credenciales: el token de GitHub y las claves AWS se han compartido en
  claro en conversaciones de Claude Code.
