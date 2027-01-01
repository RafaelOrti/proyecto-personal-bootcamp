# programa una publicación en el perfil personal (editor nuevo /sharing/compose, pestaña dst.txt)
# uso: pers.py <indice> <DD/MM/AAAA> <HH:MM> [--seco]
import sys, json, time
from h import *
i=int(sys.argv[1]); fecha,hora=sys.argv[2],sys.argv[3]; seco='--seco' in sys.argv
P=json.load(open('personal/publicaciones.json'))[i]
s=attach(open('dst.txt').read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
def espera(e,t=40):
    for _ in range(t):
        if js(s,e)==True: return True
        time.sleep(1)
    return False
def boton(txt,donde='document'):
    return clickxy(s,'[...%s.querySelectorAll("button")].find(b=>(b.getAttribute("aria-label")||b.textContent).replace(/\\s+/g," ").trim()==%s&&!b.disabled)'%(donde,json.dumps(txt)))
def fijar(sel,val):
    return js(s,'(()=>{const i=%s; i.focus(); Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,"value").set.call(i,%s); i.dispatchEvent(new Event("input",{bubbles:true})); i.dispatchEvent(new Event("change",{bubbles:true})); i.blur(); return i.value})()'%(sel,json.dumps(val)))
def una():
    js(s,'window.onbeforeunload=null;1'); nav(s,'about:blank',1); nav(s,'https://www.linkedin.com/sharing/compose',7)
    if not espera('!!document.querySelector(".tiptap")'): return 'sin editor'
    if js(s,'document.querySelector(".tiptap").textContent.trim()') or js(s,'document.querySelectorAll("main img[src^=blob], main img[src^=data]").length'): return 'hay un borrador previo: no toco nada'
    js(s,'''window.__fi=null; if(!window.__hook){window.__hook=1; const o=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){ if(this.type=="file"){window.__fi=this; return;} return o.call(this);}; } 1''')
    clickxy(s,'document.querySelector(\'button[aria-label="Contenido multimedia"]\')'); time.sleep(3)
    if js(s,'!!window.__fi')!=True: return 'sin input de archivo'
    oid=cdp('Runtime.evaluate',{'expression':'window.__fi'},s)['result']['result']['objectId']
    cdp('DOM.setFileInputFiles',{'files':P['imgs'],'objectId':oid},s)
    if not espera('!![...document.querySelectorAll("button")].find(b=>b.textContent.trim()=="Siguiente"&&!b.disabled)',60): return 'sin Siguiente'
    time.sleep(3); boton('Siguiente'); time.sleep(4)
    if not espera('!!document.querySelector(".tiptap")'): return 'sin editor tras la imagen'
    clickxy(s,'document.querySelector(".tiptap")'); time.sleep(1)
    L=P['texto'].split('\n')
    for n,l in enumerate(L):
        if l: cdp('Input.insertText',{'text':l},s)
        if n<len(L)-1:
            for t in ('keyDown','keyUp'): cdp('Input.dispatchKeyEvent',{'type':t,'key':'Enter','code':'Enter','windowsVirtualKeyCode':13,'text':'\r' if t=='keyDown' else ''},s)
        time.sleep(0.12)
    time.sleep(2)
    est=json.loads(js(s,'JSON.stringify({p:document.querySelectorAll(".tiptap > p").length, txt:document.querySelector(".tiptap").innerText, imgs:[...document.querySelectorAll("img")].filter(i=>/^(blob|data)/.test(i.src)||/dms\\/image|media/.test(i.src)&&i.width>200).length})'))
    plano=lambda t:' '.join(t.split())
    if plano(est['txt'])!=plano(P['texto']): return 'texto distinto: '+repr(est['txt'][:80])+' p='+str(est['p'])
    if est['imgs']<1: return 'sin imagen en el borrador'
    RELOJ='(document.querySelector(\'[aria-label="Programadas"]\')||[...document.querySelectorAll("dialog a")].find(a=>/^\\d+$/.test(a.textContent.trim())))'
    if not clickxy(s,RELOJ): return 'sin botón de programar'
    time.sleep(3)
    I='[...document.querySelectorAll("dialog input")].filter(i=>i.type=="text")'
    if not espera(I+'.length>=2',10): return 'sin diálogo de fecha'
    def teclear(n,val):
        clickxy(s,I+'[%d]'%n); time.sleep(0.8)
        for t in ('keyDown','keyUp'): cdp('Input.dispatchKeyEvent',{'type':t,'key':'a','code':'KeyA','windowsVirtualKeyCode':65,'modifiers':2},s)
        cdp('Input.insertText',{'text':val},s); time.sleep(1); js(s,I+'[%d].blur();1'%n); time.sleep(1.2)
    teclear(0,fecha); teclear(1,hora)
    res=js(s,'(document.body.innerText.replace(/\\s+/g," ").match(/Publicando el.{0,30}/)||["sin resumen"])[0]')
    d,m=int(fecha[:2]),int(fecha[3:5]); MS=['ene','feb','mar','abr','may','jun','jul','ago','sept','oct','nov','dic'][m-1]
    if f'{d} de {MS}' not in res or hora.lstrip('0') not in res: return 'resumen de fecha raro: '+res
    D='[...document.querySelectorAll("dialog")].find(d=>d.querySelector("input")&&/Confirmar/.test(d.textContent))'
    if seco: return 'seco OK: p=%d imgs=%d | %s'%(est['p'],est['imgs'],res[-70:])
    boton('Confirmar',D); time.sleep(3)
    b=js(s,'[...document.querySelectorAll("button")].map(b=>b.textContent.trim()).filter(t=>/^(Programar|Publicar)$/.test(t)).join(",")')
    if b!='Programar': return 'el botón final no es Programar: '+b
    boton('Programar')
    time.sleep(3)
    if js(s,'/límite de publicaciones/.test(document.body.innerText)')==True: return 'LÍMITE DIARIO de LinkedIn: no se programa (cerrar el borrador con Descartar)'
    ok=espera('/programad/i.test([...document.querySelectorAll("[role=alert],[data-test-artdeco-toast-item-type],[aria-live]")].map(e=>e.textContent).join(" "))||!document.querySelector(".tiptap")||document.querySelector(".tiptap").textContent.trim()==""',40)
    return ('PROGRAMADO ' if ok else 'SIN CONFIRMAR ')+fecha+' '+hora
print(i,P['slug'],una(),flush=True)
