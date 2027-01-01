// Presentación «Tu correo de Codeintime», una por comercial.
// Uso: NODE_PATH=<carpeta con pptxgenjs, react-icons, react, react-dom y sharp> node generar_presentaciones.js
// Escribe Correo-<Nombre>.pptx en esta carpeta. Para añadir a alguien, se añade a COMERCIALES.

const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");

const AQUI = __dirname;
const LOGO_BLANCO = path.join(AQUI, "..", "..", "codeintime", "logo", "DEFINITIVO", "codeintime-logo-blanco.png");
const APPLY_THEME = process.env.APPLY_THEME;

const COMERCIALES = [
  { nombre: "Pedro Latorre", pila: "Pedro", correo: "pedro.latorre@codeintime.com" },
  { nombre: "Lorenzo Morbiani", pila: "Lorenzo", correo: "lorenzo.morbiani@codeintime.com" },
];

const THEME = {
  name: "Codeintime",
  headFontFace: "Arial",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "0A1622", lt1: "FFFFFF", dk2: "10273B", lt2: "F2F6FA",
    accent1: "0E72B2", accent2: "199AEB", accent3: "9FD6FB", accent4: "5B6B7A",
    accent5: "C0392B", accent6: "E3ECF4", hlink: "0E72B2", folHlink: "10273B",
  },
};
const HEX = THEME.colors;

async function icono(Comp, color, size = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: String(size) }));
  const png = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + png.toString("base64");
}

async function fondoOscuro() {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080">
    <defs><radialGradient id="g" cx="100%" cy="0%" r="130%">
      <stop offset="0" stop-color="#1f8fd8"/><stop offset=".38" stop-color="#0e72b2"/>
      <stop offset=".78" stop-color="#10273b"/><stop offset="1" stop-color="#0a1622"/></radialGradient></defs>
    <rect width="1920" height="1080" fill="url(#g)"/>
    <circle cx="1650" cy="-80" r="620" fill="none" stroke="#ffffff" stroke-opacity=".07" stroke-width="46"/></svg>`;
  const png = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + png.toString("base64");
}

async function construir(c, recursos) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.author = "Codeintime";
  pres.company = "Codeintime LLC";
  pres.title = `Tu correo de Codeintime · ${c.nombre}`;
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "OSCURA",
    background: { data: recursos.fondo },
    objects: [{ image: { path: LOGO_BLANCO, x: 0.6, y: 0.45, w: 1.3, h: 0.82 } }],
    placeholders: [],
  });
  pres.defineSlideMaster({
    title: "CONTENIDO",
    background: { color: "FFFFFF" },
    objects: [
      { text: { text: "Codeintime · " + c.correo, options: { x: 0.6, y: 5.2, w: 6, h: 0.3, fontSize: 10, color: C.accent4, margin: 0 } } },
    ],
    slideNumber: { x: 9.0, y: 5.2, w: 0.4, h: 0.3, fontSize: 10, color: C.accent4, align: "right" },
    placeholders: [],
  });

  // 1 · Portada
  let s = pres.addSlide({ masterName: "OSCURA" });
  s.addText("Tu correo de Codeintime", { x: 0.6, y: 1.8, w: 8.8, h: 0.9, fontSize: 40, bold: true, color: C.background1, fontFace: THEME.headFontFace, margin: 0, isTextBox: true, objectName: "Titulo" });
  s.addText(`${c.pila}, desde hoy tienes tu propio buzón para hablar con clientes en nombre de Codeintime.`, { x: 0.6, y: 2.75, w: 7.6, h: 0.7, fontSize: 18, color: C.accent3, margin: 0, isTextBox: true, objectName: "Subtitulo" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 3.8, w: 5.6, h: 0.75, rectRadius: 0.37, fill: { color: C.background1 }, line: { type: "none" }, objectName: "Pastilla" });
  s.addImage({ data: recursos.sobreAzul, x: 0.85, y: 3.97, w: 0.42, h: 0.42, objectName: "IconoSobre" });
  s.addText(c.correo, { x: 1.4, y: 3.8, w: 4.7, h: 0.75, fontSize: 18, bold: true, color: C.accent1, valign: "middle", margin: 0, isTextBox: true, objectName: "Correo" });

  // 2 · Cómo entrar
  s = pres.addSlide({ masterName: "CONTENIDO" });
  s.addText("Así entras", { x: 0.6, y: 0.4, w: 8.8, h: 0.8, fontSize: 32, bold: true, color: C.text2, fontFace: THEME.headFontFace, margin: 0, valign: "middle", isTextBox: true, objectName: "Titulo" });
  const tarjetas = [
    { ic: recursos.globo, t: "En el ordenador", d: "Entra en mail.zoho.eu con tu dirección y tu contraseña." },
    { ic: recursos.movil, t: "En el móvil", d: "Descarga la app «Zoho Mail» de App Store o Google Play y entra con los mismos datos." },
    { ic: recursos.llave, t: "La primera vez", d: "Te paso la contraseña provisional por WhatsApp. Al entrar, Zoho te pedirá cambiarla: pon una solo tuya." },
  ];
  tarjetas.forEach((t, i) => {
    const x = 0.6 + i * 3.0;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.5, w: 2.8, h: 3.3, rectRadius: 0.12, fill: { color: C.background2 }, line: { type: "none" }, objectName: `Tarjeta${i + 1}` });
    s.addShape(pres.shapes.OVAL, { x: x + 0.3, y: 1.8, w: 0.75, h: 0.75, fill: { color: C.accent1 }, line: { type: "none" }, objectName: `Circulo${i + 1}` });
    s.addImage({ data: t.ic, x: x + 0.47, y: 1.97, w: 0.41, h: 0.41, objectName: `Icono${i + 1}` });
    s.addText(t.t, { x: x + 0.3, y: 2.75, w: 2.3, h: 0.45, fontSize: 18, bold: true, color: C.text2, margin: 0, isTextBox: true, objectName: `TituloTarjeta${i + 1}` });
    s.addText(t.d, { x: x + 0.3, y: 3.25, w: 2.3, h: 1.4, fontSize: 14, color: C.text1, margin: 0, valign: "top", isTextBox: true, objectName: `TextoTarjeta${i + 1}` });
  });

  // 3 · Configuración en otros programas
  s = pres.addSlide({ masterName: "CONTENIDO" });
  s.addText("En Outlook, Gmail o el correo del móvil", { x: 0.6, y: 0.4, w: 8.8, h: 0.8, fontSize: 32, bold: true, color: C.text2, fontFace: THEME.headFontFace, margin: 0, valign: "middle", isTextBox: true, objectName: "Titulo" });
  s.addText("Si prefieres leerlo en tu programa de siempre, añade una cuenta nueva con estos datos:", { x: 0.6, y: 1.3, w: 8.8, h: 0.4, fontSize: 14, color: C.text1, margin: 0, isTextBox: true, objectName: "Intro" });
  const bloques = [
    { t: "Correo entrante (IMAP)", filas: [["Servidor", "imappro.zoho.eu"], ["Puerto", "993"], ["Seguridad", "SSL"]] },
    { t: "Correo saliente (SMTP)", filas: [["Servidor", "smtppro.zoho.eu"], ["Puerto", "465"], ["Seguridad", "SSL"]] },
  ];
  bloques.forEach((b, i) => {
    const x = 0.6 + i * 4.5;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.9, w: 4.3, h: 2.2, rectRadius: 0.12, fill: { color: C.background2 }, line: { type: "none" }, objectName: `Bloque${i + 1}` });
    s.addText(b.t, { x: x + 0.3, y: 2.05, w: 3.7, h: 0.45, fontSize: 18, bold: true, color: C.accent1, margin: 0, isTextBox: true, objectName: `TituloBloque${i + 1}` });
    b.filas.forEach((f, j) => {
      s.addText(f[0], { x: x + 0.3, y: 2.6 + j * 0.45, w: 1.3, h: 0.4, fontSize: 14, color: C.accent4, margin: 0, isTextBox: true, objectName: `Etiqueta${i + 1}_${j + 1}` });
      s.addText(f[1], { x: x + 1.6, y: 2.6 + j * 0.45, w: 2.5, h: 0.4, fontSize: 15, bold: true, color: C.text2, margin: 0, isTextBox: true, objectName: `Valor${i + 1}_${j + 1}` });
    });
  });
  s.addText([
    { text: "Usuario: ", options: { bold: true } },
    { text: `${c.correo} (la dirección completa). Contraseña: la misma que usas en Zoho.` },
  ], { x: 0.6, y: 4.35, w: 8.8, h: 0.5, fontSize: 14, color: C.text1, margin: 0, isTextBox: true, objectName: "Usuario" });

  // 4 · Cómo lo usamos
  s = pres.addSlide({ masterName: "CONTENIDO" });
  s.addText("Cómo lo usamos", { x: 0.6, y: 0.4, w: 8.8, h: 0.8, fontSize: 32, bold: true, color: C.text2, fontFace: THEME.headFontFace, margin: 0, valign: "middle", isTextBox: true, objectName: "Titulo" });
  const usos = [
    { ic: recursos.apreton, t: "Para clientes y contactos", d: "Todo lo que hables con empresas en nombre de Codeintime va por este correo, no por el personal. Así el historial se queda en la empresa." },
    { ic: recursos.copia, t: "Copia a info@codeintime.com", d: "Lo que recibes llega también a info@. Si un día no puedes contestar, alguien del equipo lo ve y nadie se queda sin respuesta." },
    { ic: recursos.firma, t: "Con tu firma", d: "Pon la firma de la siguiente diapositiva en Configuración → Firma, para que todos tus correos salgan igual." },
  ];
  usos.forEach((u, i) => {
    const y = 1.45 + i * 1.2;
    s.addShape(pres.shapes.OVAL, { x: 0.6, y, w: 0.7, h: 0.7, fill: { color: C.accent1 }, line: { type: "none" }, objectName: `CirculoUso${i + 1}` });
    s.addImage({ data: u.ic, x: 0.78, y: y + 0.18, w: 0.34, h: 0.34, objectName: `IconoUso${i + 1}` });
    s.addText(u.t, { x: 1.55, y: y - 0.05, w: 7.8, h: 0.4, fontSize: 18, bold: true, color: C.text2, margin: 0, isTextBox: true, objectName: `TituloUso${i + 1}` });
    s.addText(u.d, { x: 1.55, y: y + 0.35, w: 7.8, h: 0.6, fontSize: 14, color: C.text1, margin: 0, valign: "top", isTextBox: true, objectName: `TextoUso${i + 1}` });
  });

  // 5 · Lo que no se hace
  s = pres.addSlide({ masterName: "CONTENIDO" });
  s.addText("Lo que no se hace", { x: 0.6, y: 0.4, w: 8.8, h: 0.8, fontSize: 32, bold: true, color: C.text2, fontFace: THEME.headFontFace, margin: 0, valign: "middle", isTextBox: true, objectName: "Titulo" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 1.4, w: 8.8, h: 1.25, rectRadius: 0.12, fill: { color: "FBEDEB" }, line: { type: "none" }, objectName: "Aviso" });
  s.addImage({ data: recursos.alerta, x: 0.9, y: 1.7, w: 0.6, h: 0.6, objectName: "IconoAviso" });
  s.addText([
    { text: "Nada de envíos masivos ni de correos en frío en cadena.", options: { bold: true, breakLine: true } },
    { text: "Zoho bloquea el buzón que lo hace, y el bloqueo afecta a todo el dominio: también a info@ y al resto del equipo." },
  ], { x: 1.75, y: 1.5, w: 7.4, h: 1.05, fontSize: 15, color: C.text1, margin: 0, valign: "middle", isTextBox: true, objectName: "TextoAviso" });
  const noes = [
    { t: "Primeros contactos", d: "Por LinkedIn o por teléfono. El correo, para cuando ya hay conversación o te lo piden." },
    { t: "Listas compradas", d: "No se escribe a bases de datos compradas ni a direcciones sacadas a ojo." },
    { t: "Reenviar al personal", d: "No redirijas este correo a tu cuenta personal: se queda en Zoho." },
  ];
  noes.forEach((n, i) => {
    const x = 0.6 + i * 3.0;
    s.addText(n.t, { x, y: 2.95, w: 2.8, h: 0.4, fontSize: 16, bold: true, color: C.text2, margin: 0, isTextBox: true, objectName: `TituloNo${i + 1}` });
    s.addText(n.d, { x, y: 3.4, w: 2.8, h: 1.3, fontSize: 14, color: C.text1, margin: 0, valign: "top", isTextBox: true, objectName: `TextoNo${i + 1}` });
  });

  // 6 · La firma
  s = pres.addSlide({ masterName: "CONTENIDO" });
  s.addText("Tu firma", { x: 0.6, y: 0.4, w: 8.8, h: 0.8, fontSize: 32, bold: true, color: C.text2, fontFace: THEME.headFontFace, margin: 0, valign: "middle", isTextBox: true, objectName: "Titulo" });
  s.addText("Cópiala tal cual en Zoho: Configuración → Firma → Añadir firma.", { x: 0.6, y: 1.3, w: 8.8, h: 0.4, fontSize: 14, color: C.text1, margin: 0, isTextBox: true, objectName: "IntroFirma" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 1.9, w: 6.2, h: 2.1, rectRadius: 0.12, fill: { color: C.background1 }, line: { color: "D9E2EA", width: 1 }, shadow: { type: "outer", color: "0A1622", opacity: 0.12, blur: 8, offset: 3, angle: 90 }, objectName: "Firma" });
  s.addText([
    { text: c.nombre, options: { bold: true, fontSize: 18, color: C.text2, breakLine: true } },
    { text: "Agente comercial · Codeintime", options: { fontSize: 14, color: C.accent1, breakLine: true } },
    { text: "Aplicaciones a medida e IA", options: { fontSize: 14, color: C.accent4, breakLine: true } },
    { text: " ", options: { fontSize: 8, breakLine: true } },
    { text: c.correo, options: { fontSize: 14, color: C.text1, breakLine: true } },
    { text: "codeintime.com", options: { fontSize: 14, color: C.text1 } },
  ], { x: 0.95, y: 2.1, w: 5.6, h: 1.75, margin: 0, valign: "top", isTextBox: true, objectName: "TextoFirma" });
  s.addText("Cuando tengas el teléfono de empresa, se añade debajo del correo.", { x: 7.1, y: 2.1, w: 2.3, h: 1.4, fontSize: 14, italic: true, color: C.accent4, margin: 0, valign: "top", isTextBox: true, objectName: "NotaFirma" });

  // 7 · Cierre
  s = pres.addSlide({ masterName: "OSCURA" });
  s.addText("¿Alguna duda?", { x: 0.6, y: 1.9, w: 8.8, h: 0.9, fontSize: 40, bold: true, color: C.background1, fontFace: THEME.headFontFace, margin: 0, isTextBox: true, objectName: "TituloCierre" });
  s.addText("Escríbeme y lo vemos.", { x: 0.6, y: 2.85, w: 8.8, h: 0.5, fontSize: 18, color: C.accent3, margin: 0, isTextBox: true, objectName: "SubtituloCierre" });
  s.addText([
    { text: "Rafael Oriol", options: { bold: true, breakLine: true } },
    { text: "rafael.oriol@codeintime.com" },
  ], { x: 0.6, y: 3.7, w: 6, h: 0.8, fontSize: 16, color: C.background1, margin: 0, isTextBox: true, objectName: "Contacto" });

  const salida = path.join(AQUI, `Correo-${c.nombre.replace(/ /g, "-")}.pptx`);
  await pres.writeFile({ fileName: salida });
  if (APPLY_THEME) await require(APPLY_THEME).applyTheme(salida, THEME);
  console.log(path.basename(salida));
}

(async () => {
  const recursos = {
    fondo: await fondoOscuro(),
    sobreAzul: await icono(fa.FaEnvelope, HEX.accent1),
    globo: await icono(fa.FaGlobeEurope, "FFFFFF"),
    movil: await icono(fa.FaMobileAlt, "FFFFFF"),
    llave: await icono(fa.FaKey, "FFFFFF"),
    apreton: await icono(fa.FaHandshake, "FFFFFF"),
    copia: await icono(fa.FaCopy, "FFFFFF"),
    firma: await icono(fa.FaSignature, "FFFFFF"),
    alerta: await icono(fa.FaExclamationTriangle, HEX.accent5),
  };
  for (const c of COMERCIALES) await construir(c, recursos);
})();
