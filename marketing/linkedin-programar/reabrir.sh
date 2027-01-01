#!/bin/bash
# cierra y reabre minimizada la ventana del Profile 8 y actualiza tab.txt y ctx.txt
cd /home/rafa/empresa/marketing/linkedin-programar
timeout 30 python3 - <<'P'
from h import *
ctx=open('ctx.txt').read().strip()
for t in cdp('Target.getTargets')['result']['targetInfos']:
    if t['type']=='page' and t['browserContextId']==ctx: cdp('Target.closeTarget',{'targetId':t['targetId']})
P
sleep 3; (nohup google-chrome --profile-directory="Profile 8" --start-minimized "https://www.linkedin.com/company/146982366/admin/dashboard/" >/dev/null 2>&1 &)
sleep 3; for i in 1 2 3 4 5; do for w in $(xdotool search --name "administrador de la página" 2>/dev/null); do xdotool windowminimize $w 2>/dev/null; done; sleep 1; done; sleep 4
timeout 60 python3 - <<'P'
from h import *
t=[x for x in cdp('Target.getTargets')['result']['targetInfos'] if x['type']=='page' and 'company/146982366/admin' in x['url']]
open('tab.txt','w').write(t[-1]['targetId']); open('ctx.txt','w').write(t[-1]['browserContextId']); print('reabierto')
P
