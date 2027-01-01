# lista TODA la cola programada de una página (desplaza hasta el final): cola.py <velmek|tecnicode>
import sys,re
from collections import Counter
from h import *
cid={'velmek':'146982366','tecnicode':'147077895','tecnicode2':'147000900'}[sys.argv[1]]
s=attach(open(__import__('os').environ.get('TAB','tab.txt')).read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
if '--seguir' not in sys.argv:
    nav(s,f'https://www.linkedin.com/company/{cid}/admin/page-posts/published/?share=true&shareActorType=ORGANIZATION&shareOrganizationActor=urn%3Ali%3Afsd_company%3A{cid}',8)
    for _ in range(25):
        if js(s,'!!document.querySelector("[role=dialog] .ql-editor")')==True: break
        time.sleep(1)
    dbtn(s,'Programar publicación'); time.sleep(3); dbtn(s,'Ver todas las publicaciones programadas'); time.sleep(6)
prev=0; quieto=0
for k in range(80):
    js(s,'''(()=>{const d=[...document.querySelectorAll("[role=dialog]")].pop(); [...d.querySelectorAll("*")].filter(e=>e.scrollHeight>e.clientHeight+20).forEach(e=>e.scrollTop=e.scrollHeight); const u=[...d.querySelectorAll("li,article,[class*=item]")].pop(); if(u) u.scrollIntoView(); return 1})()''')
    time.sleep(2.5)
    t=js(s,'[...document.querySelectorAll("[role=dialog]")].map(d=>d.textContent.replace(/\\s+/g," ")).join(" ## ")')
    m=re.findall(r'Publicación: (.{5,32}?\d{1,2}:\d{2}) ?(.{0,28})',t)
    quieto=quieto+1 if len(m)==prev else 0; prev=len(m)
    if quieto>=4: break
print('total',len(m),'| primera',m[0][0] if m else None,'| última',m[-1] if m else None)
print('duplicados:',[d for d,c in Counter(a for a,b in m).items() if c>1])
if '--todo' in sys.argv:
    for x in m: print(x)
