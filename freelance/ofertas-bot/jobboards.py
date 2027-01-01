#!/usr/bin/env python3
"""Vigila portales de empleo remoto y avisa SOLO de trabajo por objetivos.

Criterio (sept 2026): el sueldo no filtra, filtra la forma de trabajar.
Interesa lo 100% remoto y orientado a entregables (freelance, por proyecto,
media jornada, async-first, horario flexible). Se descarta lo híbrido, lo
presencial y lo que vive de reuniones, aunque pague mucho más.
El filtro está en ../criterios.py, compartido con el bot de LinkedIn.

Fuentes (públicas, sin login):
  RemoteOK · Remotive · We Work Remotely · Jobicy · Himalayas ·
  Working Nomads · Arbeitnow · LinkedIn Jobs (guest)

Además de avisar, deja en cola las ofertas que publican email de contacto para
enviar la candidatura automáticamente (ver autoapply_email.py).
"""
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, "/app")           # ruta dentro del contenedor
import criterios  # noqa: E402

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
POLL_SECONDS = int(os.environ.get("JOBBOARDS_POLL_SECONDS", "3600"))
STATE_FILE = os.environ.get("JOBBOARDS_STATE_FILE", "/data/jobboards_state.json")
QUEUE_FILE = os.environ.get("QUEUE_FILE", "/data/candidaturas_pendientes.jsonl")
MAX_SENDS_PER_CYCLE = int(os.environ.get("MAX_SENDS_PER_CYCLE", "12"))
MIN_SCORE = int(os.environ.get("MIN_SCORE", "2"))
# el carril empleo exige más: si no, la plantilla remota ahoga a los encargos
MIN_SCORE_EMPLEO = int(os.environ.get("MIN_SCORE_EMPLEO", "4"))
MAX_EMPLEO_PER_CYCLE = int(os.environ.get("MAX_EMPLEO_PER_CYCLE", "3"))
MIN_BUDGET = int(os.environ.get("MIN_BUDGET", "100"))      # USD por proyecto
MIN_HOURLY = int(os.environ.get("MIN_HOURLY", "15"))       # USD por hora

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/126.0 Safari/537.36")

# la compatibilidad de región vive en criterios.region_ok (Europa/mundo)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
TAG_RE = re.compile(r"<[^>]+>")


def fetch(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "replace")


def plain(txt):
    """HTML → texto plano recortado, para poder buscar señales de forma de trabajo."""
    return html.unescape(TAG_RE.sub(" ", txt or ""))[:9000]


def region_ok(location):
    return criterios.region_ok(location or "")


def job(source, jid, title, company, location, url, salary="", desc="", tags="",
        marketplace=False):
    texto = plain(desc)
    cuerpo = f"{texto} {location or ''}"
    return {
        "id": f"{source}:{jid}",
        "source": source,
        "title": (title or "").strip(),
        "company": (company or "?").strip(),
        "location": (location or "").strip(),
        "url": url,
        "salary": (salary or "").strip(),
        "score": criterios.score(title or "", cuerpo, tags or ""),
        "carril": criterios.carril(title or "", cuerpo, tags or "", marketplace=marketplace),
        # .rstrip("."): el regex se come el punto de final de frase y el envío
        # fallaría con un dominio inexistente (cwai.co. en vez de cwai.co)
        "email": next(iter(EMAIL_RE.findall(texto)), "").rstrip(".,;:)"),
        "resumen": texto[:400],
    }


# --------------------------------------------------------------------- fuentes
def src_remoteok():
    data = json.loads(fetch("https://remoteok.com/api"))
    out = []
    for it in data:
        if not isinstance(it, dict) or "id" not in it:
            continue
        loc = it.get("location") or ""
        if not region_ok(loc):
            continue
        salary = f"${(it.get('salary_min') or 0)//1000}k–{(it.get('salary_max') or 0)//1000}k" if it.get("salary_min") else ""
        out.append(job("RemoteOK", it["id"], it.get("position") or "", it.get("company") or "?", loc,
                       it.get("url") or f"https://remoteok.com/l/{it['id']}", salary,
                       it.get("description") or "", " ".join(it.get("tags") or [])))
    return out


def src_remotive():
    data = json.loads(fetch("https://remotive.com/api/remote-jobs?category=software-dev&limit=100"))
    out = []
    for it in data.get("jobs", []):
        loc = it.get("candidate_required_location") or ""
        if not region_ok(loc):
            continue
        out.append(job("Remotive", it["id"], it.get("title") or "", it.get("company_name") or "?", loc,
                       it.get("url") or "", it.get("salary") or "", it.get("description") or "",
                       f"{' '.join(it.get('tags') or [])} {it.get('job_type') or ''}"))
    return out


def src_wwr():
    xml = fetch("https://weworkremotely.com/categories/remote-programming-jobs.rss")
    out = []
    for m in re.finditer(r"<item>(.*?)</item>", xml, re.DOTALL):
        b = m.group(1)
        t = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", b, re.DOTALL)
        l = re.search(r"<link>(.*?)</link>", b)
        r_ = re.search(r"<region>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</region>", b, re.DOTALL)
        d = re.search(r"<description>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</description>", b, re.DOTALL)
        ty = re.search(r"<type>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</type>", b, re.DOTALL)
        if not t or not l:
            continue
        raw = html.unescape(t.group(1)).strip()
        company, _, title = raw.partition(":")
        if not title:
            title, company = raw, "?"
        region = html.unescape(r_.group(1)) if r_ else ""
        if not region_ok(region):
            continue
        link = l.group(1).strip()
        out.append(job("WWR", link.rstrip("/").rsplit("/", 1)[-1], title, company, region, link, "",
                       d.group(1) if d else "", ty.group(1) if ty else ""))
    return out


def src_jobicy():
    data = json.loads(fetch("https://jobicy.com/api/v2/remote-jobs?count=50&industry=dev"))
    out = []
    for it in data.get("jobs", []):
        loc = it.get("jobGeo") or ""
        if not region_ok(loc):
            continue
        salary = ""
        if it.get("annualSalaryMin"):
            salary = f"{it['annualSalaryMin']//1000}k–{(it.get('annualSalaryMax') or 0)//1000}k {it.get('salaryCurrency') or ''}"
        out.append(job("Jobicy", it["id"], it.get("jobTitle") or "", it.get("companyName") or "?", loc,
                       it.get("url") or "", salary, it.get("jobDescription") or it.get("jobExcerpt") or "",
                       f"{' '.join(it.get('jobIndustry') or [])} {' '.join(it.get('jobType') or [])}"))
    return out


def src_himalayas():
    data = json.loads(fetch("https://himalayas.app/jobs/api?limit=100"))
    out = []
    for it in data.get("jobs", []):
        loc = ", ".join(it.get("locationRestrictions") or []) or "Worldwide"
        if not region_ok(loc):
            continue
        salary = ""
        if it.get("minSalary"):
            salary = f"{it['minSalary']}–{it.get('maxSalary') or '?'} {it.get('currency') or ''}"
        out.append(job("Himalayas", it.get("guid") or it.get("applicationLink"), it.get("title") or "",
                       it.get("companyName") or "?", loc, it.get("applicationLink") or it.get("guid") or "",
                       salary, it.get("description") or it.get("excerpt") or "",
                       f"{' '.join(it.get('categories') or [])} {it.get('employmentType') or ''}"))
    return out


def src_workingnomads():
    data = json.loads(fetch("https://www.workingnomads.com/api/exposed_jobs/"))
    out = []
    for it in data:
        loc = it.get("location") or ""
        if not region_ok(loc):
            continue
        out.append(job("WorkingNomads", it.get("url", "").rstrip("/").rsplit("/", 1)[-1],
                       it.get("title") or "", it.get("company_name") or "?", loc, it.get("url") or "",
                       "", it.get("description") or "",
                       f"{it.get('tags') or ''} {it.get('category_name') or ''}"))
    return out


def src_arbeitnow():
    data = json.loads(fetch("https://www.arbeitnow.com/api/job-board-api"))
    out = []
    for it in data.get("data", []):
        if not it.get("remote"):
            continue
        out.append(job("Arbeitnow", it.get("slug"), it.get("title") or "", it.get("company_name") or "?",
                       it.get("location") or "Remote", it.get("url") or "", "",
                       it.get("description") or "",
                       f"{' '.join(it.get('tags') or [])} {' '.join(it.get('job_types') or [])}"))
    return out


LINKEDIN_QUERIES = [
    "freelance developer",
    "contract developer remote",
    "part time developer",
    "async remote engineer",
    "automation freelance n8n",
]


# ------------------------------------------------- encargos reales (no empleo)
FREELANCER_QUERIES = [
    "python", "react", "node.js", "automation", "n8n",
    "api integration", "web scraping", "chatbot", "openai", "full stack",
]


def src_freelancer():
    """Freelancer.com: proyectos publicados por clientes. Aquí SÍ hay encargos.

    El RSS público filtra por palabra clave y trae presupuesto y categorías en
    la descripción, así que se puede tirar lo que no compensa antes de avisar.
    """
    out, vistos = [], set()
    for q in FREELANCER_QUERIES:
        url = "https://www.freelancer.com/rss.xml?" + urllib.parse.urlencode({"keyword": q})
        try:
            xml = fetch(url)
        except Exception as exc:
            print(f"freelancer ({q}): {exc}", flush=True)
            continue
        for m in re.finditer(r"<item>(.*?)</item>", xml, re.DOTALL):
            b = m.group(1)
            t = re.search(r"<title><!\[CDATA\[(.*?)\]\]></title>", b, re.DOTALL)
            l = re.search(r"<link>(.*?)</link>", b, re.DOTALL)
            d = re.search(r"<description><!\[CDATA\[(.*?)\]\]></description>", b, re.DOTALL)
            g = re.search(r"<guid[^>]*>(.*?)</guid>", b, re.DOTALL)
            if not t or not l:
                continue
            desc = html.unescape(d.group(1)) if d else ""
            if not criterios.presupuesto_ok(desc, MIN_BUDGET, MIN_HOURLY):
                continue
            jid = (g.group(1).strip() if g else l.group(1).strip())
            if jid in vistos:
                continue
            vistos.add(jid)
            cats = " ".join(html.unescape(c) for c in
                            re.findall(r"<category[^>]*><!\[CDATA\[(.*?)\]\]></category>", b))
            low, moneda, por_hora = criterios.presupuesto(desc)
            salary = f"{low:.0f} {moneda}{'/h' if por_hora else ' (proyecto)'}" if low else ""
            j = job("Freelancer", jid, html.unescape(t.group(1)), "cliente directo",
                    "Remoto", l.group(1).strip(), salary, desc, f"{cats} {q}",
                    marketplace=True)
            # sin bonus todos empatarían a 0 y el orden sería el del feed
            if low and not por_hora:
                j["score"] += 1 + (low >= 500) + (low >= 1500)
            elif low and por_hora:
                j["score"] += 1 + (low >= 25) + (low >= 40)
            out.append(j)
        time.sleep(2)
    return out


def _hn(query, marca, marketplace, paginas=4):
    """Comentarios de los hilos mensuales de Hacker News.

    Es la mejor fuente de emails de contacto que hay: ahí la gente pone su
    correo directamente, mientras que Freelancer, WWR y LinkedIn obligan a pasar
    por su formulario. Sin esto la cola de candidaturas se queda casi vacía.
    """
    out = []
    for pagina in range(paginas):
        api = ("https://hn.algolia.com/api/v1/search_by_date?tags=comment"
               f"&query={urllib.parse.quote(query)}&hitsPerPage=100&page={pagina}")
        try:
            data = json.loads(fetch(api))
        except Exception as exc:
            print(f"hn ({query} p{pagina}): {exc}", flush=True)
            break
        hits = data.get("hits", [])
        if not hits:
            break
        for hit in hits:
            texto = plain(hit.get("comment_text") or "")
            if marca not in texto.lower():
                continue
            titulo = " ".join(texto.split())[:110]
            out.append(job("HN", hit.get("objectID"), titulo, "Hacker News", "Remoto",
                           f"https://news.ycombinator.com/item?id={hit.get('objectID')}",
                           "", texto, "freelance contract" if marketplace else "remote",
                           marketplace=marketplace))
        time.sleep(1)
    return out


def src_hn_freelance():
    """Hilo 'Freelancer? Seeking freelancer?': encargo directo, sin intermediario."""
    return [j for j in _hn("SEEKING FREELANCER", "seeking freelancer", True)
            if not SOLO_FUERA.search(j["resumen"])]


# Quien se está OFRECIENDO, no contratando. Es la mitad de Hacker News: el hilo
# "Who wants to be hired?" tiene el mismo formato que el de ofertas y mandarles
# el CV de Rafa sería escribir a otro candidato. Nunca se les escribe.
SE_OFRECE = re.compile(
    r"willing to relocate|open to work|seeking work|looking for (a new|work|my next)"
    r"|r[ée]sum[ée]|my (cv|resume|portfolio|github)|i am a |i'm a |available (for|from)"
    r"|years of experience.{0,40}(looking|seeking)|busco (trabajo|empleo|proyectos)"
    r"|^[\w.+-]+@[\w-]+\.[\w.-]+",       # el que abre con su propio email se ofrece
    re.IGNORECASE,
)

# Puestos atados a un país donde Rafa no puede trabajar. "US only" no lo caza
# criterios.NON_EU, que busca el nombre del país suelto.
SOLO_FUERA = re.compile(
    r"\b(us|u\.s\.|usa|united states|canada|latam|apac|india|brazil|australia)"
    r"[\s\-]?(only|based|citizens?|residents?|work authorization)"
    r"|must be (located |based )?in the (us|u\.s\.|united states)"
    r"|authorized to work in the (us|u\.s\.|united states)"
    r"|\((?:us|u\.s\.|usa) only\)|remote \((?:us|u\.s\.|usa)\)",
    re.IGNORECASE,
)


def src_hn_hiring():
    """Hilo mensual 'Ask HN: Who is hiring?': empresas con email de contacto.

    Se localiza la story del mes y se bajan SUS comentarios, en vez de buscar
    palabras sueltas: buscando "REMOTE" caían los del hilo gemelo "Who wants to
    be hired?", que son otros candidatos, y les habríamos mandado el CV.
    """
    try:
        hilos = json.loads(fetch("https://hn.algolia.com/api/v1/search_by_date"
                                 "?tags=story,author_whoishiring&hitsPerPage=10"))
    except Exception as exc:
        print(f"hn hiring (hilos): {exc}", flush=True)
        return []
    story = next((h["objectID"] for h in hilos.get("hits", [])
                  if "who is hiring" in (h.get("title") or "").lower()), None)
    if not story:
        return []

    out = []
    for pagina in range(4):
        try:
            data = json.loads(fetch(f"https://hn.algolia.com/api/v1/search?"
                                    f"tags=comment,story_{story}&hitsPerPage=200&page={pagina}"))
        except Exception as exc:
            print(f"hn hiring (p{pagina}): {exc}", flush=True)
            break
        hits = data.get("hits", [])
        if not hits:
            break
        for hit in hits:
            texto = plain(hit.get("comment_text") or "")
            if not texto.strip():
                continue
            titulo = " ".join(texto.split())[:110]
            j = job("HN", hit.get("objectID"), titulo, "Hacker News", texto[:200],
                    f"https://news.ycombinator.com/item?id={hit.get('objectID')}",
                    "", texto, "remote")
            if not j.get("email") or j.get("carril") is None:
                continue
            if SE_OFRECE.search(j["resumen"]) or SE_OFRECE.search(j["title"]):
                continue
            if SOLO_FUERA.search(texto) and not criterios.EU_OK.search(texto):
                continue
            out.append(j)
        time.sleep(1)
    return out


def src_linkedin():
    """Ofertas públicas de LinkedIn (guest, sin login): remotas, últimas 24 h, UE."""
    out = []
    for query in LINKEDIN_QUERIES:
        params = urllib.parse.urlencode({"keywords": query, "location": "European Union",
                                         "f_WT": "2", "f_TPR": "r86400", "start": "0"})
        try:
            page = fetch(f"https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?{params}")
        except Exception as exc:
            print(f"linkedin ({query}): {exc}", flush=True)
            continue
        for card in re.finditer(r'<div class="base-card[^"]*"(.*?)(?=<div class="base-card|\Z)', page, re.DOTALL):
            b = card.group(1)
            link_m = re.search(r'href="(https://[^"]*linkedin\.com/jobs/view/[^"]+)"', b)
            title_m = re.search(r'<span class="sr-only">\s*(.*?)\s*</span>', b, re.DOTALL)
            comp_m = re.search(r'base-search-card__subtitle[^>]*>\s*(?:<a[^>]*>)?\s*(.*?)\s*<', b, re.DOTALL)
            loc_m = re.search(r'job-search-card__location[^>]*>\s*(.*?)\s*<', b, re.DOTALL)
            if not link_m or not title_m:
                continue
            url = link_m.group(1).split("?")[0]
            jid = (re.search(r"/jobs/view/[^/]*?(\d{8,})", url) or [None, url])[1]
            # sin descripción: se puntúa con el título y la query, que ya es de nicho
            out.append(job("LinkedIn", jid, html.unescape(title_m.group(1)),
                           html.unescape(comp_m.group(1)) if comp_m else "?",
                           html.unescape(loc_m.group(1)) if loc_m else "", url, "", "", query))
        time.sleep(3)
    return out


SOURCES = [src_freelancer, src_hn_freelance, src_hn_hiring,   # encargos y HN con email
           src_remoteok, src_remotive, src_wwr, src_jobicy, src_himalayas,
           src_workingnomads, src_arbeitnow, src_linkedin]


# ----------------------------------------------------------------- utilidades
def telegram_send(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": TELEGRAM_CHAT_ID, "text": text,
                                   "disable_web_page_preview": "true"}).encode()
    urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=30).read()


def load_state():
    try:
        with open(STATE_FILE) as fh:
            state = json.load(fh)
        if "seen" not in state:
            raise ValueError("estado ajeno o corrupto")
        return state
    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        return {"seen": [], "first_run": True}


def save_state(state):
    os.makedirs(os.path.dirname(STATE_FILE) or ".", exist_ok=True)
    state["seen"] = state["seen"][-8000:]
    with open(STATE_FILE, "w") as fh:
        json.dump(state, fh)


def anotar_sin_via(j):
    """Encargo bueno al que no se puede escribir: no hay email, hay que pujar
    en la plataforma. Se guarda aparte para no perderlo mientras se decide cómo."""
    path = os.environ.get("SIN_VIA_FILE", os.path.join(os.path.dirname(QUEUE_FILE), "sin_via.jsonl"))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "a") as fh:
        fh.write(json.dumps(j, ensure_ascii=False) + "\n")


def encolar(j):
    """Guarda la oferta con email de contacto para que autoapply_email.py escriba."""
    os.makedirs(os.path.dirname(QUEUE_FILE) or ".", exist_ok=True)
    with open(QUEUE_FILE, "a") as fh:
        fh.write(json.dumps(j, ensure_ascii=False) + "\n")


def format_job(j):
    icon = {"LinkedIn": "🔗", "RemoteOK": "🌍", "Remotive": "🛰", "WWR": "📡", "Jobicy": "🧭",
            "Himalayas": "🏔", "WorkingNomads": "🧳", "Arbeitnow": "🇩🇪",
            "Freelancer": "💸", "HN": "🟠"}.get(j["source"], "💼")
    etiqueta = "ENCARGO" if j.get("carril") == "freelance" else "empleo remoto"
    lines = [f"{icon} {etiqueta} · {j['source']} · encaje {j['score']}",
             f"{j['title']} — {j['company']}"]
    extra = " · ".join(x for x in (j["location"], j["salary"]) if x)
    if extra:
        lines.append(extra)
    if j.get("email"):
        lines.append(f"📧 candidatura en cola → {j['email']}")
    lines.append(j["url"])
    return "\n".join(lines)


def buscar_email(url):
    """Abre la oferta y busca un email de contacto que no sea de la plataforma.

    Los feeds traen la descripción recortada y casi nunca el email, así que sin
    esto la cola de candidaturas se queda vacía y no se aplica a nada.
    """
    # Comprobado el 15 sep 2026: en estas el único email de la página es el de la
    # propia plataforma (jane@freelancer.com, hn@ycombinator.com). Se aplica por
    # su formulario o pujando, no por correo, así que no se gasta una petición.
    if not url or re.search(r"freelancer\.com|linkedin\.com|ycombinator\.com", url):
        return ""
    try:
        texto = plain(fetch(url, timeout=20))
    except Exception:
        return ""
    dominio_plataforma = re.compile(
        r"@(?:[\w-]+\.)?(?:weworkremotely|remoteok|remotive|jobicy|himalayas|workingnomads"
        r"|arbeitnow|linkedin|freelancer|ycombinator|google|facebook|twitter|sentry|wixpress"
        r"|cloudflare|gravatar|example)\.", re.IGNORECASE)
    malos = re.compile(r"noreply|no-reply|donotreply|newsletter|unsubscribe|privacy|legal"
                       r"|abuse|postmaster|webmaster|support@|sentry|\.png|\.jpg", re.IGNORECASE)
    for cand in EMAIL_RE.findall(texto):
        if dominio_plataforma.search(cand) or malos.search(cand):
            continue
        return cand
    return ""


def check_once(state):
    jobs = []
    for src in SOURCES:
        try:
            got = src()
            jobs.extend(got)
            print(f"{src.__name__}: {len(got)} leídas", flush=True)
        except Exception as exc:
            print(f"{src.__name__}: {exc}", flush=True)

    seen = set(state["seen"])
    nuevas = [j for j in jobs if j["id"] not in seen]

    # Carril 1: encargos. Es lo que Rafa quiere, van todos (hasta el cupo).
    freelance = sorted([j for j in nuevas if j.get("carril") == "freelance"],
                       key=lambda j: -j["score"])
    # Carril 2: empleo remoto por objetivos. Listón más alto y cupo pequeño para
    # que no tape a los encargos, que es justo lo que pasaba antes.
    empleo = sorted([j for j in nuevas
                     if j.get("carril") == "empleo" and j["score"] >= MIN_SCORE_EMPLEO],
                    key=lambda j: -j["score"])[:MAX_EMPLEO_PER_CYCLE]

    state.pop("first_run", False)

    # Rafa no quiere que le lleguen ofertas para aplicar él (15 sep 2026): quiere
    # que se aplique solo y que Telegram se reserve para las RESPUESTAS. Así que
    # aquí ya no se avisa de nada, solo se encola para autoapply_email.py.
    #
    # Y por correo SOLO salen encargos (16 sep 2026): el remitente es
    # rafael.oriol@codeintime.com, y una empresa no se postula a un empleo por
    # cuenta ajena. El empleo remoto se sigue atacando por LinkedIn, que va con
    # la cuenta personal de Rafa.
    to_send = freelance[:MAX_SENDS_PER_CYCLE]
    encoladas, sin_email = 0, []
    for j in to_send:
        if not j.get("email"):
            j["email"] = buscar_email(j["url"])
            time.sleep(1)
        if j.get("email"):
            encolar(j)
            encoladas += 1
        else:
            sin_email.append(j)
            anotar_sin_via(j)
    state["seen"].extend(j["id"] for j in nuevas)
    save_state(state)
    print(f"ciclo: {len(jobs)} leídas, {len(nuevas)} nuevas, "
          f"{len(freelance)} encargos, {len(empleo)} empleos (no se les escribe), "
          f"{encoladas} encoladas para aplicar, {len(sin_email)} sin email",
          flush=True)
    return len(jobs)


def main():
    state = load_state()
    if state.get("first_run"):
        telegram_send("🤖 A partir de ahora no te aviso de ofertas: se aplica solo. "
                      "Telegram queda para cuando alguien RESPONDA.")
    fallos = 0
    while True:
        leidas = 0
        try:
            leidas = check_once(state)
        except Exception as exc:
            print("error:", exc, flush=True)
        # Este equipo pierde el DNS de vez en cuando y el ciclo entero se va a
        # cero. Sin esto se perdía una hora completa de ofertas por un corte de
        # unos segundos: se reintenta enseguida, espaciando si insiste.
        if not leidas:
            fallos = min(fallos + 1, 4)
            espera = min(60 * 2 ** (fallos - 1), POLL_SECONDS)
            print(f"ciclo en blanco (¿red caída?): reintento en {espera}s", flush=True)
            time.sleep(espera)
            continue
        fallos = 0
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
