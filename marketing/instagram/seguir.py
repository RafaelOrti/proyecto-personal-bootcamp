import sys,time,json,random
from c import cdp, js
sid=open('sid_tec').read(); mx=int(sys.argv[1]); hechos=0
C=[('camarademadrid','C[aá]mara.*Madrid'),('camaravalencia_','C[aá]mara.*Val'),('camaravlc','C[aá]mara.*Val'),('camarabcn','Cambra|C[aá]mara de'),('camarademadrid','C[aá]mara.*Madrid'),('camaradeespana','C[aá]mara.*Espa'),('cepyme_','CEPYME'),('acelerapyme','Acelera ?pyme'),('redpuntoes','Red\\.es'),('incibe','INCIBE'),('enisa_es','ENISA'),('lanzadera_es','Lanzadera'),('marinadeempresas','Marina de Empresas'),('startupvalencia','Startup Valencia'),('valenciadigitalsummit','VDS|Valencia Digital Summit'),('southsummit','South Summit'),('4yfn_mwc','4YFN'),('awscloud','Amazon Web Services|AWS'),('microsoftes','Microsoft'),('googleespana','Google'),('emprendedores.es','Emprendedores'),('ametic_es','AMETIC'),('femeval','FEMEVAL'),('cev_cv','CEV'),('ivace_gva','IVACE'),('hosteleriadeespana','Hosteler[ií]a de Espa'),('conpymes','CONPYMES|Conpymes'),('ata_autonomos','ATA'),('distritodigitalcv','Distrito Digital'),('iti_instituto','ITI'),('edemescueladeempresarios','EDEM'),('wayra_es','Wayra'),('enisa','ENISA'),('icex_','ICEX'),('redemprendeverde','x^')]
import re
for u,pat in C:
    if hechos>=mx: break
    cdp('Page.navigate',{'url':f'https://www.instagram.com/{u}/'},sid); time.sleep(7+random.random()*3)
    if 'suspended' in str(js(sid,'location.href')) or 'challenge' in str(js(sid,'location.href')): print('AVISO DE INSTAGRAM, paro'); break
    h=str(js(sid,'(document.querySelector("header")||{innerText:""}).innerText.replace(/\\s+/g," ").slice(0,160)'))
    m=re.search(r'([\d.,]+)([KM]?) followers',h); seg=0
    if m: seg=float(m.group(1).replace(',',''))*({'K':1e3,'M':1e6}.get(m.group(2),1))
    if not h or not re.search(pat,h) or seg<1500: print(u,'DESCARTADA:',h[:80]); time.sleep(8); continue
    r=js(sid,'(()=>{const b=[...document.querySelectorAll("header button,header [role=button]")].find(b=>b.textContent.trim()=="Follow"); if(b){b.click();return "clic"} return "sin boton"})()')
    time.sleep(4)
    est=js(sid,'(()=>{const b=[...document.querySelectorAll("header button,header [role=button]")].find(b=>/^(Following|Requested)/.test(b.textContent.trim())); return b?b.textContent.trim().slice(0,12):"?"})()')
    print(u,'|',h[:60],'|',r,est,flush=True)
    if str(est).startswith(('Following','Requested')): hechos+=1; time.sleep(45+random.randint(0,40))
    elif r=='clic': print('el seguimiento no queda marcado, paro'); break
print('seguidas',hechos)
