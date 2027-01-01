# lista las publicaciones programadas de una página
import sys,re
from h import *
cid={'velmek':'146982366','tecnicode':'147077895','tecnicode2':'147000900'}[sys.argv[1]]
T=open(__import__('os').environ.get('TAB','tab.txt')).read().strip()  # se reutiliza la pestaña del Profile 8 (createTarget por contexto falla)
try:
    s=attach(T); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
    nav(s,f'https://www.linkedin.com/company/{cid}/admin/page-posts/published/?share=true&shareActorType=ORGANIZATION&shareOrganizationActor=urn%3Ali%3Afsd_company%3A{cid}',8)
    for _ in range(25):
        if js(s,'!!document.querySelector("[role=dialog] .ql-editor")')==True: break
        time.sleep(1)
    print('borrador:',repr(js(s,'document.querySelector("[role=dialog] .ql-editor").textContent.slice(0,50)')))
    dbtn(s,'Programar publicación'); time.sleep(3); dbtn(s,'Ver todas las publicaciones programadas'); time.sleep(6)
    t=js(s,'[...document.querySelectorAll("[role=dialog]")].map(d=>d.textContent.replace(/\\s+/g," ")).join(" ## ")')
    for m in re.findall(r'Publicación: (.{5,32}?\d{1,2}:\d{2}) ?(.{0,45})',t): print(m)
finally:
    pass
