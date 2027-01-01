import sqlite3,re,json,time,random,html,os,urllib.request,urllib.parse
from h import *
c=sqlite3.connect('file:/home/rafa/.local/share/whatsapp-mcp-go/whatsapp-bridge/store/messages.db?mode=ro',uri=True)
ms=c.execute("select timestamp,content from messages where chat_jid='34634629900-1530817405@g.us' order by timestamp").fetchall()
ig={}; yt={}
for t,x in ms:
    for u in re.findall(r'https?://\S+',x or ''):
        m=re.search(r'instagram\.com/(reel|p)/([\w-]+)',u)
        if m: ig.setdefault(m.group(2),(t[:10],m.group(1)))
        m=re.search(r'(?:youtu\.be/|v=|shorts/)([\w-]{11})',u)
        if m: yt.setdefault(m.group(1),t[:10])
OUT='ig.jsonl'; done={json.loads(l)['code'] for l in open(OUT)} if os.path.exists(OUT) else set()
f=open(OUT,'a')
if 'yt' not in done:
    for v,t in yt.items():
        try: d=json.load(urllib.request.urlopen('https://www.youtube.com/oembed?format=json&url='+urllib.parse.quote('https://www.youtube.com/watch?v='+v),timeout=15)); f.write(json.dumps({'code':'yt:'+v,'fecha':t,'titulo':d.get('title'),'autor':d.get('author_name')},ensure_ascii=False)+'\n')
        except Exception as e: f.write(json.dumps({'code':'yt:'+v,'fecha':t,'err':str(e)})+'\n')
    f.write(json.dumps({'code':'yt'})+'\n'); f.flush()
s=attach(open('igtab.txt').read()); malos=0
for code,(t,k) in ig.items():
    if code in done: continue
    r=js(s,'''(async()=>{try{const r=await fetch("/%s/%s/",{credentials:"include"});const t=await r.text();const od=t.match(/<meta property="og:description" content="([^"]*)"/);const ot=t.match(/<meta property="og:title" content="([^"]*)"/);return JSON.stringify({st:r.status,od:od&&od[1],ot:ot&&ot[1]})}catch(e){return JSON.stringify({st:0,od:String(e)})}})()'''%(k,code))
    try: d=json.loads(r)
    except Exception: d={'st':-1,'od':str(r)[:200]}
    f.write(json.dumps({'code':code,'fecha':t,'st':d['st'],'txt':html.unescape(d.get('od') or d.get('ot') or '')},ensure_ascii=False)+'\n'); f.flush()
    if d['st']!=200 or not d.get('od'):
        malos+=1
        if d['st'] in (429,401,403) or malos>=6: print('PARO por respuestas raras',d['st'],flush=True); break
    else: malos=0
    time.sleep(random.uniform(7,11))
print('fin',len(ig),len(yt),flush=True)
