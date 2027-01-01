import "dotenv/config";
import mongoose from "mongoose";
import { connectDB } from "./db.js";
import { Board } from "./models/Board.js";

/** uid corto para ids de nodo (igual criterio que en las rutas) */
let counter = 0;
function uid(): string {
  counter += 1;
  return (
    Date.now().toString(36).slice(-4) +
    counter.toString(36).padStart(2, "0") +
    Math.random().toString(36).slice(2, 4)
  );
}

type SeedNode = {
  id: string;
  parent: string | null;
  name: string;
  icon: string;
  x: number;
  y: number;
  status: "activo" | "reserva" | "idea" | "hecho";
  objective: string;
  log: never[];
  links?: string[];
};

// ===========================================================================
//  LA FORJA DEL IMPERIO — un ÚNICO mapa: la RED DE CONTACTOS.
//  Todo lo que hacemos depende de los contactos: las personas son el origen.
//  De cada una cuelga lo que aporta; lo compartido se une con enlaces cruzados.
//  (El detalle de qué aporta cada uno se va completando con las respuestas de Rafa.)
// ===========================================================================
const nuria = uid();
const paula = uid();
const ari = uid();
const ivan = uid();
const joan = uid();
const gonzalo = uid();
// sub-nodos conocidos
const juan = uid();
const conectian = uid();
const idealista = uid();
const jovempa = uid();
const padreAri = uid();
const aqoProd = uid();
const crediteame = uid();

const red = {
  key: "red",
  name: "Red de Contactos",
  icon: "🕸️",
  color: "#c9a44c",
  order: 0,
  nodes: [
    {
      id: "root",
      parent: null,
      name: "Yo · codeintime",
      icon: "🧭",
      x: 50,
      y: 8,
      status: "activo",
      objective:
        "Centro de la red. Todo lo que hacemos depende de los contactos: cada persona es un origen del que salen oportunidades, y muchas se entrelazan.",
      log: [],
    },
    // --- Personas ---
    {
      id: nuria,
      parent: "root",
      name: "Nuria",
      icon: "👩‍💻",
      x: 10,
      y: 34,
      status: "activo",
      objective: "Contacto dentro de Conectian. Coste: 2.000 $/mes. Además te presentó a Joan. (Amplía: qué hace exactamente.)",
      links: [joan],
      log: [],
    },
    {
      id: paula,
      parent: "root",
      name: "Paula",
      icon: "👑",
      x: 27,
      y: 26,
      status: "activo",
      objective:
        "Socia y motor de contactos: fundadores de Idealista, nos consiguió Aqo (Iván)… 100% desarrollo de negocio.",
      log: [],
    },
    {
      id: ari,
      parent: "root",
      name: "Ari",
      icon: "🤝",
      x: 45,
      y: 30,
      status: "activo",
      objective: "Ahora mismo nos hace de proveedor en NoMoreDev. Trae contactos de Jovempa.",
      log: [],
    },
    {
      id: ivan,
      parent: "root",
      name: "Iván",
      icon: "🎬",
      x: 63,
      y: 26,
      status: "activo",
      objective:
        "De Aqo Producciones (nos llegó vía Paula). Quiere revender un producto que le estamos desarrollando.",
      log: [],
    },
    {
      id: joan,
      parent: "root",
      name: "Joan",
      icon: "🧑‍💼",
      x: 80,
      y: 28,
      status: "activo",
      objective:
        "Te lo presentó Nuria. Opera en América; tiene un producto (Crediteame) de préstamos a personas. Con Juan monta varias empresas.",
      log: [],
    },
    {
      id: gonzalo,
      parent: "root",
      name: "Gonzalo",
      icon: "🧑‍💼",
      x: 94,
      y: 60,
      status: "reserva",
      objective:
        "Contacto de LinkedIn. Tiene empresas que ofrecen programadores desde Latinoamérica (outsourcing). Posible reventa de tu producto, pero baja probabilidad.",
      log: [],
    },
    // --- Qué aporta cada uno (lo conocido) ---
    {
      id: idealista,
      parent: paula,
      name: "Idealista · fundadores",
      icon: "🏢",
      x: 18,
      y: 54,
      status: "idea",
      objective: "Paula conoce a los fundadores de Idealista.",
      log: [],
    },
    {
      id: conectian,
      parent: paula,
      name: "Conectian",
      icon: "🏗️",
      x: 30,
      y: 56,
      status: "reserva",
      objective: "Lo montó Paula; ahora no capta usuarios activamente.",
      links: [nuria],
      log: [],
    },
    {
      id: jovempa,
      parent: ari,
      name: "Jovempa",
      icon: "🏛️",
      x: 44,
      y: 56,
      status: "idea",
      objective: "Asociación de jóvenes empresarios (Alicante). Ari trae contactos de aquí.",
      log: [],
    },
    {
      id: padreAri,
      parent: ari,
      name: "Padre de Ari · app",
      icon: "📱",
      x: 55,
      y: 58,
      status: "idea",
      objective: "El padre de Ari quiere crear/montar una aplicación.",
      log: [],
    },
    {
      id: aqoProd,
      parent: ivan,
      name: "Aqo · producto a revender",
      icon: "📦",
      x: 66,
      y: 52,
      status: "activo",
      objective: "El producto que le estamos desarrollando a Iván y que él quiere revender.",
      log: [],
    },
    {
      id: crediteame,
      parent: joan,
      name: "Crediteame · préstamos",
      icon: "💳",
      x: 72,
      y: 48,
      status: "idea",
      objective: "Producto de Joan (América): préstamos a personas.",
      log: [],
    },
    {
      id: juan,
      parent: joan,
      name: "Juan",
      icon: "🧑",
      x: 88,
      y: 44,
      status: "idea",
      objective: "Colega de Joan; entre los dos montan varias empresas. (Amplía: qué aporta a ti.)",
      log: [],
    },
  ] as SeedNode[],
};

async function seed() {
  await connectDB();

  await Board.collection.drop().catch((err: unknown) => {
    // NamespaceNotFound (26) si la colección no existía: se ignora
    const code = (err as { code?: number }).code;
    if (code !== 26) throw err;
  });

  await Board.syncIndexes();

  const boards = [red];
  const created = await Board.insertMany(boards);

  const totalNodes = created.reduce((acc, b) => acc + b.nodes.length, 0);
  console.log(`[seed] Boards creados: ${created.length}`);
  for (const b of created) {
    console.log(`[seed]   - ${b.key} (${b.name}): ${b.nodes.length} nodos`);
  }
  console.log(`[seed] Total nodos: ${totalNodes}`);
  console.log("Seed completado — la red de contactos está en pie.");

  await mongoose.connection.close();
}

seed().catch(async (err) => {
  console.error("[seed] Error:", err);
  await mongoose.connection.close().catch(() => {});
  process.exit(1);
});
