# La Forja del Imperio — Campaña Laboral

Mapa mental / hoja de ruta gamificado (estilo Warhammer grimdark) para gestionar
**solo el frente de trabajo**: negocios, productos y territorio profesional como si
fuera una campaña de estrategia. Cada **región** del imperio es un board; cada nodo,
una unidad/frente que puedes mejorar, y cada nodo lleva un **diario** para el día a día.

Regiones que vienen sembradas:

- ⚙️ **Regimiento NoMoreDev** — el negocio paraguas (naming, landing, PromptEmployee, societario, nicho).
- 🏗️ **Guarnición Conectian** — el producto técnico (Marketplace, CATI Engine, equipo). En reserva.
- 🎬 **Compañía Aqo** — el proyecto para Aqo Producciones.
- 🏇 **Vanguardia de Valencia** — networking, mudanza a Puçol, contactos.
- 🪙 **Impedimenta del Tesoro** — ingresos y facturación (meta 1.000 €/mes).

Stack:

- **Frontend**: React + TypeScript + Vite (`client/`)
- **Backend**: Node + Express + TypeScript + Mongoose (`server/`)
- **DB**: MongoDB en Docker (`docker-compose.yml`) — los datos **persisten** en el volumen.

## Arrancar (rápido)

```bash
./start.sh
```

Luego abre **http://localhost:5273**. Ctrl+C para parar backend y frontend
(MongoDB se queda corriendo en Docker).

## Arrancar (manual)

```bash
docker compose up -d                       # MongoDB en :27018
cd server && npm install && npm run dev    # API en :4100
cd client && npm install && npm run dev    # Web en :5273
```

## Cargar / recargar las regiones de ejemplo

```bash
cd server && npm run seed
```

⚠️ `seed` **borra** todos los boards y los vuelve a crear con las 5 regiones por
defecto y sus nodos. Úsalo solo para empezar de cero, no si ya tienes datos que
quieres conservar.

## Qué puedes hacer

- Cambiar de **región** (pestañas) y crear regiones nuevas (`+ Frente`).
- **Arrastrar** nodos por el mapa (la posición se guarda sola).
- Seleccionar un nodo para editar icono/nombre/estado/objetivo, crear **nodos hijo**
  y llevar un **diario** con entradas fechadas (seguimiento del día a día).
- Marcar nodos como `hecho` = **victorias**, que suben tu **rango** de General.
- **Exportar contexto (.md)**: vuelca todo (árbol + objetivos + diarios) a Markdown
  para pasárselo a un asistente con todo el contexto laboral.

## Parar del todo

```bash
docker compose down        # para MongoDB (los datos persisten en el volumen)
```

## Notas

- Los datos viven en MongoDB (volumen Docker `forja-imperio_forja-mongo-data`),
  no en el navegador. Sobreviven a reinicios.
- El contrato de datos y la API están documentados en `SPEC.md`.
