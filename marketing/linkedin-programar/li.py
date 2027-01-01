# ayudantes para formularios del perfil personal de LinkedIn
from h import *
def ses():
    s=attach(open('dst.txt').read()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s); return s
LAB='(i.labels&&i.labels[0]?i.labels[0].textContent.replace(/\\s+/g," ").trim():i.getAttribute("aria-label")||i.placeholder||"")'
def campos(s):
    return json.loads(js(s,'JSON.stringify([...document.querySelectorAll("input,textarea,select")].filter(i=>i.type!="hidden"&&i.type!="radio"&&!/Buscar|Seleccionar idioma/.test(%s)).map(i=>[i.tagName,i.type,%s.slice(0,45),i.tagName=="SELECT"?(i.selectedOptions[0]||{}).textContent.trim():(i.type=="checkbox"?i.checked:(i.value||"").slice(0,60))]))'%(LAB,LAB)))
def fijar(s,lab,val,n=0):
    return js(s,'(()=>{const i=[...document.querySelectorAll("input,textarea")].filter(i=>%s.startsWith(%s))[%d];if(!i)return "NO";i.scrollIntoView({block:"center"});i.focus();const P=i.tagName=="TEXTAREA"?HTMLTextAreaElement:HTMLInputElement;Object.getOwnPropertyDescriptor(P.prototype,"value").set.call(i,%s);i.dispatchEvent(new Event("input",{bubbles:true}));i.dispatchEvent(new Event("change",{bubbles:true}));return i.value.length})()'%(LAB,json.dumps(lab),n,json.dumps(val)))
def elegir(s,lab,txt,n=0):
    return js(s,'(()=>{const i=[...document.querySelectorAll("select")].filter(i=>%s.startsWith(%s))[%d];if(!i)return "NO";const o=[...i.options].find(o=>o.textContent.trim()==%s);if(!o)return "SIN OPCION "+[...i.options].map(o=>o.textContent.trim()).slice(0,14).join("|");i.value=o.value;i.dispatchEvent(new Event("change",{bubbles:true}));return o.textContent.trim()})()'%(LAB,json.dumps(lab),n,json.dumps(txt)))
def tipear(s,lab,txt,n=0,espera=2.5):
    # escribe con teclado real y elige la primera sugerencia si la hay
    ok=clickxy(s,'[...document.querySelectorAll("input,textarea")].filter(i=>%s.startsWith(%s))[%d]'%(LAB,json.dumps(lab),n)); time.sleep(.4)
    cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65},s); cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65},s)
    cdp('Input.insertText',{'text':txt},s); time.sleep(espera); return ok
def boton(s,txt):
    return js(s,'(()=>{const b=[...document.querySelectorAll("button")].filter(b=>b.offsetParent!==null||true).find(b=>(b.textContent||"").replace(/\\s+/g," ").trim()==%s&&!b.disabled);if(b){b.click();return true}return false})()'%json.dumps(txt))
def errores(s):
    return js(s,'[...document.querySelectorAll("[role=alert],[class*=error],[aria-invalid=true]")].map(e=>(e.textContent||e.getAttribute("aria-label")||"").replace(/\\s+/g," ").trim().slice(0,90)).filter(x=>x).slice(0,6).join(" | ")')
