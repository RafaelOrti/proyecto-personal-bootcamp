from c import cdp, js
import time,sys
name,img=sys.argv[1:3]; sid=open('sid_'+name).read()
cdp('Page.navigate',{'url':'https://www.instagram.com/accounts/edit/'},sid); time.sleep(8)
oid=cdp('Runtime.evaluate',{'expression':'document.querySelectorAll("main input[type=file]")[0]'},sid)['result']['result']['objectId']
cdp('DOM.setFileInputFiles',{'files':[img],'objectId':oid},sid); time.sleep(8)
print(name, js(sid,'[...document.querySelectorAll("[role=dialog],[role=alert],[aria-live]")].map(d=>d.innerText.replace(/\\s+/g," ").slice(0,120)).join(" || ")'))
