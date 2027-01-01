import "dotenv/config";
import path from "node:path";
import { fileURLToPath } from "node:url";
import express from "express";
import cors from "cors";
import { connectDB } from "./db.js";
import { router } from "./routes/boards.js";

const app = express();
const PORT = Number(process.env.PORT ?? 4100);
const __dirname = path.dirname(fileURLToPath(import.meta.url));

app.use(
  cors({
    origin: ["http://localhost:5273"],
  })
);
app.use(express.json());

app.get("/api/health", (_req, res) => {
  res.json({ ok: true });
});

app.use("/api", router);

// --- Producción: servir el frontend compilado desde el mismo origen ---
// En dev el frontend lo sirve Vite (:5273) con proxy a /api; en prod (Docker)
// el backend sirve el build estático del cliente y hace fallback SPA.
if (process.env.NODE_ENV === "production") {
  const clientDist =
    process.env.CLIENT_DIST ?? path.resolve(__dirname, "../../client/dist");
  app.use(express.static(clientDist));
  // Fallback SPA para cualquier ruta que no sea /api.
  app.get(/^\/(?!api\/).*/, (_req, res) => {
    res.sendFile(path.join(clientDist, "index.html"));
  });
}

async function start() {
  await connectDB();
  app.listen(PORT, () => {
    console.log(`[server] API escuchando en http://localhost:${PORT}`);
  });
}

start().catch((err) => {
  console.error("[server] Fallo al arrancar:", err);
  process.exit(1);
});
