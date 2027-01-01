import json,time,sys
from c import cdp, js
def tab(url='about:blank'):
    t=cdp('Target.createTarget',{'url':url,'background':True})['result']['targetId']
    s=cdp('Target.attachToTarget',{'targetId':t,'flatten':True})['result']['sessionId']
    cdp('Page.enable',None,s); cdp('Runtime.enable',None,s)
    return t,s
def attach(t):
    return cdp('Target.attachToTarget',{'targetId':t,'flatten':True})['result']['sessionId']
def nav(s,url,wait=6):
    cdp('Page.navigate',{'url':url},s); time.sleep(wait)
def text(s,n=4000):
    return js(s,"document.body.innerText||document.body.textContent")[:n] if True else ''
def close(t): cdp('Target.closeTarget',{'targetId':t})
def rd(s,n=1500):
    return js(s,"location.href+' || '+document.title+' || '+(function(){var m=document.querySelector('main')||document.body;if(!m)return 'SIN BODY';var c=m.cloneNode(true);c.querySelectorAll('script,style,code,noscript').forEach(e=>e.remove());return c.textContent.replace(/\\s+/g,' ').slice(0,%d)})()"%n)
def clickxy(s,expr):
    r=js(s,'(()=>{const e=%s;if(!e)return null;e.scrollIntoView({block:"center"});const b=e.getBoundingClientRect();return JSON.stringify([b.x+b.width/2,b.y+b.height/2])})()'%expr)
    if not r or isinstance(r,dict): return False
    x,y=json.loads(r)
    for t in ('mouseMoved','mousePressed','mouseReleased'):
        cdp('Input.dispatchMouseEvent',{'type':t,'x':x,'y':y,'button':'left','buttons':1 if t=='mousePressed' else 0,'clickCount':1},s)
    return True
def dbtn(s,lbl):
    return js(s,'(()=>{const b=[...document.querySelectorAll("[role=dialog] button")].find(b=>(b.getAttribute("aria-label")||b.textContent).replace(/\\s+/g," ").trim()==%s&&!b.disabled); if(b){b.click();return true} return false})()'%json.dumps(lbl))
def dump(s,n=2500):
    return js(s,'JSON.stringify({url:location.href,txt:[...document.querySelectorAll("[role=dialog]")].map(d=>{const c=d.cloneNode(true);c.querySelectorAll("option").forEach(o=>o.remove());return c.textContent.replace(/\\s+/g," ").slice(0,%d)}), inputs:[...document.querySelectorAll("[role=dialog] input,[role=dialog] select,[role=dialog] textarea")].map(i=>[i.tagName,i.type,i.id.slice(0,60),(i.value||"").slice(0,60),i.getAttribute("aria-label")||"",i.placeholder||"",i.maxLength,i.checked]), bot:[...document.querySelectorAll("[role=dialog] button")].map(b=>(b.getAttribute("aria-label")||b.textContent).replace(/\\s+/g," ").trim()+(b.disabled?"(off)":""))})'%n)
