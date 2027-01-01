from c import cdp, js
import time,json,sys
L='/home/rafa/empresa/sociedad/logos/'
D={'tec':(L+'tecnicode/png/tecnicode-logo-cuadrado-marino.png','Software a medida e inteligencia artificial para empresas.\nSoftware que encaja en tu empresa.\n📩 info@tecnicode.com\n🌐 tecnicode.com','https://tecnicode.com'),
   'vel':(L+'velmek/png/velmek-logo-cuadrado-marino.png','Creamos tu tecnología.\nEquipos a medida, automatización y software industrial.\nPrimera conversación técnica gratuita.\n🌐 velmek.com','https://velmek.com')}
name=sys.argv[1]; sid=open('sid_'+name).read(); img,bio,web=D[name]
# foto
oid=cdp('Runtime.evaluate',{'expression':'document.querySelectorAll("main input[type=file]")[0]'},sid)['result']['result']['objectId']
cdp('DOM.setFileInputFiles',{'files':[img],'objectId':oid},sid)
time.sleep(8)
print('tras foto:',js(sid,'[...document.querySelectorAll("[role=dialog],[role=alert],[aria-live]")].map(d=>d.innerText.replace(/\\s+/g," ").slice(0,200)).join(" || ")'))
# web
print('web:',js(sid,'(()=>{const i=document.querySelector("main input[placeholder=Website]");return JSON.stringify({dis:i.disabled,ro:i.readOnly,v:i.value})})()'))
# bio
js(sid,'(()=>{const t=document.querySelector("main textarea");t.scrollIntoView({block:"center"});t.focus();t.select();return 1})()')
Ls=bio.split('\n')
for n,l in enumerate(Ls):
    cdp('Input.insertText',{'text':l},sid)
    if n<len(Ls)-1:
        cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'Enter','code':'Enter','windowsVirtualKeyCode':13,'text':'\r'},sid)
        cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'Enter','code':'Enter','windowsVirtualKeyCode':13},sid)
    time.sleep(0.2)
time.sleep(1)
print('bio:',json.dumps(js(sid,'document.querySelector("main textarea").value'),ensure_ascii=False))
print('submit:',js(sid,'(()=>{const b=[...document.querySelectorAll("main [role=button]")].find(b=>b.textContent.trim()=="Submit"); if(!b) return "no"; const d=b.getAttribute("aria-disabled"); b.click(); return "clic dis="+d})()'))
time.sleep(5)
print('tras guardar:',js(sid,'[...document.querySelectorAll("[role=dialog],[role=alert],[aria-live]")].map(d=>d.innerText.replace(/\\s+/g," ").slice(0,200)).join(" || ")'))
