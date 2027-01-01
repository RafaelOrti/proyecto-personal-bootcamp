import { Router, Request, Response } from "express";
import { Board } from "../models/Board.js";

export const router = Router();

// --- helpers ---

/** uid corto para ids de nodo */
function uid(): string {
  return (
    Date.now().toString(36).slice(-4) +
    Math.random().toString(36).slice(2, 6)
  );
}

/** fecha de hoy en formato YYYY-MM-DD (server) */
function today(): string {
  const d = new Date();
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, "0");
  const day = String(d.getDate()).padStart(2, "0");
  return `${y}-${m}-${day}`;
}

/** slug estable a partir de un texto */
function slugify(input: string): string {
  return input
    .toLowerCase()
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "") || `board-${uid()}`;
}

// --- Boards ---

// GET /api/boards -> Board[] ordenados por order
router.get("/boards", async (_req: Request, res: Response) => {
  const boards = await Board.find().sort({ order: 1 }).lean();
  res.json(boards);
});

// POST /api/boards -> crea board {key?,name,icon,color}
router.post("/boards", async (req: Request, res: Response) => {
  const { name, icon, color } = req.body ?? {};
  let { key } = req.body ?? {};
  if (!name || typeof name !== "string") {
    return res.status(400).json({ error: "name es obligatorio" });
  }
  if (!key || typeof key !== "string") {
    key = slugify(name);
  }
  const exists = await Board.findOne({ key });
  if (exists) {
    return res.status(400).json({ error: `Ya existe un board con key "${key}"` });
  }
  const maxOrder = await Board.findOne().sort({ order: -1 }).lean();
  const order = maxOrder ? (maxOrder.order ?? 0) + 1 : 0;
  const board = await Board.create({
    key,
    name,
    icon: icon ?? "",
    color: color ?? "#e0a63a",
    order,
    nodes: [
      {
        id: "root",
        parent: null,
        name,
        icon: icon ?? "",
        x: 50,
        y: 14,
        status: "activo",
        objective: "",
        log: [],
      },
    ],
  });
  res.status(201).json(board);
});

// PUT /api/boards/:key -> actualiza name,icon,color,order
router.put("/boards/:key", async (req: Request, res: Response) => {
  const board = await Board.findOne({ key: req.params.key });
  if (!board) return res.status(404).json({ error: "Board no encontrado" });
  const { name, icon, color, order } = req.body ?? {};
  if (name !== undefined) board.name = name;
  if (icon !== undefined) board.icon = icon;
  if (color !== undefined) board.color = color;
  if (order !== undefined) board.order = order;
  await board.save();
  res.json(board);
});

// DELETE /api/boards/:key -> 204
router.delete("/boards/:key", async (req: Request, res: Response) => {
  const result = await Board.findOneAndDelete({ key: req.params.key });
  if (!result) return res.status(404).json({ error: "Board no encontrado" });
  res.status(204).end();
});

// --- Nodes ---

// POST /api/boards/:key/nodes -> crea nodo
router.post("/boards/:key/nodes", async (req: Request, res: Response) => {
  const board = await Board.findOne({ key: req.params.key });
  if (!board) return res.status(404).json({ error: "Board no encontrado" });
  const { parent, name, icon, x, y, status, objective, links } = req.body ?? {};
  if (!name || typeof name !== "string") {
    return res.status(400).json({ error: "name es obligatorio" });
  }
  const parentId = parent ?? "root";
  const parentNode = board.nodes.find((n) => n.id === parentId);
  if (!parentNode) {
    return res.status(400).json({ error: `parent "${parentId}" no existe en el board` });
  }
  const node = {
    id: uid(),
    parent: parentId,
    name,
    icon: icon ?? "",
    x: typeof x === "number" ? x : 50,
    y: typeof y === "number" ? y : 50,
    status: status ?? "idea",
    objective: objective ?? "",
    log: [],
    links: Array.isArray(links) ? links.filter((l) => typeof l === "string") : [],
  };
  board.nodes.push(node);
  await board.save();
  const created = board.nodes.find((n) => n.id === node.id);
  res.status(201).json(created);
});

// PUT /api/boards/:key/nodes/:id -> actualiza subconjunto de campos
router.put("/boards/:key/nodes/:id", async (req: Request, res: Response) => {
  const board = await Board.findOne({ key: req.params.key });
  if (!board) return res.status(404).json({ error: "Board no encontrado" });
  const node = board.nodes.find((n) => n.id === req.params.id);
  if (!node) return res.status(404).json({ error: "Nodo no encontrado" });
  const { name, icon, x, y, status, objective, links } = req.body ?? {};
  if (name !== undefined) node.name = name;
  if (icon !== undefined) node.icon = icon;
  if (x !== undefined) node.x = x;
  if (y !== undefined) node.y = y;
  if (status !== undefined) node.status = status;
  if (objective !== undefined) node.objective = objective;
  if (Array.isArray(links)) {
    // Solo ids válidos, distintos del propio nodo y sin duplicados.
    const valid = new Set(board.nodes.map((n) => n.id));
    node.links = [...new Set(links.filter(
      (l: unknown): l is string =>
        typeof l === "string" && l !== node.id && valid.has(l),
    ))];
  }
  await board.save();
  res.json(node);
});

// DELETE /api/boards/:key/nodes/:id -> borra nodo y descendientes. root -> 400. 204
router.delete("/boards/:key/nodes/:id", async (req: Request, res: Response) => {
  const board = await Board.findOne({ key: req.params.key });
  if (!board) return res.status(404).json({ error: "Board no encontrado" });
  const { id } = req.params;
  if (id === "root") {
    return res.status(400).json({ error: "No se puede borrar el nodo raíz" });
  }
  const node = board.nodes.find((n) => n.id === id);
  if (!node) return res.status(404).json({ error: "Nodo no encontrado" });

  // recolectar id + todos sus descendientes
  const toDelete = new Set<string>([String(id)]);
  let changed = true;
  while (changed) {
    changed = false;
    for (const n of board.nodes) {
      if (n.parent && toDelete.has(n.parent) && !toDelete.has(n.id)) {
        toDelete.add(n.id);
        changed = true;
      }
    }
  }
  board.nodes = board.nodes.filter((n) => !toDelete.has(n.id)) as typeof board.nodes;
  // Limpiar enlaces cruzados que apuntaban a nodos borrados.
  for (const n of board.nodes) {
    if (n.links && n.links.length) {
      n.links = n.links.filter((l) => !toDelete.has(l));
    }
  }
  await board.save();
  res.status(204).end();
});

// --- Log ---

// POST /api/boards/:key/nodes/:id/log -> añade entrada {text} con date=hoy
router.post("/boards/:key/nodes/:id/log", async (req: Request, res: Response) => {
  const board = await Board.findOne({ key: req.params.key });
  if (!board) return res.status(404).json({ error: "Board no encontrado" });
  const node = board.nodes.find((n) => n.id === req.params.id);
  if (!node) return res.status(404).json({ error: "Nodo no encontrado" });
  const { text } = req.body ?? {};
  if (!text || typeof text !== "string") {
    return res.status(400).json({ error: "text es obligatorio" });
  }
  node.log.push({ date: today(), text });
  await board.save();
  res.status(201).json(node);
});

// DELETE /api/boards/:key/nodes/:id/log/:index -> borra entrada por índice. 204
router.delete(
  "/boards/:key/nodes/:id/log/:index",
  async (req: Request, res: Response) => {
    const board = await Board.findOne({ key: req.params.key });
    if (!board) return res.status(404).json({ error: "Board no encontrado" });
    const node = board.nodes.find((n) => n.id === req.params.id);
    if (!node) return res.status(404).json({ error: "Nodo no encontrado" });
    const index = Number(req.params.index);
    if (!Number.isInteger(index) || index < 0 || index >= node.log.length) {
      return res.status(400).json({ error: "Índice de log inválido" });
    }
    node.log.splice(index, 1);
    await board.save();
    res.status(204).end();
  }
);

// --- Export markdown ---

// GET /api/export/markdown -> text/markdown
router.get("/export/markdown", async (_req: Request, res: Response) => {
  const boards = await Board.find().sort({ order: 1 }).lean();
  const lines: string[] = [];
  lines.push("# La Forja del Imperio — Campaña Laboral");
  lines.push("");

  for (const board of boards) {
    lines.push(`## ${board.icon ?? ""} ${board.name} (\`${board.key}\`)`.trim());
    lines.push("");

    const nodes = board.nodes ?? [];
    const childrenOf = (parentId: string | null) =>
      nodes.filter((n) => n.parent === parentId);

    const renderNode = (nodeId: string, depth: number) => {
      const node = nodes.find((n) => n.id === nodeId);
      if (!node) return;
      const indent = "  ".repeat(depth);
      lines.push(
        `${indent}- ${node.icon ?? ""} **${node.name}** _(${node.status})_`.trim()
      );
      if (node.objective) {
        lines.push(`${indent}  - Objetivo: ${node.objective}`);
      }
      if (node.links && node.links.length > 0) {
        const names = node.links
          .map((id) => nodes.find((m) => m.id === id)?.name ?? id)
          .join(", ");
        lines.push(`${indent}  - Enlazado con: ${names}`);
      }
      if (node.log && node.log.length > 0) {
        lines.push(`${indent}  - Diario:`);
        for (const entry of node.log) {
          lines.push(`${indent}    - [${entry.date}] ${entry.text}`);
        }
      }
      for (const child of childrenOf(node.id)) {
        renderNode(child.id, depth + 1);
      }
    };

    const roots = nodes.filter((n) => n.parent === null);
    for (const root of roots) {
      renderNode(root.id, 0);
    }
    lines.push("");
  }

  res.type("text/markdown").send(lines.join("\n"));
});
