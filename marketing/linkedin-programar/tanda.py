# programa una tanda: tanda.py <marca> <fichero> <idx_inicio> <idx_fin_excl> <DD/MM/AAAA del idx 0> <HH:MM>
import subprocess,datetime,sys
m,f,a,b,d0,h=sys.argv[1:7]; d0=datetime.datetime.strptime(d0,'%d/%m/%Y').date()
for i in range(int(a),int(b)):
    fe=(d0+datetime.timedelta(days=i)).strftime('%d/%m/%Y')
    for intento in (1,2,3):
        try:
            r=subprocess.run(['python3','pub.py',m,str(i),'--fich',f,'--prog',fe,h],capture_output=True,text=True,timeout=400); out=r.stdout+r.stderr
        except subprocess.TimeoutExpired: out='TIMEOUT'
        print(i,fe,out.strip().split('\n')[-1][:150],flush=True)
        if ' PROGRAMADO ' in out and 'NO PROGRAMADO' not in out: break
        pass
    else:
        print('PARO en',i,flush=True); break
