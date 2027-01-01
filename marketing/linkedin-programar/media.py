# sube ejemplos de trabajo a la sección de servicios: media.py <velmek|tecnicode> [--seco]
import sys,os,glob
from h import *
M='/home/rafa/empresa/marketing/'
CFG={'tecnicode':('https://www.linkedin.com/services/page/a2828b3496b156a393',M+'tecnicode-linkedin/',['pacientia','contalia','obrafy','facturnia','recadia','alquilia','cajalia','cobria']),
     'velmek':('https://www.linkedin.com/services/page/0a810a3496b152295b',M+'velmek-linkedin/',['ritmia','planta-3d','atisba','averix','planifica','lotea','ofertec','estibo'])}
url,base,slugs=CFG[sys.argv[1]]
TIT={'pacientia':'Pacientia: el programa de la clínica privada','contalia':'Contalia AI: facturas y tickets leídos con IA','obrafy':'Obrafy: gestión de obra, del presupuesto a la factura','facturnia':'Facturnia: Verifactu para los clientes de la asesoría','recadia':'Recadia: el agente de IA de la asesoría','alquilia':'Alquilia: el programa de la alquiladora de maquinaria','cajalia':'Cajalia: el TPV en la nube para el comercio','cobria':'Cobria: cobro amable de facturas con IA',
 'averix':'El saber de tu técnico sénior, a cualquier hora','lotea':'Inventario de fábrica con lotes y trazabilidad','estibo':'Cada palé en su hueco y cada pedido a la primera'}
pubs={}
for f in sorted(glob.glob(base+'publicaciones*.json')):
    for p in json.load(open(f)):
        if 'slug' in p and 'imgs' in p: pubs[p['slug']]=p
items=[]
for sl in slugs:
    p=pubs[sl]; par=[x.strip() for x in p['texto'].split('\n') if x.strip()]
    tit=par[0].replace('Presentamos ','').replace('Software industrial: ','')
    tit=tit[0].upper()+tit[1:]
    tit=TIT.get(sl,tit)
    if sys.argv[1]=='tecnicode': desc=par[1]
    else: desc=par[1]+(' '+par[2] if len(par[1])<200 and not par[2][0] in '🖥📈🔔🔗' and par[2][0].isalnum() else '')
    img=base+p['imgs'][0]; assert os.path.exists(img),img
    assert len(tit)<=58,(tit,len(tit)); assert len(desc)<=500
    items.append((tit,desc,img)); print(len(tit),tit,'|',desc[:140],'|',img.split('/')[-1])
if '--seco' in sys.argv: sys.exit()
s=attach(open('tab.txt').read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s); cdp('DOM.enable',None,s)
def setv(i,v,proto):
    js(s,'(()=>{const t=document.getElementById(%s);t.focus();Object.getOwnPropertyDescriptor(%s.prototype,"value").set.call(t,%s);t.dispatchEvent(new Event("input",{bubbles:true}));t.dispatchEvent(new Event("change",{bubbles:true}));t.blur();})()'%(json.dumps(i),proto,json.dumps(v)))
for tit,desc,img in items:
    nav(s,url+'/admin/',9)
    if tit in rd(s,6000): print('ya está',tit); continue
    clickxy(s,'[...document.querySelectorAll("main button,main a")].find(b=>["Añadir contenido","Añadir","Añadir nuevo contenido multimedia"].includes((b.getAttribute("aria-label")||b.textContent).trim())||b.textContent.trim()=="Añadir contenido")'); time.sleep(4)
    if js(s,'!!document.getElementById("showcase-upload-image-input")')!=True: print('SIN INPUT',js(s,'JSON.stringify([...document.querySelectorAll("main button,main a")].map(b=>(b.getAttribute("aria-label")||b.textContent).trim().slice(0,40)))')); break
    doc=cdp('DOM.getDocument',{'depth':0},s)['result']['root']['nodeId']
    n=cdp('DOM.querySelector',{'nodeId':doc,'selector':'#showcase-upload-image-input'},s)['result']['nodeId']
    cdp('DOM.setFileInputFiles',{'nodeId':n,'files':[img]},s)
    for _ in range(25):
        time.sleep(1)
        if js(s,'!!document.getElementById("showcase-add-edit-media-title-field")')==True: break
    else: print('SIN DIALOGO',tit); break
    time.sleep(2)
    setv('showcase-add-edit-media-title-field',tit,'HTMLInputElement'); setv('showcase-add-edit-media-description-field',desc,'HTMLTextAreaElement'); time.sleep(1)
    ok=js(s,'document.getElementById("showcase-add-edit-media-title-field").value')==tit
    print(tit,'| campos',ok,'| guardar',ok and dbtn(s,'Guardar'))
    if not ok: break
    for _ in range(30):
        time.sleep(1)
        if js(s,'!!document.getElementById("showcase-add-edit-media-title-field")')!=True: break
    time.sleep(3)
nav(s,url+'/admin/',9); t=rd(s,6000); print(t[t.find('Contenido multimedia'):][:1500])
