import sys, json, time
from c import cdp, js
from h import clickxy
import datetime
# uso: pub.py <velmek|tecnicode> <indice> [--seco]
CFG={'velmek':('146982366','/home/rafa/empresa/marketing/velmek-linkedin/','#Velmek','Velmek'),
     'tecnicode':('147077895','/home/rafa/empresa/marketing/tecnicode-linkedin/','#Tecnicode','Tecnicode'),
     'tecnicode2':('147000900','/home/rafa/empresa/marketing/tecnicode-linkedin/','#Tecnicode','Tecnicode')}
cid,B,FIN,ACT=CFG[sys.argv[1]]; i=int(sys.argv[2]); seco='--seco' in sys.argv
prog=sys.argv[sys.argv.index('--prog')+1:sys.argv.index('--prog')+3] if '--prog' in sys.argv else None
T=open(__import__('os').environ.get('TAB','tab.txt')).read().strip()  # se reutiliza la pestaña del Profile 8 (createTarget por contexto falla)
sid=cdp('Target.attachToTarget',{'targetId':T,'flatten':True})['result']['sessionId']
cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},sid)
FICH=sys.argv[sys.argv.index('--fich')+1] if '--fich' in sys.argv else 'publicaciones-instagram-nuevas.json'
PP=json.load(open(B+FICH))
HOOK='''window.__fi=null; if(!window.__hook){window.__hook=1; const o=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){ if(this.type=="file"){window.__fi=this; return;} return o.call(this);}; const s=HTMLInputElement.prototype.showPicker; HTMLInputElement.prototype.showPicker=function(){ if(this.type=="file"){window.__fi=this; return;} return s.call(this);};} 1'''
def btn(lbl): return js(sid,'(()=>{const b=[...document.querySelectorAll("[role=dialog] button")].find(b=>(b.getAttribute("aria-label")||b.textContent).replace(/\\s+/g," ").trim()==%s&&!b.disabled); if(b){b.click();return true} return false})()'%json.dumps(lbl))
def espera(expr, t=45):
    for _ in range(t):
        if js(sid,expr)==True: return True
        time.sleep(1)
    return False
def una(i):
    P=PP[i]
    # pestaña reutilizada: si quedó un borrador abierto, cerrarlo con «Descartar» ANTES de navegar,
    # para que Chrome no muestre «Leave site?». Si aun así aparece, se cancela (nunca «Leave») y se aborta.
    if js(sid,'!!document.querySelector("[role=dialog] .ql-editor")')==True:
        btn('Volver'); time.sleep(1.5); btn('Descartar'); time.sleep(2.5)
        js(sid,'(()=>{const d=[...document.querySelectorAll("[role=alertdialog],[role=dialog]")].find(d=>/Guardar esta publicaci/.test(d.textContent)); if(!d) return 0; [...d.querySelectorAll("button")].find(b=>b.textContent.trim()=="Descartar").click(); return 1})()'); time.sleep(3)
    cdp('Page.navigate',{'url':f'https://www.linkedin.com/company/{cid}/admin/page-posts/published?share=true&shareActorType=ORGANIZATION&shareOrganizationActor=urn%3Ali%3Afsd_company%3A{cid}'},sid)
    time.sleep(3)
    r=cdp('Page.handleJavaScriptDialog',{'accept':False},sid)
    if 'error' not in r: return 'aviso de salida cancelado: borrador previo sin cerrar'
    if not espera('!!document.querySelector("[role=dialog] .ql-editor")'): return 'sin editor'
    time.sleep(2); js(sid,HOOK)
    L=P['texto'].split('\n')
    prev=js(sid,'document.querySelector("[role=dialog] .ql-editor").textContent')
    nimg=js(sid,'[...document.querySelectorAll("[role=dialog] img")].filter(i=>/^(data|blob)/.test(i.src)).length')
    if prev and prev.startswith(L[0]) and prev.endswith(FIN) and nimg>=1:
        pass  # borrador de esta misma publicacion, completo
    else:
        if prev or nimg:
            btn('Eliminar contenido multimedia'); time.sleep(2)
            js(sid,'document.querySelector("[role=dialog] .ql-editor").focus();document.execCommand("selectAll");document.execCommand("delete");1'); time.sleep(1)
            if js(sid,'document.querySelector("[role=dialog] .ql-editor").textContent.trim()'): return 'no pude vaciar el borrador anterior'
        if not btn('Añadir contenido'): return 'sin boton medios'
        if not espera('!!document.querySelector("#media-editor-file-selector__file-input")'): return 'sin input'
        oid=cdp('Runtime.evaluate',{'expression':'document.querySelector("#media-editor-file-selector__file-input")'},sid)['result']['result']['objectId']
        cdp('DOM.setFileInputFiles',{'files':[B+f for f in P['imgs']],'objectId':oid},sid)
        if not espera('!![...document.querySelectorAll("[role=dialog] button")].find(b=>b.textContent.trim()=="Siguiente"&&!b.disabled)'): return 'sin Siguiente'
        time.sleep(3); btn('Siguiente')
        if not espera('!!document.querySelector("[role=dialog] .ql-editor")'): return 'sin editor 2'
        time.sleep(2); js(sid,'document.querySelector("[role=dialog] .ql-editor").focus();1')
        for n,l in enumerate(L):
            if l: cdp('Input.insertText',{'text':l},sid)
            if n<len(L)-1:
                for t in ('keyDown','keyUp'): cdp('Input.dispatchKeyEvent',{'type':t,'key':'Enter','code':'Enter','windowsVirtualKeyCode':13,'text':'\r' if t=='keyDown' else ''},sid)
            time.sleep(0.12)
    time.sleep(2)
    est=js(sid,'JSON.stringify({p:document.querySelectorAll("[role=dialog] .ql-editor > p").length, ini:document.querySelector("[role=dialog] .ql-editor").textContent.slice(0,28), fin:document.querySelector("[role=dialog] .ql-editor").textContent.slice(-10), imgs:[...document.querySelectorAll("[role=dialog] img")].filter(i=>/^(data|blob)/.test(i.src)).length, actor:[...document.querySelectorAll("[role=dialog] button")].map(b=>b.textContent.replace(/\\s+/g," ").trim()).find(t=>/Publicar para/.test(t)), botones:[...document.querySelectorAll("[role=dialog] button")].map(b=>(b.getAttribute("aria-label")||b.textContent).replace(/\\s+/g," ").trim()).filter(x=>x).slice(0,40)})')
    e=json.loads(est)
    if e['p']!=len(L) or not e['fin'].endswith(FIN) or e['imgs']<1 or ACT not in (e['actor'] or ''): return 'NO PUBLICADO, estado raro: '+est
    if seco: return 'seco: '+est
    if prog:
        d=datetime.datetime.strptime(prog[0],'%d/%m/%Y'); hh=prog[1]
        DS=['lunes','martes','miércoles','jueves','viernes','sábado','domingo'][d.weekday()]
        MS=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'][d.month-1]
        lab=f'{DS}, {d.day} de {MS} de {d.year}'
        cab=f"{DS[:3]}, {d.day} {MS[:3]}"; hc=hh.lstrip('0')
        if not btn('Programar publicación'): return 'sin boton programar'
        if not espera('!!document.querySelector("#share-post__scheduled-date")',20): return 'sin dialogo de fecha'
        time.sleep(1.5); clickxy(sid,'document.querySelector("#share-post__scheduled-date")'); time.sleep(1.5)
        SEL='[...document.querySelectorAll("[role=dialog] button")].find(b=>(b.getAttribute("aria-label")||"").startsWith(%s)&&!b.disabled)'%json.dumps(lab)
        for _ in range(4):
            if js(sid,'!!'+SEL)==True: break
            clickxy(sid,'[...document.querySelectorAll("[role=dialog] button")].find(b=>(b.getAttribute("aria-label")||"")=="Próximo mes")'); time.sleep(2.5)
        if not clickxy(sid,SEL): return 'sin dia '+lab
        time.sleep(1.5)
        js(sid,'(()=>{const i=document.querySelector("#share-post__scheduled-time");i.focus();i.select();return 1})()')
        cdp('Input.insertText',{'text':hh},sid); time.sleep(0.5)
        for t in ('keyDown','keyUp'): cdp('Input.dispatchKeyEvent',{'type':t,'key':'Enter','code':'Enter','windowsVirtualKeyCode':13},sid)
        time.sleep(1); js(sid,'document.querySelector("#share-post__scheduled-time").blur();1'); time.sleep(1.5)
        h=js(sid,'document.querySelector("[role=dialog]").textContent.replace(/\\s+/g," ").slice(0,120)')
        if f'{cab}, {hc} ' not in h: return 'NO PROGRAMADO, cabecera rara: '+h
        btn('Siguiente')
        if not espera('/Publicación: %s a las %s/.test(document.querySelector("[role=dialog]").textContent.replace(/\\s+/g," "))'%(cab,hc),20): return 'NO PROGRAMADO, sin resumen de fecha'
        time.sleep(1.5)
        if not btn('Programar'): return 'sin boton Programar final'
        ok=espera('[...document.querySelectorAll("[role=dialog],[role=alert],.artdeco-toast-item")].some(d=>/Publicación programada/.test(d.textContent))',40)
        return ('PROGRAMADO ' if ok else 'SIN CONFIRMAR ')+cab+' '+hc
    btn('Publicar')
    ok=espera('[...document.querySelectorAll("[role=dialog]")].some(d=>/Se ha publicado/.test(d.textContent))',60)
    return ('PUBLICADO ' if ok else 'SIN CONFIRMAR ')+est
try:
    print(sys.argv[1], i, PP[i]['slug'], una(i), flush=True)
finally:
    pass
