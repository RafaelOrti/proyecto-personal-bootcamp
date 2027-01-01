# copia la cola programada de «Tecnicode company» en la página «Tecnicode» (147000900): sync2.py <ini> <fin>
import json,subprocess,sys,re
M=json.load(open('/tmp/claude-1000/s/123626865658/scratchpad/mapa.json'))
MES={'dic':(12,2026),'ene':(1,2027),'feb':(2,2027),'mar':(3,2027)}
a,b=int(sys.argv[1]),int(sys.argv[2])
import os; env=dict(os.environ,TAB='tab-mia.txt')
for n in range(a,min(b,len(M))):
    d,f,i,_=M[n]; f=f.replace('-con-enfoque-local','')
    g=re.search(r'(\d+) (\w+)\.',d); mm,yy=MES[g.group(2)]; fe='%02d/%02d/%d'%(int(g.group(1)),mm,yy)
    for intento in (1,2,3):
        try:
            r=subprocess.run(['python3','pub.py','tecnicode2',str(i),'--fich',f,'--prog',fe,'10:00'],capture_output=True,text=True,timeout=400,env=env); out=r.stdout+r.stderr
        except subprocess.TimeoutExpired: out='TIMEOUT'
        print(n,fe,f,i,out.strip().split('\n')[-1][:160],flush=True)
        if ' PROGRAMADO ' in out and 'NO PROGRAMADO' not in out: break
    else:
        print('PARO en',n,flush=True); break
