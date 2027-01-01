import { readFileSync } from 'node:fs';
import { extname } from 'node:path';
import { chromium } from '@playwright/test';
const B='/home/rafa/empresa/marketing/velmek-linkedin/', OUT='/home/rafa/empresa/marketing/instagram/velmek/';
const f='data:font/woff2;base64,'+readFileSync(B+'marca/archivo.woff2').toString('base64');
const logo='data:image/png;base64,'+readFileSync(B+'marca/logo-neg.png').toString('base64');
const PP=[...JSON.parse(readFileSync(B+'publicaciones-instagram.json','utf8')),...JSON.parse(readFileSync(B+'publicaciones-instagram-nuevas.json','utf8'))];
const K={soporte:'Diagnóstico y soporte',control:'Automatización y control',equipos:'Equipos a medida',retrofit:'Retrofit',postcosecha:'Postcosecha',dosificacion:'Dosificación',agro:'Agricultura conectada','planta-3d':'Software industrial',ritmia:'Software industrial',atisba:'Software industrial',averix:'Software industrial',planifica:'Software industrial',hmi:'HMI y SCADA',electronica:'Electrónica a medida',iiot:'IIoT y conectividad',plc:'PLC y control',banco:'Bancos de ensayo',prototipo:'De la idea al producto',portatil:'Análisis portátil'};
const S='/home/rafa/projects/codeintime/sectores/industria-manufactura/';
const RAW={'planta-3d':['planta-3d/capturas/01-planta-en-vivo.png','planta-3d/capturas/06-panel-de-direccion.png','planta-3d/capturas/04-mapa-de-calor.png'],ritmia:['ritmia/capturas/02-tablero-paterna.png','ritmia/capturas/04-paros-pareto.png','ritmia/capturas/06-informe-turno.png'],averix:['averix/capturas/08-panel-direccion.png','averix/capturas/05-parte-sat.png','averix/capturas/06-base-de-conocimiento.png'],planifica:['planifica/capturas/01-gantt.png','planifica/capturas/02-carga-maquina.png','planifica/capturas/03-ordenes.png']};
const mime={'.png':'image/png','.jpg':'image/jpeg'};
const n=await chromium.launch({channel:'chrome'}); const p=await n.newPage({viewport:{width:1080,height:1350}});
for(const P of PP){ if(['metodo','presentacion'].includes(P.slug)) continue;
  const t=P.texto.split('\n')[0].replace(/^Software industrial: /,'').replace(/^./,c=>c.toUpperCase());
  const raw=RAW[P.slug]; for(const [j,im] of (raw||P.imgs).entries()){
    const img=`data:${mime[extname(im)]};base64,`+readFileSync((raw?S:B)+im).toString('base64');
    await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:A;src:url(${f}) format("woff2");font-weight:100 900}
    *{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#25292B;color:#fff;font-family:A,sans-serif;overflow:hidden;display:flex;flex-direction:column}
    .ph{width:1080px;height:${P.ia?720:608}px;object-fit:cover;display:block}
    .t{flex:1;padding:${P.ia?52:70}px 64px 56px;display:flex;flex-direction:column}
    .k{font-size:21px;letter-spacing:.2em;text-transform:uppercase;color:#F5A800;font-weight:700}
    h1{font-size:${t.length>62?50:58}px;line-height:1.08;font-weight:800;letter-spacing:-.02em;margin-top:22px}
    .bar{width:96px;height:8px;background:#F5A800;margin-top:30px}
    .pie{margin-top:auto;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgb(255 255 255/.2);padding-top:26px;font-size:24px;color:#C9CDCB} .pie img{height:44px} .pie b{color:#fff}
    </style></head><body>${raw?`<div style="padding:56px 40px 0"><div style="border-radius:12px;overflow:hidden;border:1px solid rgb(255 255 255/.18);box-shadow:0 20px 60px rgb(0 0 0/.5)"><div style="height:30px;background:#3a3f42"></div><img src="${img}" style="display:block;width:998px"></div></div>`:`<img class="ph" src="${img}">`}<div class="t"><div class="k">${K[P.slug]}</div><h1>${t}</h1><div class="bar"></div><div class="pie"><img src="${logo}"><b>velmek.com</b></div></div></body></html>`);
    await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(120);
    await p.screenshot({path:`${OUT}${P.slug}-${j+1}.jpg`,type:'jpeg',quality:92});
  }}
// tarjetas de marca en vertical
const css=`@font-face{font-family:A;src:url(${f}) format("woff2");font-weight:100 900}*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#25292B;color:#fff;font-family:A,sans-serif;padding:80px 72px 64px;overflow:hidden;display:flex;flex-direction:column}
.logo{height:60px;align-self:flex-start}.k{font-size:22px;letter-spacing:.2em;text-transform:uppercase;color:#F5A800;font-weight:700}
h1{font-weight:800;letter-spacing:-.02em;line-height:1.03}p{font-size:36px;line-height:1.35;color:#C9CDCB;margin-top:36px}
.pie{margin-top:auto;display:flex;justify-content:space-between;border-top:1px solid rgb(255 255 255/.2);padding-top:28px;font-size:25px;color:#C9CDCB}.pie b{color:#fff}
ol{list-style:none;margin-top:50px;display:grid;gap:26px}li{display:flex;gap:26px;border-bottom:1px solid rgb(255 255 255/.12);padding-bottom:24px}li i{font-style:normal;font-weight:800;color:#F5A800;font-size:44px;width:50px;line-height:1}li b{display:block;font-size:34px;font-weight:700}li span{display:block;font-size:27px;color:#C9CDCB;margin-top:6px}`;
const C={presentacion:`<img class="logo" src="${logo}"><div class="k" style="margin-top:230px">Desarrollo tecnológico</div><h1 style="font-size:128px;margin-top:26px">Creamos tu<br>tecnología.</h1><p>Ingeniería mecánica, electrónica, control y software industrial en un mismo equipo. Del problema a la solución funcionando en tu planta.</p><div class="pie"><span>Equipos a medida · Automatización · Software</span><b>velmek.com</b></div>`,
 metodo:`<img class="logo" src="${logo}"><div class="k" style="margin-top:70px">Cómo trabajamos</div><h1 style="font-size:66px;margin-top:22px">Cada paso, un resultado y una decisión.</h1><ol><li><i>1</i><div><b>Cuéntanos tu problema</b><span>La primera conversación técnica es gratuita.</span></div></li><li><i>2</i><div><b>Diagnóstico</b><span>Qué pasa y qué solución tiene sentido.</span></div></li><li><i>3</i><div><b>Viabilidad y prototipo</b><span>Validamos antes de invertir en grande.</span></div></li><li><i>4</i><div><b>Desarrollo y puesta en marcha</b><span>Llave en mano, probado en taller y en planta.</span></div></li><li><i>5</i><div><b>Soporte</b><span>Seguimos a tu lado.</span></div></li></ol><div class="pie"><span>Creamos tu tecnología</span><b>velmek.com</b></div>`};
for(const [k,h] of Object.entries(C)){ await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${h}</body></html>`); await p.evaluate(()=>document.fonts.ready); await p.screenshot({path:`${OUT}${k}-1.jpg`,type:'jpeg',quality:92}); }
await n.close();
