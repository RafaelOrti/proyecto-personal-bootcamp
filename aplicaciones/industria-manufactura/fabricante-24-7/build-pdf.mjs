// Genera los PDF de Fabricante 24/7: node build-pdf.mjs [dossier|dolor]  (sin argumento, los dos)
import { readFileSync, writeFileSync, rmSync, existsSync } from 'node:fs';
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
const contacto = process.env.CONTACTO ?? 'Escríbanos a info@codeintime.com y le enseñamos la demo de Fornival con uno de sus modelos.';
const arg = process.argv[2];
const trabajos = [
  { id: 'dossier', html: 'dossier.html', pdf: 'Fabricante-24-7-dossier-comercial.pdf', paginas: true },
  { id: 'dolor', html: 'puntos-de-dolor.html', pdf: 'Fabricante-24-7-puntos-de-dolor.pdf', paginas: false },
].filter((t) => !arg || t.id === arg);

const browser = await chromium.launch();
for (const t of trabajos) {
  const tmp = join(here, `.${t.id}.tmp.html`);
  writeFileSync(tmp, readFileSync(join(here, t.html), 'utf8').replace('{{CONTACTO}}', contacto));
  const page = await browser.newPage();
  await page.goto(pathToFileURL(tmp).href, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  if (t.paginas) {
    // Avisa si el contenido de alguna página A4 se sale por abajo (las páginas tienen overflow: hidden).
    const desbordes = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
      const lim = p.getBoundingClientRect().bottom - 14 * 3.78; // deja libre el pie
      let max = 0;
      p.querySelectorAll(':scope > *:not(.foot)').forEach((el) => { max = Math.max(max, el.getBoundingClientRect().bottom); });
      return max > lim ? `página ${i + 1}: ${Math.round((max - lim) / 3.78)} mm de más` : null;
    }).filter(Boolean));
    if (desbordes.length) console.warn('Desborda → ' + desbordes.join(' · '));
  }
  const out = join(here, t.pdf);
  await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await page.close();
  rmSync(tmp);
  console.log('OK ' + out);
}
await browser.close();
