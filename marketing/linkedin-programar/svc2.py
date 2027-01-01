import sys
exec(open('svc.py').read().split("s=attach(")[0])
s=attach(open('tab.txt').read()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
if sys.argv[2]=='rellenar':
    print('Hecho',dbtn(s,'Hecho')); time.sleep(4)
    js(s,'(()=>{const t=document.querySelector("[role=dialog] textarea");t.focus();t.select();return 1})()')
    cdp('Input.insertText',{'text':DESC},s); time.sleep(1)
    print('remoto',clickxy(s,'(()=>{const c=document.querySelector("[role=dialog] input[type=checkbox]");return c.checked?null:(document.querySelector("label[for=\\""+c.id+"\\"]")||c)})()')); time.sleep(1)
    print('precio',clickxy(s,'(()=>{const r=[...document.querySelectorAll("[role=dialog] input[type=radio]")].find(r=>r.value=="1");return r.checked?null:(document.querySelector("label[for=\\""+r.id+"\\"]")||r)})()')); time.sleep(1.5)
    print(js(s,'JSON.stringify({desc:document.querySelector("[role=dialog] textarea").value.length, chk:document.querySelector("[role=dialog] input[type=checkbox]").checked, radios:[...document.querySelectorAll("[role=dialog] input[type=radio]")].map(r=>[r.value,r.checked,(document.querySelector("label[for=\\""+r.id+"\\"]")||{}).textContent]), txt:document.querySelector("[role=dialog]").textContent.replace(/\\s+/g," ").slice(0,700), err:[...document.querySelectorAll("[role=dialog] [role=alert],[role=dialog] .artdeco-inline-feedback--error")].map(e=>e.textContent.trim())})'))
if sys.argv[2]=='publicar':
    print(dbtn(s,'Publicar'))
    for _ in range(30):
        time.sleep(1)
        u=js(s,'location.href')
        if 'onboarding' not in u: break
    time.sleep(4); print(u); print(dump(s,500)); print(rd(s,500))
