import { readFileSync, existsSync } from 'node:fs';
import { resolve, extname } from 'node:path';
import { pathToFileURL } from 'node:url';
import { chromium } from '@playwright/test';
const S='/home/rafa/projects/codeintime/sectores/', W='/home/rafa/projects/tecnicode/web/public/ci/', OUT='/home/rafa/empresa/marketing/instagram/tecnicode/';
const fuente = pathToFileURL(resolve('node_modules/@fontsource-variable/sora/files/sora-latin-wght-normal.woff2')).href;
const logo = readFileSync('src/assets/marca/tecnicode-horizontal-negativo.svg','utf8').replace(/<svg([^>]*)>/,(_m,a)=>`<svg${a.replace(/\s(width|height)="[^"]*"/g,'')} style="height:40px;width:auto;display:block">`);
const c=(d,...f)=>f.map(x=>S+d+'/capturas/'+x+'.png');
const apps=[
['corredia','Corredia','Seguros','Toda la cartera de la correduría, en un solo sitio.',c('banca-seguros/corredia','01-panel','04-renovacion-comparativa','05-siniestros')],
['boxa','Boxa','Talleres','Del coche que entra a la factura, con el cliente informado.',c('automocion/boxa','01-tablero','05-inspeccion','04-orden-presupuesto')],
['trazalia','Trazalia','Agroalimentario','Trazabilidad de lotes, de la finca al cliente.',c('agroalimentario/trazalia','01-panel','02-lote-hacia-delante','04-retirada-en-curso')],
['pleitea','Pleitea','Despachos','Expedientes, plazos y agenda del despacho, bajo control.',c('legal-despachos/pleitea','01-panel','02-expediente-plazos','06-agenda')],
['cajalia','Cajalia','Comercio','El TPV en la nube para tu tienda.',c('retail-comercio/cajalia','03-tpv-moda','04-cobro','08-informes')],
['rumbix','Rumbix','Logística','Rutas optimizadas y flota en directo.',c('logistica-transporte/rumbix','01-directo','03-planificar-ahorro','06-informes-ahorro')],
['comandix','Comandix','Hostelería','De la comanda a la cocina y a la caja.',c('hosteleria-restauracion/comandix','01-plano-sala','02-kds-cocina','06-informes')],
['inspecheck','Inspecheck','Calidad','Cada inspección, registrada y a la vista.',[W+'inspecheck.png']],
['pedidia','Pedidia','Distribución','Los pedidos de tus clientes entran solos en tu ERP.',c('transversal/pedidia','01-bandeja','02-revision-pdf','07-conectores-erp')],
['planta-3d','Planta 3D','Industria','La nave entera, en 3D y en directo.',c('industria-manufactura/planta-3d','01-planta-en-vivo','06-panel-de-direccion','04-mapa-de-calor')],
['rescate','Rescate de software','Auditoría','Recupera el control de tu programa a medida.',[W+'rescate-app.webp']],
['control-negocio','Control de negocio','Gestión','Tu negocio, sin Excels sueltos.',[W+'panel-control-negocio.png']],
['synchronex','Synchronex','RRHH','Fichajes, turnos y vacaciones sin papeleo.',[W+'synchronex.webp']],
['contalia','Contalia AI','Contabilidad','La IA que lee tus facturas y tickets.',[S+'asesorias-contabilidad/contalia/apps/manual/salida/capturas/10-panel-facturas.jpg',S+'asesorias-contabilidad/contalia/apps/manual/salida/capturas/12-bandeja.jpg']],
['pacientia','Pacientia','Clínicas','Agenda, pacientes y avisos de la clínica, en un solo sitio.',c('salud-clinicas/pacientia','01-agenda-profesionales','10-recordatorios-whatsapp','09-informes-ocupacion')],
['recepta','Recepta','Turismo','El check-in se hace solo. El parte de viajeros, también.',c('turismo/recepta','01-hoy','02-checkin-llegadas','06-libro-registro')],
['credifor','Credifor','Formación','El crédito de formación de toda tu cartera, bajo control.',c('educacion-formacion/credifor','01-panel','02-cartera-empresas','06-seguros-sociales')],
['obrafy','Obrafy','Construcción','Del presupuesto a la factura, sin pasar nada a limpio.',c('construccion-inmobiliaria/obrafy','01-panel-empresa','05-certificacion','06-costes-desviaciones')],
['facturnia','Facturnia','Asesorías','Verifactu y factura electrónica para los clientes de tu asesoría.',c('asesorias-contabilidad/facturnia','02-panel-asesoria','05-factura-verifactu-face','03-modelos-del-trimestre')],
['cobria','Cobria','Cobros','Cobra antes, sin incomodar a nadie.',c('transversal/cobria','01-cartera','03-segmentos','09-caja-13-semanas')],
['seleccia','Seleccia','Selección','Contrata más rápido, con la decisión en tus manos.',[S+'rrhh/talento/capturas/tablero.png',S+'rrhh/talento/capturas/ficha.png',S+'rrhh/talento/capturas/cumplimiento.png']],
];
const mime={'.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp'};
const n = await chromium.launch({ channel: 'chrome' });
const p = await n.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
for (const [slug,nombre,sector,lema,fs] of apps) for (const [j,f] of fs.entries()) {
  if(!existsSync(f)){ console.log('FALTA',f); continue; }
  const img = `data:${mime[extname(f)]};base64,`+readFileSync(f).toString('base64');
  await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>
  @font-face { font-family: Sora; src: url("${fuente}") format("woff2"); font-weight: 100 800; }
  *{margin:0;box-sizing:border-box} body{width:1080px;height:1350px;background:#1C2333;color:#fff;font-family:Sora,sans-serif;padding:64px 48px 56px;overflow:hidden;display:flex;flex-direction:column;
   background-image:linear-gradient(to right,rgb(255 255 255/.05) 1px,transparent 1px),linear-gradient(to bottom,rgb(255 255 255/.05) 1px,transparent 1px);background-size:45px 45px}
  header{display:flex;justify-content:space-between;align-items:center}
  .k{display:flex;align-items:center;gap:12px;font-size:17px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#8AB4F8} .k i{width:12px;height:12px;background:#1A73E8;display:block}
  h1{font-size:84px;font-weight:800;letter-spacing:-.035em;line-height:1;margin-top:88px}
  p{font-size:33px;line-height:1.3;color:#C7D0E0;margin-top:22px;max-width:900px;font-weight:400}
  .v{margin-top:auto;border-radius:14px;overflow:hidden;box-shadow:0 24px 70px rgb(0 0 0/.55);border:1px solid rgb(255 255 255/.16);background:#f3f5f9}
  .b{height:32px;background:#2a3246;display:flex;align-items:center;gap:8px;padding:0 14px} .b u{width:11px;height:11px;border-radius:50%;background:#5F6368;display:block}
  .v img{display:block;width:982px;max-height:700px;object-fit:contain;background:#f3f5f9}
  footer{margin-top:44px;display:flex;justify-content:space-between;font-size:22px;color:#8FA0BC;font-weight:500} footer b{color:#fff;font-weight:700}
  </style></head><body><header>${logo}<div class="k"><i></i>${sector}</div></header>
  <h1>${nombre}</h1><p>${lema}</p>
  <div class="v"><div class="b"><u></u><u></u><u></u></div><img src="${img}"></div>
  <footer><span>Software a medida e inteligencia artificial</span><b>tecnicode.com</b></footer></body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
  await p.screenshot({ path: `${OUT}${slug}-${j+1}.jpg`, type:'jpeg', quality:92 });
}
await n.close();
