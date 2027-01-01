# añade a «Rafael Carrió» (titular «Cofundador y CEO en Tecnicode y Velmek») como superadministrador: admin.py <cid>...
import sys
from h import *
s=attach(open('tab-mia.txt').read().strip()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
T='JSON.stringify([...document.querySelectorAll("main tr")].slice(1).map(r=>r.innerText.replace(/\\s+/g," ").slice(0,70)))'
for c in sys.argv[1:]:
    dbtn(s,'Descartar'); time.sleep(2)
    nav(s,f'https://www.linkedin.com/company/{c}/admin/settings/manage-admins/',10); cdp('Page.handleJavaScriptDialog',{'accept':False},s)
    if 'Cofundador y CEO en Tecnicode y Velmek' in js(s,T): print(c,'ya estaba'); continue
    clickxy(s,'[...document.querySelectorAll("main button")].find(b=>b.textContent.trim()=="Añadir administrador")'); time.sleep(4)
    for n in range(4):
        clickxy(s,'document.getElementById("org-add-admin-modal-add-admin-typeahead-input")'); time.sleep(.5)
        for t in ('keyDown','keyUp'): cdp('Input.dispatchKeyEvent',{'type':t,'key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65},s)
        cdp('Input.insertText',{'text':'Rafael Carrió Tecnicode'},s); time.sleep(7)
        if js(s,'document.querySelectorAll("[role=option]").length')>0: break
    O='[...document.querySelectorAll("[role=option]")].filter(o=>/^Rafael Carrió 3er/.test(o.innerText.replace(/\\s+/g," ").trim())&&/Cofundador y CEO en Tecnicode y Velmek/.test(o.innerText))'
    if js(s,O+'.length')!=1: print(c,'ABORTO: opción no única',js(s,O+'.length')); continue
    clickxy(s,O+'[0]'); time.sleep(2.5)
    est=js(s,'JSON.stringify([document.querySelector("[role=dialog]").innerText.replace(/\\s+/g," ").slice(0,160),document.getElementById("assign-role-radio-button-SUPER_ADMINISTRATOR").checked])')
    print(c,'elegido:',est)
    if 'Cofundador y CEO' not in est or 'true' not in est: print(c,'ABORTO'); continue
    print(c,'guardar:',dbtn(s,'Guardar')); time.sleep(6)
    print(c,'diálogo tras guardar:',js(s,'[...document.querySelectorAll("[role=dialog],[role=alertdialog]")].map(d=>d.innerText.replace(/\\s+/g," ").slice(0,200)).join(" ## ")'))
    nav(s,f'https://www.linkedin.com/company/{c}/admin/settings/manage-admins/',10)
    print(c,'tabla:',js(s,T))
