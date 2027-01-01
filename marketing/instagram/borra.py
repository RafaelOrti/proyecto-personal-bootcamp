import sys,time,json
from c import cdp, js
name=sys.argv[1]; codes=sys.argv[2].split(','); sid=open('sid_'+name).read()
def espera(expr,t=20):
    for _ in range(t):
        if js(sid,expr)==True: return True
        time.sleep(1)
    return False
def btn(t): return js(sid,'(()=>{const b=[...document.querySelectorAll("[role=dialog] button,[role=dialog] [role=button]")].filter(b=>b.textContent.trim()==%s).pop(); if(b){b.click();return true} return false})()'%json.dumps(t))
for c in codes:
    cdp('Page.navigate',{'url':f'https://www.instagram.com/p/{c}/'},sid); time.sleep(4)
    if not espera('!!document.querySelector("svg[aria-label=\\"More options\\"]")'): print(c,'sin menu'); continue
    cap=js(sid,'(document.querySelector("h1")?.innerText||"").slice(0,40)')
    if '--leer' in sys.argv: print(c,cap); continue
    js(sid,'document.querySelector("svg[aria-label=\\"More options\\"]").closest("button,[role=button]").click();1'); time.sleep(2)
    if not btn('Delete'): print(c,'sin Delete'); continue
    time.sleep(2); ok=btn('Delete'); time.sleep(4)
    print(c,cap,'BORRADO' if ok else 'sin confirmar',flush=True); time.sleep(6)
