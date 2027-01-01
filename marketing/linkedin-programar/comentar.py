# comenta una publicación del resultado de búsqueda abierto en dst.txt: comentar.py "<texto que identifica la publicación>" "<comentario>"
import sys
from h import *
s=attach(open('dst.txt').read().strip()); clave,txt=sys.argv[1],sys.argv[2]
IT='[...document.querySelectorAll("div[role=listitem]")].find(e=>e.innerText.includes(%s))'%json.dumps(clave)
E=IT+'.querySelector("[contenteditable=true][aria-label=\\"Editor de texto para crear comentarios\\"]")'  # el editor DE ESA publicación (antes cogía el primero de la página)
if js(s,'!!'+E)!=True:
    clickxy(s,'[...'+IT+'.querySelectorAll("button,a")].find(b=>(b.getAttribute("aria-label")||b.textContent).replace(/\\s+/g," ").trim()=="Comentar")'); time.sleep(4)
if (js(s,E+'.innerText') or '').strip()=='':
    clickxy(s,E); time.sleep(1); cdp('Input.insertText',{'text':txt},s); time.sleep(2)
assert js(s,E+'.innerText').strip()==txt, 'texto distinto'
r=js(s,'''(()=>{let c=%s; for(let i=0;i<8;i++){c=c.parentElement; const b=[...c.querySelectorAll("button")].find(b=>b.textContent.trim()=="Comentar"&&!b.disabled); if(b){b.click();return true}} return false})()'''%E)
time.sleep(6)
ok=js(s,IT+'.innerText.includes(%s)'%json.dumps(txt[:60]))
print('enviado' if r==True and ok==True else 'NO CONFIRMADO', r, ok, js(s,'(document.body.innerText.match(/límite[^.]*\\./)||[""])[0]'))
open('comentarios-registro.txt','a').write('%s\t%s\t%s\n'%(time.strftime('%Y-%m-%d'),clave,txt))
