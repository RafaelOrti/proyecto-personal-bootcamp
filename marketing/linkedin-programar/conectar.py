# envía solicitudes de contacto sin nota desde resultados de búsqueda: conectar.py <tab.txt|dst.txt> <tope> "<busqueda1>" "<busqueda2>" ...
import sys,urllib.parse,random
from h import *
import re
s=attach(open(sys.argv[1]).read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
tope=int(sys.argv[2]); n=0; log=open('conectar-registro.txt','a')
B='[...document.querySelectorAll("main button, main a")].filter(b=>/^Invita a .* a conectar$/.test(b.getAttribute("aria-label")||""))'
for q in sys.argv[3:]:
    for pag in (1,2,3):
        if n>=tope: break
        nav(s,'https://www.linkedin.com/search/results/people/?keywords='+urllib.parse.quote(q)+'&origin=GLOBAL_SEARCH_HEADER&page=%d'%pag,8)
        k=js(s,B+'.length') or 0
        if not isinstance(k,int) or k==0: break
        for i in range(k):
            if n>=tope: break
            nom=js(s,B+'[%d].getAttribute("aria-label")'%i)
            if not isinstance(nom,str): continue
            clickxy(s,B+'[%d]'%i); time.sleep(2.5)
            D='[...document.querySelectorAll("[role=dialog],dialog[open]")].filter(d=>!/vjs/.test(d.className))'
            txt=js(s,D+'.map(d=>d.innerText).join(" ").replace(/\\s+/g," ").slice(0,300)') or ''
            if re.search(r'límite|limit|correo electrónico|email|verific',txt,re.I):
                print('PARO:',txt[:200],flush=True); log.close(); sys.exit()
            ok=js(s,'(()=>{const b=%s.flatMap(d=>[...d.querySelectorAll("button")]).find(b=>/^Enviar sin nota$/.test((b.getAttribute("aria-label")||b.textContent).trim())); if(b){b.click();return true} return false})()'%D)
            time.sleep(2)
            if ok==True or not txt:
                n+=1; print(n,nom[9:-11],flush=True); log.write('%s\t%s\t%s\t%s\n'%(time.strftime('%Y-%m-%d'),sys.argv[1],q,nom[9:-11]))
            else: print('?',nom,txt[:120],flush=True)
            time.sleep(random.uniform(4,9))
print('enviadas',n)
