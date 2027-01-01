// Convierte dossier.html en PDF A4 (mismo método que los dossieres de las apps, p. ej. Enlace Fiscal).
// Uso: node build-pdf.mjs   ·   OUT=… opcional.
import { existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const candidatos = [
  process.env.PLAYWRIGHT,
  '/home/rafa/projects/codeintime/sectores/transversal/enlace-fiscal/videos/guiones/node_modules/playwright/index.mjs',
  '/home/rafa/projects/codeintime/sectores/salud-clinicas/portal-doc/repo/tools/demo-video/node_modules/playwright/index.mjs',
  '/home/rafa/projects/codeintime/sectores/asesorias-contabilidad/aqo/videos/guiones/node_modules/playwright/index.mjs',
].filter(Boolean);
const pw = candidatos.find((p) => existsSync(p));
if (!pw) throw new Error('No encuentro Playwright: indica la ruta con PLAYWRIGHT=/ruta/playwright/index.mjs');
const { chromium } = await import(pathToFileURL(pw).href);

const here = dirname(fileURLToPath(import.meta.url));
const out = process.env.OUT ?? join(here, 'Programa-piloto-dossier-comercial.pdf');
const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto(pathToFileURL(join(here, 'dossier.html')).href, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
await browser.close();
console.log('OK ' + out);
