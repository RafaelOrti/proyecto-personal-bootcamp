# añade ubicación sin calle: ubic.py <cid> <ciudad> <provincia> [--seco]
import sys
from h import *
cid,ciudad,prov=sys.argv[1:4]
s=attach(open(__import__('os').environ.get('TAB','tab.txt')).read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
nav(s,'https://www.linkedin.com/company/%s/admin/dashboard?editPage=true&anchor=organization-address-country-field'%cid,10)
P='organization-address-'
print('paises:',js(s,'[...document.getElementById("%scountry-field").options].filter(o=>/Espa/.test(o.textContent)).map(o=>o.value+"="+o.textContent.trim()).join(";")'%P))
js(s,'(()=>{const e=document.getElementById("%scountry-field");const o=[...e.options].find(o=>o.textContent.trim()=="España");e.value=o.value;e.dispatchEvent(new Event("change",{bubbles:true}));})()'%P); time.sleep(2)
def setv(i,v):
    js(s,'(()=>{const t=document.getElementById(%s);t.focus();Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,"value").set.call(t,%s);t.dispatchEvent(new Event("input",{bubbles:true}));t.dispatchEvent(new Event("change",{bubbles:true}));t.blur();})()'%(json.dumps(i),json.dumps(v)))
if not js(s,'document.getElementById("opt-out-street-address-checkbox").checked'):
    js(s,'document.getElementById("opt-out-street-address-checkbox").click()'); time.sleep(1.5)
setv(P+'city-field',ciudad); setv(P+'geo-area-field',prov); time.sleep(1.5)
Q='JSON.stringify([...document.querySelectorAll("[id^=organization-address],#opt-out-street-address-checkbox")].map(i=>[i.id.slice(21),i.tagName=="SELECT"?(i.selectedOptions[0]||{}).textContent.trim():i.value,i.checked,i.required,i.disabled]))'
print(js(s,Q))
print('errores:',js(s,'[...document.querySelectorAll(".artdeco-inline-feedback--error")].map(e=>e.textContent.trim()).join("|")'))
print('botones:',js(s,'JSON.stringify([...document.querySelectorAll("button")].map(b=>b.textContent.replace(/\\s+/g," ").trim()+(b.disabled?"(off)":"")).filter(x=>/^(Guardar|Añadir|Cancelar|Descartar)/.test(x)))'))
if '--seco' not in sys.argv:
    print('clic:',js(s,'(()=>{const b=[...document.querySelectorAll("button")].find(b=>b.textContent.replace(/\\s+/g," ").trim()=="Guardar"&&!b.disabled);if(b){b.click();return true}return false})()'))
    time.sleep(6); print('dlg:',dbtn(s,'No, gracias')); time.sleep(2)
    print('errores:',js(s,'[...document.querySelectorAll(".artdeco-inline-feedback--error")].map(e=>e.textContent.trim()).join("|")'))
    nav(s,'https://www.linkedin.com/company/%s/admin/edit/?editPageActiveTab=info'%cid,10)
    t=rd(s,9000); i=t.find('Actualiza las ubicaciones'); print(t[i:i+350])
