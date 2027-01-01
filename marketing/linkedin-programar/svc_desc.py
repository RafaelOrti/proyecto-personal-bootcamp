# cambia la descripción de la sección de servicios: svc_desc.py <url-servicios> <texto>
import sys
from h import *
url,txt=sys.argv[1].rstrip('/'),sys.argv[2]; assert len(txt)<=500,len(txt)
s=attach(open('tab.txt').read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
nav(s,url+'/admin/edit/',10)
F='document.querySelector("[role=dialog] textarea")'
print('antes:',js(s,F+'.value')[-70:])
js(s,'(()=>{const t=%s;t.focus();Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,"value").set.call(t,%s);t.dispatchEvent(new Event("input",{bubbles:true}));t.dispatchEvent(new Event("change",{bubbles:true}));t.blur();})()'%(F,json.dumps(txt))); time.sleep(1.5)
assert js(s,F+'.value')==txt
print('guardar:',dbtn(s,'Guardar')); time.sleep(7)
nav(s,url+'/admin/',9); t=rd(s,1500); print(txt[-60:] in t or txt[:200] in t, t[t.find('Resumen'):][:700])
