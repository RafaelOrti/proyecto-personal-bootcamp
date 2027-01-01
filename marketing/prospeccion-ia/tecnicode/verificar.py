import csv,re,sys
from urllib.parse import urlparse
D="/home/rafa/empresa/marketing/prospeccion-ia/tecnicode/"
import glob
C="/home/rafa/empresa/marketing/campanas/"
excl=set()
for f in [C+"bajas.txt"]+glob.glob(C+"c/*/enviados.log")+glob.glob(C+"c/*/lista.csv"):
    for e in re.findall(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[a-z]{2,})",open(f,encoding="utf-8",errors="ignore").read()): excl.add(e.lower())
print("dominios excluidos cargados:",len(excl))
rows=list(csv.DictReader(open(D+"lista.csv",encoding="utf-8")))
err=[]
if len(rows)!=25: err.append(f"filas={len(rows)}")
from collections import Counter
g=Counter(r["grupo"] for r in rows)
if any(g[str(i)]!=5 for i in range(1,6)): err.append(f"grupos {g}")
JUST={}  # dominios de correo distintos de la web, justificados
seen=set()
for r in rows:
    e=r["email"]
    if not re.fullmatch(r"[a-z0-9._-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}",e): err.append("formato "+e)
    d=e.split("@")[1]; wd=urlparse(r["web"]).netloc.replace("www.","")
    if d!=wd and e not in JUST: err.append(f"dominio {e} vs {wd}")
    if d in excl: err.append("excluido "+d)
    if d in seen: err.append("duplicado "+d)
    seen.add(d)
    for k,v in r.items():
        if not v.strip(): err.append(f"vacio {k} {r['empresa']}")
md=open(D+"borradores.md",encoding="utf-8").read()
for bad in ["[","€","Codeintime","Velmek","!","¡"]:
    if bad.lower() in md.lower(): err.append("prohibido "+bad)
secs=re.split(r"^## ",md,flags=re.M)[1:]
if len(secs)!=25: err.append(f"borradores={len(secs)}")
names=[r["empresa"] for r in rows]
for s in secs:
    name,rest=s.split("\n",1)
    if name not in names: err.append("nombre "+name)
    m=re.search(r"Para: (\S+)\nAsunto: ([^\n]+)\n\n(.*)",rest,flags=re.S)
    if not m: err.append("estructura "+name); continue
    to,asu,body=m.groups(); body=body.strip()
    if to!=rows[names.index(name)]["email"]: err.append("para "+name)
    n=len(body.split())
    if not 90<=n<=130: err.append(f"palabras {name}={n}")
    if "asistente de inteligencia artificial" not in body: err.append("presentacion "+name)
    if 'respóndame con "baja" y no volverá a recibir nada.' not in body: err.append("baja "+name)
    if not body.endswith("Asistente de IA del equipo de Tecnicode · tecnicode.com"): err.append("firma "+name)
    if "videollamada de 20 minutos" not in body or "sin compromiso" not in body: err.append("peticion "+name)
    if re.search(r"https?://|www\.",body) or len(re.findall(r"\b[\w-]+\.(com|es|org|net)\b",body))!=1: err.append("enlaces "+name)
    if re.search(r"\b(tú|tu|tus|te|ti|contigo)\b",body): err.append("tuteo "+name)
    if re.search(r"[A-ZÁÉÍÓÚÑ]{5,}",asu) or len(asu.split())>9: err.append("asunto "+name)
    if re.search(r"\b(lunes|martes|miércoles|jueves|viernes)\b|\d{1,2}:\d{2}",body): err.append("fecha "+name)
    print(f"{n:4d}  {name}")
print("ERRORES:",err if err else "ninguno")
