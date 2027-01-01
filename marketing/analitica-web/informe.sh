#!/usr/bin/env bash
# Informe de la analitica de codeintime.com.
#
#   ./informe.sh            ultimos 7 dias, sin las visitas de Rafa
#   ./informe.sh 30         ultimos 30 dias
#   ./informe.sh --todo     incluye tambien las visitas propias
#   ./informe.sh --anuncios solo las visitas que llegaron desde Google Ads
set -e
DIAS=7; TODO=0; SOLO_ANUNCIOS=0
for a in "$@"; do
  case "$a" in
    --todo) TODO=1 ;;
    --anuncios) SOLO_ANUNCIOS=1 ;;
    *[0-9]*) DIAS=$a ;;
  esac
done
DESDE=$(( $(date +%s) - DIAS*86400 ))
aws logs filter-log-events --region eu-west-1 \
  --log-group-name /aws/lambda/codeintime-web-analitica \
  --start-time "${DESDE}000" --filter-pattern '"EVENTO"' \
  --query 'events[].message' --output text 2>/dev/null \
  | tr '\t' '\n' | sed 's/^EVENTO //' | grep '^{' > /tmp/eventos.jsonl || true

python3 - "$DIAS" "$TODO" "$SOLO_ANUNCIOS" <<'PY'
import json, sys, collections, statistics

dias, todo, solo_anuncios = sys.argv[1], sys.argv[2] == "1", sys.argv[3] == "1"
try:
    bruto = [json.loads(l) for l in open('/tmp/eventos.jsonl') if l.strip()]
except FileNotFoundError:
    bruto = []

internos = sum(1 for e in bruto if e.get('interno'))
ev = bruto if todo else [e for e in bruto if not e.get('interno')]

ses = collections.defaultdict(list)
for e in ev:
    ses[e.get('sid', '?')].append(e)
if solo_anuncios:
    ses = {s: l for s, l in ses.items() if any(e.get('gclid') for e in l)}
    ev = [e for l in ses.values() for e in l]

print(f"╔══ ANALITICA codeintime.com · ULTIMOS {dias} DIAS " + ("· SOLO ANUNCIOS " if solo_anuncios else "") + "══")
if internos and not todo:
    print(f"║  ({internos} eventos propios descartados; --todo para verlos)")
print("╚" + "═" * 50 + "\n")

if not ses:
    print("Todavia no hay visitas que analizar.")
    raise SystemExit

tot = len(ses)
anun = sum(1 for l in ses.values() if any(e.get('gclid') for e in l))

def vals(nombre):
    """Valores numericos de un evento."""
    out = []
    for e in ev:
        if e.get('ev') == nombre:
            try: out.append(float(str(e.get('valor', '')).replace(',', '.')))
            except ValueError: pass
    return out

def mediana(v): return statistics.median(v) if v else None
def sesiones_con(clave): return sum(1 for l in ses.values() if any(e['ev'] == clave for e in l))

# ─────────────────────────────── RESUMEN ────────────────────────────────
print("RESUMEN")
print(f"  Visitas                {tot}")
print(f"  Desde un anuncio       {anun}  ({100*anun/tot:.0f} %)")
t = sorted(int(x) for x in vals('salida'))
if t: print(f"  Tiempo en pagina       mediana {t[len(t)//2]} s")
reb = sesiones_con('rebote')
print(f"  Se van sin tocar nada  {reb}  ({100*reb/tot:.0f} %)" + ("   <-- MALO si pasa del 50 %" if tot and reb/tot > .5 else ""))
sm = vals('scroll_max')
if sm: print(f"  Bajan de media hasta   {statistics.mean(sm):.0f} % de la pagina")

# ──────────────────────── VELOCIDAD (usuarios reales) ────────────────────
print("\nVELOCIDAD REAL (lo que mide Google para posicionar)")
UMBRAL = {
    'lcp':  (2500, 4000, 'ms', 'Tarda en verse lo principal'),
    'inp':  (200,  500,  'ms', 'Tarda en responder a un clic'),
    'cls':  (0.1,  0.25, '',   'Se mueve el contenido al cargar'),
    'ttfb': (800,  1800, 'ms', 'Tarda el servidor en contestar'),
}
hay_velocidad = False
for k, (bien, regular, ud, desc) in UMBRAL.items():
    v = vals(k)
    if not v: continue
    hay_velocidad = True
    m = mediana(v)
    estado = "BIEN" if m <= bien else ("MEJORABLE" if m <= regular else "MAL")
    valor = f"{m:.3f}" if k == 'cls' else f"{m:.0f} {ud}"
    print(f"  {desc:34} {valor:>10}   {estado}   (n={len(v)})")
if not hay_velocidad:
    print("  (sin datos aun: hacen falta visitas reales)")

# ───────────────────────────── QUE VEN ──────────────────────────────────
ORDEN = ['portada','ley-aviso','captura','que-hace','como-funciona','ley-detalle','para-quien','precio','formulario','otras-soluciones']
secs = collections.Counter(e.get('valor','') for e in ev if e['ev'] == 'seccion_vista')
if secs:
    print("\nHASTA DONDE LLEGAN (por secciones)")
    for s in ORDEN:
        if s in secs:
            n = secs[s]; pct = 100*n/tot
            print(f"  {s:18} {n:>4}  {pct:>3.0f} % {'█' * round(pct/5)}")

ab = collections.Counter(e.get('valor','') for e in ev if e['ev'] == 'abandono')
if ab:
    print("\nDONDE SE PARAN (ultima seccion antes de irse)")
    for s, n in ab.most_common(8):
        aviso = "   <-- revisar esta seccion" if n / tot > .3 else ""
        print(f"  {n:>4}  ({100*n/tot:>3.0f} %)  {s}{aviso}")

porsec = collections.defaultdict(list)
for e in ev:
    if e['ev'] == 'seccion_tiempo' and ':' in str(e.get('valor','')):
        n, sg = e['valor'].rsplit(':', 1)
        if sg.isdigit(): porsec[n].append(int(sg))
if porsec:
    print("\nSEGUNDOS EN CADA SECCION (mediana de quien se queda)")
    for s in ORDEN:
        if s in porsec:
            v = sorted(porsec[s])
            print(f"  {s:18} {v[len(v)//2]:>4} s   (n={len(v)})")

# ──────────────────────────── FRUSTRACION ───────────────────────────────
rabia = collections.Counter(e.get('valor','') for e in ev if e['ev'] == 'rabia')
muertos = collections.Counter(e.get('valor','') for e in ev if e['ev'] == 'clic_muerto')
errores = collections.Counter(e.get('valor','') for e in ev if e['ev'] == 'error_js')
if rabia or muertos or errores:
    print("\nSEÑALES DE FRUSTRACION")
    if errores:
        print("  ERRORES DE JAVASCRIPT (pueden romper el formulario):")
        for v, n in errores.most_common(5): print(f"    {n:>3}x  {v}")
    if rabia:
        print("  Clics repetidos (algo parece pulsable y no responde):")
        for v, n in rabia.most_common(5): print(f"    {n:>3}x  {v}")
    if muertos:
        print("  Clics en cosas no pulsables (quiza deberian serlo):")
        for v, n in muertos.most_common(5): print(f"    {n:>3}x  {v}")
else:
    print("\nSEÑALES DE FRUSTRACION: ninguna")

# ────────────────────────────── EMBUDO ──────────────────────────────────
print("\nEMBUDO")
pasos = [('Entran','pagina_vista'), ('Ven el formulario','form_visto'), ('Escriben en el','form_empezado')]
previo = None
for nombre, clave in pasos:
    n = sesiones_con(clave)
    caida = f"   (-{100*(previo-n)/previo:.0f} %)" if previo and previo > n else ""
    print(f"  {nombre:20} {n:>4}  ({100*n/tot:>3.0f} %){caida}")
    previo = n or previo

# ────────────────────────── DE DONDE Y CON QUE ──────────────────────────
print("\nDE DONDE VIENEN")
for r, n in collections.Counter((e.get('ref') or '(directo o anuncio)')[:52] for e in ev if e['ev'] == 'pagina_vista').most_common(6):
    print(f"  {n:>4}  {r}")

print("\nPAGINAS")
for r, n in collections.Counter(e.get('ruta','') for e in ev if e['ev'] == 'pagina_vista').most_common(8):
    print(f"  {n:>4}  {r}")

pv = [e for e in ev if e['ev'] == 'pagina_vista']
if pv:
    mov = sum(1 for e in pv if e.get('movil') == '1')
    print(f"\nDISPOSITIVO: {100*mov/len(pv):.0f} % movil")
    redes = collections.Counter(e.get('red','') for e in pv if e.get('red'))
    if redes: print("CONEXION:   " + ", ".join(f"{k} {v}" for k, v in redes.most_common(4)))

clics = collections.Counter(e.get('valor','') for e in ev if e['ev'] == 'clic')
if clics:
    print("\nDONDE HACEN CLIC")
    for v, n in clics.most_common(10): print(f"  {n:>4}  {v}")

# ───────────────────────────── DIAGNOSTICO ──────────────────────────────
print("\n" + "─" * 52)
print("DIAGNOSTICO AUTOMATICO")
avisos = []
if tot < 30:
    avisos.append(f"Solo {tot} visitas: los porcentajes de abajo son orientativos. "
                  "Con menos de 30 no se decide nada.")
if reb / tot > .5:
    avisos.append(f"{100*reb/tot:.0f} % se va sin tocar nada. El mensaje de la primera "
                  "pantalla no esta conectando con lo que buscaban.")
lcp = mediana(vals('lcp'))
if lcp and lcp > 2500:
    avisos.append(f"La pagina tarda {lcp:.0f} ms en mostrar lo principal (Google pide "
                  "menos de 2500). Afecta al posicionamiento y a la conversion.")
c = mediana(vals('cls'))
if c and c > 0.1:
    avisos.append(f"El contenido se mueve mientras carga (CLS {c:.2f}). Da sensacion "
                  "de web mal hecha y provoca clics equivocados.")
if errores:
    avisos.append(f"Hay {sum(errores.values())} errores de JavaScript. Comprueba que el "
                  "formulario envia de verdad.")
vistos, empezados = sesiones_con('form_visto'), sesiones_con('form_empezado')
if vistos >= 10 and empezados / max(vistos, 1) < .05:
    avisos.append(f"{vistos} personas ven el formulario y solo {empezados} escriben. "
                  "El problema esta en la promesa del formulario, no en llegar a el.")
if ab:
    peor, veces = ab.most_common(1)[0]
    if veces / tot > .3:
        avisos.append(f"{100*veces/tot:.0f} % se va en la seccion '{peor}'. Es el punto "
                      "concreto que hay que rehacer.")
if sm and statistics.mean(sm) < 30:
    avisos.append(f"De media solo bajan al {statistics.mean(sm):.0f} % de la pagina. "
                  "Lo de abajo casi no se ve: lo importante tiene que subir.")
if not avisos:
    avisos.append("Sin problemas evidentes con los datos que hay.")
for i, a in enumerate(avisos, 1):
    print(f"  {i}. {a}")
PY
