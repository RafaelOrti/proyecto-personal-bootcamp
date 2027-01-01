import sys
from li import *
M=['','Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']
def sugerencia(s,exacto):
    return clickxy(s,'[...document.querySelectorAll("[role=option],[role=listbox] li")].filter(e=>e.offsetParent!==null).find(e=>{const t=e.textContent.replace(/\\s+/g," ").trim();return t==%s||t.startsWith(%s+" ")||t.startsWith(%s)})'%(json.dumps(exacto),json.dumps(exacto),json.dumps(exacto)))
def cerrar_lista(s):
    cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'Escape','code':'Escape','windowsVirtualKeyCode':27},s); cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'Escape','code':'Escape','windowsVirtualKeyCode':27},s); time.sleep(.5)
def puesto(s,B,p,seco=False):
    nav(s,B+'/edit/forms/position/new/',9); time.sleep(2)
    # no avisar a la red
    js(s,'(()=>{const c=document.querySelectorAll("input[type=checkbox]")[0];if(c&&c.checked)c.click()})()'); time.sleep(.5)
    tipear(s,'Ejemplo: Jefe de producto',p['titulo'],espera=2); cerrar_lista(s)
    tipear(s,'Ejemplo: Microsoft',p['empresa'],espera=3)
    print(' empresa enlazada:',sugerencia(s,p['empresa'])) ; time.sleep(1); cerrar_lista(s)
    if p.get('lugar'):
        tipear(s,'Ciudad o región',p['lugar'],espera=3); print(' lugar:',sugerencia(s,p['lugar'].split(',')[0])); time.sleep(1); cerrar_lista(s)
    if p.get('modo'): print(' modo',elegir(s,'Tipo de ubicación',p['modo']))
    print(' tipo',elegir(s,'Tipo de empleo',p['tipo']))
    if p.get('fin'):
        js(s,'(()=>{const c=document.querySelectorAll("input[type=checkbox]")[1];if(c&&c.checked)c.click()})()'); time.sleep(1.5)
    print(' inicio',elegir(s,'Mes de inicio',M[p['ini'][0]]),elegir(s,'Año de inicio',str(p['ini'][1])))
    if p.get('fin'): print(' fin',elegir(s,'Mes de finalización',M[p['fin'][0]]),elegir(s,'Año de finalización',str(p['fin'][1])))
    if p.get('desc'):
        ed=js(s,'JSON.stringify([...document.querySelectorAll("[contenteditable=true],textarea")].map(e=>e.getAttribute("aria-label")||(e.labels&&e.labels[0]||{}).textContent))'); print(' editores',ed)
        clickxy(s,'[...document.querySelectorAll("[contenteditable=true]")].find(e=>/Descrip/.test(e.getAttribute("aria-label")||""))||[...document.querySelectorAll("[contenteditable=true]")].slice(-1)[0]'); time.sleep(.5)
        L=p['desc'].split('\n')
        for n,l in enumerate(L):
            cdp('Input.insertText',{'text':l},s)
            if n<len(L)-1:
                cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'Enter','code':'Enter','windowsVirtualKeyCode':13,'text':'\r'},s); cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'Enter','code':'Enter','windowsVirtualKeyCode':13},s)
            time.sleep(.08)
    time.sleep(1); print(' campos',campos(s)); print(' texto editores',js(s,'JSON.stringify([...document.querySelectorAll("[contenteditable=true]")].map(e=>[e.getAttribute("aria-label"),e.textContent.length]))'))
    if seco: return
    print(' guardar',boton(s,'Guardar')); time.sleep(7); print(' ->',js(s,'location.href')[-60:],'|',errores(s)[:200])
    # diálogos de «añadir aptitudes» o similares: cerrarlos
