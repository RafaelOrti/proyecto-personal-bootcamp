# edita (o crea) un idioma de la página: idioma.py <cid> <"English"|"Español"> <lema> <archivo descripcion> [--nuevo] [--defecto] [--seco]
import sys
from h import *
cid,idi,lema,arch=sys.argv[1:5]; txt=open(arch,encoding='utf-8').read().strip()
s=attach(open('tab-mia.txt').read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
V='.filter(e=>e.getBoundingClientRect().height>0)'
C=lambda n:'[...document.querySelectorAll("[name=%s]")]'%n+V+'[0]'
def abrir():
    nav(s,f'https://www.linkedin.com/company/{cid}/admin/edit/?editPageActiveTab=details',10); time.sleep(2)
    M='[...document.querySelectorAll("main button, main [role=tab]")].filter(b=>/^Más/.test(b.textContent.replace(/\\s+/g," ").trim()))'+V
    if js(s,M+'.length'):
        clickxy(s,M+'[0]'); time.sleep(2.5)
        clickxy(s,'[...document.querySelectorAll("[role=menu] *,.artdeco-dropdown__content *")].filter(e=>e.textContent.trim()=="Idiomas")'+V+'.pop()')
    else:
        clickxy(s,'[...document.querySelectorAll("main button, main [role=tab]")].filter(b=>b.textContent.replace(/\\s+/g," ").trim()=="Idiomas")'+V+'[0]')
    for _ in range(12):
        if js(s,'[...document.querySelectorAll("main tr")]'+V+'.length')>=2: break
        time.sleep(1)
def tabla(): return js(s,'JSON.stringify([...document.querySelectorAll("main tr")]'+V+'.slice(1).map(r=>[...r.querySelectorAll("td")].map(c=>c.innerText.replace(/\\s+/g," ").slice(0,60))))')
for _i in range(3):
    abrir()
    if tabla()!='[]': break
if tabla()=='[]': sys.exit('ABORTO: no se abrió la tabla de idiomas; no toco nada')
print('antes:',tabla())
if '--nuevo' in sys.argv:
    clickxy(s,'[...document.querySelectorAll("main button")].filter(b=>b.textContent.replace(/\\s+/g," ").trim()=="Añadir idioma")'+V+'[0]')
else:
    clickxy(s,'[...document.querySelectorAll("main tr")]'+V+'.find(r=>r.innerText.trim().startsWith(%s)).querySelector("button")'%json.dumps(idi))
time.sleep(3.5)
if js(s,'!!'+C('tagline'))!=True: sys.exit('ABORTO: no es el formulario de idioma')
print('form:',js(s,'JSON.stringify([...document.querySelectorAll("input:not([type=hidden]),textarea,select")]'+V+'.map(b=>[b.name||b.id,b.tagName,String(b.tagName=="SELECT"?(b.selectedOptions[0]||{}).text:b.value).slice(0,30),b.checked]))'))
if '--nuevo' in sys.argv:
    print('idiomas:',js(s,'JSON.stringify([...'+C('language')+'.options||[]].map(o=>o.text).filter(t=>/spa|ingl|Engl/i.test(t)))'))
    js(s,'(()=>{const e=%s; const o=[...e.options].find(o=>o.text.trim().startsWith(%s)); e.value=o.value; e.dispatchEvent(new Event("change",{bubbles:true})); return o.text})()'%(C('language'),json.dumps(idi))); time.sleep(1.5)
def teclear(n,val):
    js(s,C(n)+'.scrollIntoView({block:"center"});1'); time.sleep(0.8); clickxy(s,C(n)); time.sleep(0.8)
    js(s,C(n)+'.select();1'); cdp('Input.insertText',{'text':val},s); time.sleep(1.2)
    return js(s,C(n)+'.value')==val
if js(s,C('name')+'.value')=='' : print('nombre:',teclear('name',{'146982366':'Velmek','147000900':'Tecnicode'}.get(cid,'Tecnicode company')))
print('lema:',teclear('tagline',lema),'| desc:',teclear('description',txt))
if '--defecto' in sys.argv:
    print('defecto:',js(s,'(()=>{const c=[...document.querySelectorAll("input[type=checkbox]")].find(c=>/default-language/.test(c.name+c.id)); if(!c.checked) c.click(); return c.checked})()')); time.sleep(1)
if '--seco' in sys.argv: sys.exit()
print('guardar:',clickxy(s,'[...document.querySelectorAll("button")]'+V+'.find(b=>/^(Guardar|Añadir)$/.test(b.textContent.replace(/\\s+/g," ").trim())&&!b.disabled)')); time.sleep(7)
print(js(s,'[...document.querySelectorAll("[role=alert],.artdeco-toast-item")].map(e=>e.textContent.replace(/\\s+/g," ").trim().slice(0,160)).filter(x=>x).join(" | ")'))
js(s,'(()=>{const b=[...document.querySelectorAll("button")].find(b=>/No, gracias/.test(b.textContent));if(b)b.click()})()'); time.sleep(2)
abrir(); print('después:',tabla())
