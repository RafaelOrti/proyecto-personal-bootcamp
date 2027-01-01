# La Forja del Imperio — Contrato compartido (SPEC)

App personal de un solo usuario, **solo del frente de trabajo**. Mapa mental / hoja de
ruta gamificado estilo Warhammer (grimdark dorado), donde cada **región** (board) del
imperio laboral contiene **nodos** conectados en árbol, y cada nodo tiene un **diario**
con entradas fechadas para llevar seguimiento diario.

## Stack (decidido por el usuario)
- Backend: **Node + Express + TypeScript + Mongoose (MongoDB)**
- Frontend: **React + TypeScript + Vite**
- DB: **MongoDB** vía Docker (docker-compose en la raíz), NO instalada en el sistema.
- Los datos **persisten** (diario y ediciones se guardan en Mongo, no en el navegador).
- Estética: **Warhammer grimdark dorado, pero más pulido** (transiciones, componentes cuidados).

## Puertos
- MongoDB: `27018` en el host → `27017` en el contenedor (DB `forja`, sin auth)
- API backend: `http://localhost:4100`, rutas bajo `/api`
- Frontend Vite dev: `http://localhost:5273`, con proxy de `/api` → `http://localhost:4100`

> Puertos elegidos para no chocar con `campana-app` (que usa 27017/4000/5173).

## Modelo de datos (MongoDB)

Una colección `boards`. Cada board embebe sus nodos; cada nodo embebe su diario.

```ts
type LogEntry = {
  date: string;   // "YYYY-MM-DD"
  text: string;
};

type CampNode = {
  id: string;        // "root" para la raíz del board; uid corto para el resto
  parent: string | null; // id del padre; null solo para la raíz
  name: string;
  icon: string;      // 1 emoji
  x: number;         // 0-100 (% dentro del canvas)
  y: number;         // 0-100
  status: "activo" | "reserva" | "idea" | "hecho";
  objective: string; // texto libre, puede estar vacío
  log: LogEntry[];
};

type Board = {
  key: string;       // slug estable, p.ej. "nomoredev"
  name: string;
  icon: string;      // 1 emoji
  color: string;     // hex, acento del board
  order: number;     // para ordenar las pestañas
  nodes: CampNode[];
};
```

## API REST (todas devuelven JSON)

- `GET    /api/boards` → `Board[]` (ordenados por `order`)
- `POST   /api/boards` → crea board `{key?,name,icon,color}` (si no hay key, generar slug de name). Crea automáticamente un nodo raíz `id:"root"`. Devuelve el Board creado.
- `PUT    /api/boards/:key` → actualiza campos de board (`name,icon,color,order`). Devuelve Board.
- `DELETE /api/boards/:key` → borra el board. `204`.
- `POST   /api/boards/:key/nodes` → crea nodo. Genera `id`. Devuelve el nodo creado.
- `PUT    /api/boards/:key/nodes/:id` → actualiza subconjunto de campos (también persiste el drag con x,y). Devuelve el nodo.
- `DELETE /api/boards/:key/nodes/:id` → borra el nodo **y todos sus descendientes**. `id:"root"` → 400. `204`.
- `POST   /api/boards/:key/nodes/:id/log` → añade entrada `{text}` con `date` = hoy (server). Devuelve el nodo.
- `DELETE /api/boards/:key/nodes/:id/log/:index` → borra la entrada por índice. `204`.
- `GET    /api/export/markdown` → `text/markdown`: vuelca todos los boards y su árbol como contexto legible.

Errores: board/nodo inexistente → `404 {error}`. Validación mínima → `400 {error}`.

## Seed inicial (`npm run seed` en server/)

Carga **5 regiones** del imperio laboral (ver `server/src/seed.ts` para el detalle exacto):

| key | Región | icon | color | estado base |
|-----|--------|------|-------|-------------|
| `nomoredev` | Regimiento NoMoreDev | ⚙️ | `#e0a63a` | activo |
| `conectian` | Guarnición Conectian | 🏗️ | `#5b8fcf` | reserva |
| `aqo` | Compañía Aqo | 🎬 | `#b07fd0` | activo |
| `valencia` | Vanguardia de Valencia | 🏇 | `#57ae9e` | activo |
| `tesoro` | Impedimenta del Tesoro | 🪙 | `#d4b04a` | idea |

## Gamificación
- `status: "hecho"` en un nodo = **victoria**. El total de victorias sube el **rango**
  del General (Recluta → Soldado → Veterano → Sargento → Capitán → Campeón → Señor de la Guerra),
  ver `client/src/rank.ts`.
- Idea de evolución: recursos (tiempo/energía/dinero), misiones semanales, XP por región.

## Estética Warhammer (tokens para el frontend)
- Fondo: `radial-gradient(140% 100% at 30% -10%,#1c1608,#0a0904 62%,#030201 100%)`
- Oro: `--gold:#c9a44c; --gold-bright:#e8ca78; --gold-dim:#7c6a34`
- Pergamino: `--parch:#dccdaa; --parch-dim:#948a6e`
- Sangre/peligro: `--blood:#9c2b23; --blood-bright:#c8452f`
- Acento por defecto: `--acc:#e0a63a`
- Serif títulos: `"Iowan Old Style","Palatino Linotype","Book Antiqua",Palatino,Georgia,serif`
- Bordes facetados con `clip-path: polygon(...)`, líneas doradas translúcidas.
- El color de acento de cada board (`board.color`) tiñe su canvas y sus líneas.
