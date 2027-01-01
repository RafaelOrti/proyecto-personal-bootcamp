# tamaño de empresa de la página: tam.py <cid> <texto de la opción, p. ej. 11-50> [--seco]
import sys
from h import *
cid,quiero=sys.argv[1:3]
s=attach(open('tab.txt').read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
nav(s,'https://www.linkedin.com/company/%s/admin/dashboard?editPage=true'%cid,10)
SEL='[...document.querySelectorAll("select")].find(e=>[...e.options].some(o=>/2-10/.test(o.textContent)))'
print('opciones:',js(s,'(()=>{const e=%s;return e?e.id+" | actual="+(e.selectedOptions[0]||{textContent:""}).textContent.trim()+" | "+[...e.options].map(o=>o.textContent.trim()).join(";"):"NO HAY"})()'%SEL))
if '--seco' in sys.argv: sys.exit()
print('puesto:',js(s,'(()=>{const e=%s;const o=[...e.options].find(o=>o.textContent.trim().startsWith(%s));if(!o)return "sin opcion";e.value=o.value;e.dispatchEvent(new Event("change",{bubbles:true}));return o.textContent.trim()})()'%(SEL,json.dumps(quiero)))); time.sleep(2)
print('errores:',js(s,'[...document.querySelectorAll(".artdeco-inline-feedback--error")].map(e=>e.textContent.trim()).join("|")'))
print('clic:',js(s,'(()=>{const b=[...document.querySelectorAll("button")].find(b=>b.textContent.replace(/\\s+/g," ").trim()=="Guardar"&&!b.disabled);if(b){b.click();return true}return false})()'))
time.sleep(6); print('dlg:',dbtn(s,'No, gracias')); time.sleep(2)
nav(s,'https://www.linkedin.com/company/%s/admin/dashboard?editPage=true'%cid,10)
print('ahora:',js(s,'(()=>{const e=%s;return e?(e.selectedOptions[0]||{textContent:""}).textContent.trim():"NO HAY"})()'%SEL))
