import sys, json, time, random
from c import cdp, js
# uso: pub_ig.py <tec|vel> <usuario> <base> <json> <indices> [pausa]
name,user,B,J,idx=sys.argv[1:6]; pausa=int(sys.argv[6]) if len(sys.argv)>6 else 240
sid=open('sid_'+name).read(); PP=json.load(open(J)); idx=[int(x) for x in idx.split(',')]
D='[...document.querySelectorAll("[role=dialog]")].pop()'
def espera(expr,t=40):
    for _ in range(t):
        if js(sid,expr)==True: return True
        time.sleep(1)
    return False
def btn(t): return js(sid,'(()=>{const d=%s; if(!d) return false; const b=[...d.querySelectorAll("[role=button],button")].find(b=>b.textContent.trim().startsWith(%s)); if(b){b.click();return true} return false})()'%(D,json.dumps(t)))
def una(P):
    cdp('Page.navigate',{'url':f'https://www.instagram.com/{user}/'},sid); time.sleep(4)
    if not espera('!!document.querySelector("svg[aria-label=\\"New post\\"],svg[aria-label=\\"Post\\"]")'): return 'sin boton nuevo'
    time.sleep(2)
    js(sid,'document.querySelector("svg[aria-label=\\"New post\\"],svg[aria-label=\\"Post\\"]").closest("a,[role=link],[role=button],div[tabindex]").click();1')
    if not espera('!!document.querySelector("[role=dialog] input[type=file]")',5):
        js(sid,'(()=>{const e=[...document.querySelectorAll("a,[role=link],[role=button],[role=menuitem]")].filter(x=>x.textContent.trim()=="Post").pop(); if(e) e.click(); return 1})()')
        if not espera('!!document.querySelector("[role=dialog] input[type=file]")',15): return 'sin dialogo'
    time.sleep(1.5)
    oid=cdp('Runtime.evaluate',{'expression':'document.querySelector("[role=dialog] input[type=file]")'},sid)['result']['result']['objectId']
    cdp('DOM.setFileInputFiles',{'files':[(f if f.startswith('/') else B+f) for f in P['imgs']],'objectId':oid},sid)
    if not espera('!!document.querySelector("[role=dialog] svg[aria-label=\\"Select crop\\"]")'): return 'sin recorte'
    time.sleep(2)
    js(sid,'document.querySelector("[role=dialog] svg[aria-label=\\"Select crop\\"]").closest("button,[role=button]").click();1'); time.sleep(1.5)
    if not btn('Original'): return 'sin Original'
    time.sleep(1.5)
    if not btn('Next'): return 'sin Next 1'
    time.sleep(3)
    if not btn('Next'): return 'sin Next 2'
    if not espera('!!'+D+'.querySelector("[contenteditable=true]")'): return 'sin texto'
    time.sleep(1.5)
    r=json.loads(js(sid,'JSON.stringify((r=>[r.x+40,r.y+15])('+D+'.querySelector("[contenteditable=true]").getBoundingClientRect()))'))
    for t in ('mousePressed','mouseReleased'): cdp('Input.dispatchMouseEvent',{'type':t,'x':r[0],'y':r[1],'button':'left','clickCount':1},sid)
    time.sleep(1)
    L=P['texto'].split('\n')
    for n,l in enumerate(L):
        if l: cdp('Input.insertText',{'text':l},sid)
        if n<len(L)-1:
            cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'Enter','code':'Enter','windowsVirtualKeyCode':13,'text':'\r'},sid)
            cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'Enter','code':'Enter','windowsVirtualKeyCode':13},sid)
        time.sleep(0.15)
    time.sleep(2)
    ia=''
    if P.get('ia'):
        js(sid,'(()=>{const d=%s; const c=d.querySelector("input[type=checkbox]"); if(c&&!c.checked) c.click(); return 1})()'%D); time.sleep(1)
        ia=' ia='+str(js(sid,D+'.querySelector("input[type=checkbox]").checked'))
        if 'True' not in ia: return 'etiqueta IA no marcada'
    e=json.loads(js(sid,'JSON.stringify({n:'+D+'.querySelector("[contenteditable=true]").innerText.split("\\n").length, fin:'+D+'.querySelector("[contenteditable=true]").innerText.trim().slice(-12)})'))
    if e['n']!=len(L) or e['fin']!=P['texto'].strip()[-12:]: return 'NO PUBLICADO, texto raro: '+json.dumps(e,ensure_ascii=False)
    for t in ('keyDown','keyUp'): cdp('Input.dispatchKeyEvent',{'type':t,'key':'Tab','code':'Tab','windowsVirtualKeyCode':9},sid)
    time.sleep(1.5)
    if js(sid,'document.activeElement.isContentEditable')==True: return 'no sale del campo'
    if not btn('Share'): return 'sin Share'
    t=''
    for _ in range(60):
        time.sleep(2)
        t=js(sid,'[...document.querySelectorAll("[role=dialog]")].map(d=>d.innerText.replace(/\\s+/g," ").slice(0,160)).join(" || ")') or ''
        if 'has been shared' in t:
            time.sleep(4)
            cdp('Page.navigate',{'url':f'https://www.instagram.com/{user}/'},sid); time.sleep(7)
            code=js(sid,'(document.querySelector("main a[href*=\\"/p/\\"]")||{getAttribute:()=>""}).getAttribute("href").split("/p/").pop().replace("/","")')
            A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'; n=0
            for ch in str(code): n=n*64+A.index(ch)
            cap=js(sid,'fetch("/api/v1/media/%d/info/",{headers:{"x-ig-app-id":"936619743392459"},credentials:"include"}).then(r=>r.json()).then(j=>{const i=j.items[0];return (i.caption&&i.caption.text||"").length+"|"+(i.carousel_media_count||1)+"|"+i.code}).catch(e=>"err "+e)'%n)
            if not str(cap)[:1].isdigit() or str(cap).startswith('0|'): return 'SIN TEXTO '+str(cap)
            return 'PUBLICADO'+ia+' texto|imgs|codigo='+str(cap)
        if any(k in t.lower() for k in ("couldn","try again","error","restrict","confirm")): break
    return 'FALLO: '+t
for k,i in enumerate(idx):
    r=una(PP[i]); print(time.strftime('%H:%M:%S'),name,i,PP[i]['slug'],r,flush=True)
    if not r.startswith('PUBLICADO'): print('PARADO',flush=True); break
    if k<len(idx)-1: time.sleep(pausa+random.randint(0,60))
