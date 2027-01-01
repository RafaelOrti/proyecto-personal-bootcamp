# ayudante para el asistente de Google Business: g.py ver | g.py js "<expr>" | g.py escribir "<aria-label>" "<texto>" | g.py clic "<texto botón>" | g.py tecla Enter
import sys
from h import *
s=attach(open('/tmp/claude-1000/s/123626865658/scratchpad/gbp.txt').read()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
def ver():
    print(js(s,'location.href')[:110])
    print(js(s,'(()=>{const c=document.body.cloneNode(true);c.querySelectorAll("script,style,[aria-hidden=true]").forEach(e=>e.remove());return c.innerText.replace(/\\s+/g," ").slice(0,900)})()'))
    print(js(s,'JSON.stringify([...document.querySelectorAll("input,select,textarea")].filter(i=>i.offsetParent).map(i=>[i.type,i.getAttribute("aria-label")||i.name||i.id,i.value,i.checked]))'))
    print(js(s,'JSON.stringify([...document.querySelectorAll("button,[role=button],[role=option],[role=radio],[role=listbox] li")].filter(b=>b.offsetParent).map(b=>(b.innerText||b.getAttribute("aria-label")||"").replace(/\\s+/g," ").trim().slice(0,60)).filter(x=>x))'))
a=sys.argv[1]
if a=='js': print(js(s,sys.argv[2]))
if a=='escribir':
    ok=clickxy(s,'[...document.querySelectorAll("input,textarea")].filter(i=>i.offsetParent).find(i=>(i.getAttribute("aria-label")||"")==%s||("#"+i.id)==%s)'%(json.dumps(sys.argv[2]),json.dumps(sys.argv[2]))); time.sleep(.5)
    cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65},s); cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65},s)
    for ch in sys.argv[3]:
        cdp('Input.insertText',{'text':ch},s); time.sleep(.04)
    print('escribir',ok); time.sleep(2.5)
if a=='clic':
    print('clic',clickxy(s,'[...document.querySelectorAll("button,[role=button],[role=option],[role=radio],[role=listbox] li,label")].filter(b=>b.offsetParent).find(b=>(b.innerText||b.getAttribute("aria-label")||"").replace(/\\s+/g," ").trim()==%s)'%json.dumps(sys.argv[2]))); time.sleep(4)
if a=='tecla':
    k=sys.argv[2]; vk={'Enter':13,'ArrowDown':40,'Tab':9,'Escape':27}[k]
    cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':k,'code':k,'windowsVirtualKeyCode':vk,**({'text':'\r'} if k=='Enter' else {})},s); cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':k,'code':k,'windowsVirtualKeyCode':vk},s); time.sleep(3)
ver()
