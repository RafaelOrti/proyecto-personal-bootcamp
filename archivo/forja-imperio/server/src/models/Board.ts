import mongoose, { Schema, InferSchemaType, HydratedDocument } from "mongoose";

const LogEntrySchema = new Schema(
  {
    date: { type: String, required: true }, // "YYYY-MM-DD"
    text: { type: String, required: true },
  },
  { _id: false }
);

const CampNodeSchema = new Schema(
  {
    id: { type: String, required: true }, // "root" para la raíz; uid corto para el resto
    parent: { type: String, default: null }, // id del padre; null solo para la raíz
    name: { type: String, required: true },
    icon: { type: String, default: "" }, // 1 emoji
    x: { type: Number, default: 50 }, // 0-100 (% dentro del canvas)
    y: { type: Number, default: 50 }, // 0-100
    status: {
      type: String,
      enum: ["activo", "reserva", "idea", "hecho"],
      default: "idea",
    },
    objective: { type: String, default: "" },
    log: { type: [LogEntrySchema], default: [] },
    // Enlaces cruzados: ids de OTROS nodos del mismo board con los que este nodo
    // está relacionado (además de su padre en el árbol). Dibuja líneas secundarias.
    links: { type: [String], default: [] },
  },
  { _id: false }
);

const BoardSchema = new Schema(
  {
    key: { type: String, required: true, unique: true, index: true }, // slug estable
    name: { type: String, required: true },
    icon: { type: String, default: "" }, // 1 emoji
    color: { type: String, default: "#e0a63a" }, // hex acento del board
    order: { type: Number, default: 0 }, // para ordenar pestañas
    nodes: { type: [CampNodeSchema], default: [] },
  },
  { timestamps: true }
);

export type LogEntry = InferSchemaType<typeof LogEntrySchema>;
export type CampNode = InferSchemaType<typeof CampNodeSchema>;
export type BoardType = InferSchemaType<typeof BoardSchema>;
export type BoardDoc = HydratedDocument<BoardType>;

export const Board = mongoose.model("Board", BoardSchema);
