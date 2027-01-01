import csv,re,sys
from urllib.parse import urlparse
D='/home/rafa/empresa/marketing/prospeccion-ia/velmek/'
import glob
C='/home/rafa/empresa/marketing/campanas/'
ex=set()
for f in [C+'bajas.txt']+glob.glob(C+'c/*/enviados.log')+glob.glob(C+'c/*/lista.csv'):
    ex|=set(re.findall(r'[\w.+%-]+@([\w.-]+\.[a-z]{2,})',open(f,errors='ignore').read().lower()))
print('dominios excluidos cargados:',len(ex))
# dominios de correo distintos de la web, publicados en la propia web de la empresa
JUST={'canamashnos.com':'canamas.com','uvasdocefresh.com':'uvasdoce.com','accazorla.com':'aceitunascazorla.com','cherubino.es':'valsangiacomo.es','hidroten.es':'hidroten.com'}
rows=list(csv.DictReader(open(D+'lista.csv',encoding='utf-8'))); ok=True
def bad(m):
    global ok; ok=False; print('FALLO:',m)
if len(rows)!=25: bad(f'{len(rows)} filas')
seen=set()
for r in rows:
    e=r['email']; 
    if not re.fullmatch(r'[a-z0-9._+-]+@[a-z0-9-]+(\.[a-z0-9-]+)+',e): bad('formato '+e)
    d=e.split('@')[1]; w=urlparse(r['web']).netloc.replace('www.','')
    if d!=w and JUST.get(d)!=w: bad(f'dominio {d} vs {w}')
    if d in ex or w in ex: bad('excluido '+d)
    if d in seen or r['empresa'] in seen: bad('duplicado '+d)
    seen|={d,r['empresa']}
    if any(not v.strip() for v in r.values()): bad('campo vacío '+r['empresa'])
t=open(D+'borradores.md',encoding='utf-8').read()
for x in ['[','€','Codeintime','Tecnicode','!','¡']:
    if x in t: bad('aparece '+x)
secs=re.split(r'^## ',t,flags=re.M)[1:]
if len(secs)!=25: bad(f'{len(secs)} borradores')
bodies=[]
for s,r in zip(secs,rows):
    name=s.split('\n')[0]
    if name!=r['empresa']: bad('orden/nombre '+name)
    if f"Para: {r['email']}" not in s: bad('Para '+name)
    m=re.search(r'Asunto: ([^\n]+)\n\n(.*)',s,re.S); asunto,body=m.group(1),m.group(2).strip()
    n=len([w for w in body.split() if re.search(r'\w',w)])
    if not 90<=n<=130: bad(f'{name}: {n} palabras')
    if 'asistente de inteligencia artificial' not in body: bad('sin presentación '+name)
    if 'respóndame con "baja" y no volverá a recibir nada.' not in body: bad('sin baja '+name)
    if not body.endswith('Asistente de IA del equipo de Velmek · velmek.com'): bad('firma '+name)
    if '20 minutos' not in body or 'sin coste' not in body: bad('petición '+name)
    if re.search(r'https?://|www\.',body) or body.count('.com')!=1: bad('enlaces '+name)
    if re.search(r'\b[A-ZÁÉÍÓÚÑ]{5,}\b',asunto) or len(asunto)>70: bad('asunto '+asunto)
    if re.search(r'\b(lunes|martes|miércoles|jueves|viernes)\b|\d{1,2}:\d{2}',body): bad('fecha/hora '+name)
    bodies.append(body); print(f'{n:4d}  {name} | {asunto}')
if len(set(b.split('\n\n')[2] for b in bodies))!=25: bad('ganchos repetidos')
if len({r['fuente_gancho'] for r in rows})!=25: bad('fuente gancho repetida')
print('TODO CORRECTO' if ok else 'HAY FALLOS')
