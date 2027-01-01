# cambia el «Resumen» de la página: edit_res.py <cid> <archivo.txt>
import sys
from h import *
cid=sys.argv[1]; txt=open(sys.argv[2],encoding='utf-8').read().strip()
assert len(txt)<=2000, len(txt)
s=attach(open('tab-mia.txt').read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
nav(s,'https://www.linkedin.com/company/%s/admin/edit/?editPageActiveTab=details'%cid,9)
F='[...document.querySelectorAll("main textarea")].find(t=>t.labels&&t.labels[0]&&/Resumen/.test(t.labels[0].textContent))'
print('antes:',len(js(s,F+'.value')))
js(s,'(()=>{const t=%s;t.scrollIntoView({block:"center"});t.focus();const set=Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,"value").set;set.call(t,%s);t.dispatchEvent(new Event("input",{bubbles:true}));t.dispatchEvent(new Event("change",{bubbles:true}));t.blur();})()'%(F,json.dumps(txt))); time.sleep(1.5)
v=js(s,F+'.value'); print('ahora igual:',v==txt,len(v))
print('botones:',js(s,'JSON.stringify([...document.querySelectorAll("button")].map(b=>b.textContent.replace(/\\s+/g," ").trim()+(b.disabled?"(off)":"")).filter(x=>/Guardar|Save|Descartar|Cancel/.test(x)))'))
if v==txt and '--seco' not in sys.argv:
    print('clic:',js(s,'(()=>{const b=[...document.querySelectorAll("button")].find(b=>b.textContent.replace(/\\s+/g," ").trim()=="Guardar"&&!b.disabled);if(b){b.click();return true}return false})()'))
    time.sleep(6)
    print(js(s,'[...document.querySelectorAll("[role=alert],.artdeco-toast-item")].map(e=>e.textContent.replace(/\\s+/g," ").trim()).join(" | ")'))
    nav(s,'https://www.linkedin.com/company/%s/admin/edit/?editPageActiveTab=details'%cid,9)
    print('guardado:',js(s,F+'.value')==txt)
