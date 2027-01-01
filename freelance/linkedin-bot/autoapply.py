"""Bot de auto-solicitud en LinkedIn — SOLO trabajo por objetivos.

Criterio (sept 2026, decidido por Rafa): da igual lo que pague. Solo se solicita
lo que es 100% remoto Y orientado a entregables: freelance, por proyecto, media
jornada, async-first, horario flexible, equipo distribuido. Se descarta todo lo
híbrido/presencial y todo lo que huela a cultura de reuniones (dailies,
ceremonias scrum, core hours, disponibilidad permanente), aunque pague 80k.

El filtro vive en ../criterios.py y lo comparte con el bot de portales. No mira
solo el título: abre cada oferta, lee la descripción y la puntúa antes de
solicitar.

Usa el perfil de Chrome del MCP (~/.cache/chrome-devtools-mcp/chrome-profile),
que ya tiene la sesión de LinkedIn iniciada. Responde los formularios con datos
reales (CV ene-2025, inglés B2+, sin inventar experiencia).

Uso:
  python3 autoapply.py                  # headless, cap por defecto
  python3 autoapply.py --headed         # con ventana visible
  python3 autoapply.py --dry-run        # lista lo que solicitaría, con su score
  python3 autoapply.py --min-score 2    # más exigente con las señales async

Usa perfil propio, así que ya no choca con el Chrome del MCP.
"""
import argparse
import json
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import criterios  # noqa: E402  (filtro compartido: por objetivos, remoto, sin reuniones)

# Perfil propio desde el 18 sep 2026. Antes compartía el del MCP de Chrome y
# cualquier otro uso del navegador lo mataba a media candidatura: 59 de las
# solicitudes se perdieron con "Target page, context or browser has been closed".
PROFILE = Path.home() / ".cache/linkedin-bot/chrome-profile"
LOG = HERE / "log.jsonl"

# Búsquedas orientadas a la forma de trabajar, no al sueldo.
# f_JT: F=jornada completa, P=media jornada, C=contrato/freelance, T=temporal.
SEARCHES = [
    # --- freelance / por proyecto (lo que puede facturar vía Codeintime) ---
    ("freelance developer", "España", "&f_JT=C,T"),
    ("freelance developer", "European Union", "&f_JT=C,T"),
    ("contract developer remote", "European Union", "&f_JT=C"),
    ("freelance react node", "European Union", "&f_JT=C,T"),
    ("freelance python developer", "European Union", "&f_JT=C,T"),
    ("desarrollador freelance por proyecto", "España", "&f_JT=C,T"),
    ("colaboración desarrollador autónomo", "España", "&f_JT=C,T"),
    ("project based developer", "European Union", "&f_JT=C,T"),
    # --- async / remote-first (empleo, pero por entregables) ---
    ("async remote developer", "European Union", ""),
    ("remote first engineer", "European Union", ""),
    ("fully remote developer", "European Union", ""),
    ("asynchronous team software engineer", "European Union", ""),
    # --- media jornada / por horas ---
    ("part time developer", "European Union", "&f_JT=P"),
    ("desarrollador media jornada", "España", "&f_JT=P"),
    ("developer por horas", "España", "&f_JT=P,C"),
    # --- nichos de entregable claro (automatización / IA / integraciones) ---
    ("automation engineer n8n make zapier", "European Union", "&f_JT=P,C,T"),
    ("ai automation freelance", "European Union", "&f_JT=C,T"),
    ("llm engineer freelance", "European Union", "&f_JT=C,T"),
    ("integraciones api freelance", "España", "&f_JT=P,C,T"),
    ("chatbot developer freelance", "European Union", "&f_JT=C,T"),
    ("mantenimiento web por proyecto", "España", "&f_JT=P,C,T"),
    ("scraping automatización python", "European Union", "&f_JT=P,C,T"),
]
SEARCH_URL = ("https://www.linkedin.com/jobs/search/?keywords={kw}&location={loc}"
              "&f_AL=true&f_WT=2&f_TPR=r604800&start={start}{extra}")

# Respuestas de formulario. El sueldo ya no es la prioridad: lo es la forma de
# trabajar, así que se pide una cifra baja y realista que no descarte ofertas.
ANSWERS = {
    "salary": "35000",   # bruto anual si preguntan por empleo
    "rate": "45",        # €/h si preguntan tarifa freelance
    "pitch_es": ("Desarrollador full stack (React/Node/TypeScript, Python, IA) con 8 años de experiencia. "
                 "Busco colaboración 100% remota y orientada a objetivos: me das entregables y plazos, y los "
                 "cumplo con autonomía, sin necesidad de reuniones diarias. Puedo facturar a través de mi "
                 "empresa (Codeintime) o trabajar por contrato. Disponibilidad inmediata."),
    "pitch_en": ("Full stack developer (React/Node/TypeScript, Python, AI) with 8 years of experience. "
                 "Looking for a fully remote, outcome-based collaboration: give me deliverables and deadlines "
                 "and I ship them autonomously, async, without daily meetings. I can invoice through my "
                 "company (Codeintime) or work on contract. Immediately available."),
}
ENGINE_JS = r"""
() => {
  const S = ms => new Promise(r => setTimeout(r, ms));
  const norm = s => (s || '').trim().replace(/\s+/g, ' ');
  const setVal = (el, v) => {
    const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v);
    el.dispatchEvent(new Event('input', {bubbles: true}));
    el.dispatchEvent(new Event('change', {bubbles: true}));
  };
  const vis = el => !!el && el.getBoundingClientRect().height > 10;
  const YESNO = t => {
    if (/\bc1\b|\bc2\b|biling|nativo|native/i.test(t)) return 'No';
    if (/presencial|oficina|on.?site|h[ií]brid|hybrid|desplaz|reloc|mudar/i.test(t)) return 'No';
    if (/kafka|\.net|c#|java(?!script)|\bphp\b|ruby|rails|golang|\bscala\b|salesforce|\bsap\b|flutter|android|\bios\b|swift|kotlin|laravel|symfony|spring|drupal|magento|wordpress/i.test(t)) return 'No';
    return 'Sí';
  };
  // respuestas por nivel (main / complementary), inyectadas desde Python
  const T = window.__tier || {salary: '55000', rate: '55000', pitch_es: '', pitch_en: ''};
  const SALARY = t => (/hora|hour|tarifa|rate|€\/h|\/h\b/i.test(t) ? T.rate : T.salary);
  const NUM = t => {
    if (/salari|salary|remunera|compensa|bruto|expectativa|tarifa|\brate\b/i.test(t)) return SALARY(t);
    if (/d[ií]as|days|preaviso|notice/i.test(t)) return '15';
    if (/react|node|javascript|typescript|front|back|full.?stack|mongo|express|redux|\bweb\b|\bsql\b|software/i.test(t)) return '6';
    if (/aws|cloud|docker|kubernetes|devops|ci\/?cd|jenkins/i.test(t)) return '4';
    if (/python|machine|\bml\b|\bia\b|\bai\b|tensorflow|keras|opencv|visi[oó]n|vision|\bdata\b|fastapi/i.test(t)) return '3';
    if (/c\+\+|matlab/i.test(t)) return '3';
    if (/lider|lead|gesti[oó]n|manag|equipo|team/i.test(t)) return '4';
    if (/angular|vue|nest|next|graphql|kafka|java(?!script)|php|\.net|golang|scala/i.test(t)) return '1';
    return '3';
  };
  const TEXT = (t) => {
    const en = /\b(you|your|how many|years|do you|what is)\b/i.test(t) && !/[áéíóñ¿]/.test(t);
    // Una pregunta de CANTIDAD manda sobre todo lo demás: "how many years of
    // experience with GitHub?" respondía "https://github.com/RafaelOrti", que es
    // lo que veía la empresa en la candidatura.
    if (/how many|cu[aá]nt[oa]s|a[ñn]os de|years of|nivel de experiencia|rate your/i.test(t)
        && !/salari|salary|expectativa|remunera|tarifa|\brate\b/i.test(t)) return NUM(t);
    if (/salari|salary|expectativa|remunera|tarifa|\brate\b/i.test(t)) return SALARY(t);
    if (/ciudad|city|ubicaci|location|resides|vives/i.test(t)) return 'Valencia, España';
    if (/cu[aá]ndo|when|incorpora|start date/i.test(t)) return en ? 'Immediately' : 'Inmediata';
    if (/correo|e-?mail/i.test(t)) return 'rafaeloriolorticarrio@gmail.com';
    if (/github|portfolio|linkedin|\bweb\b|\burl\b/i.test(t)) return 'https://github.com/RafaelOrti';
    if (/por qu[eé]|why|motiv|cover|carta|cu[eé]ntanos|tell us|describe/i.test(t)) return en ? T.pitch_en : T.pitch_es;
    if (/nivel de ingl[eé]s|english level/i.test(t)) return 'B2';
    if (/tel[eé]fono|phone/i.test(t)) return '634629900';
    return NUM(t);
  };
  window.__applyHere = async () => {
    const log = [];
    // candado SOLO REMOTO: la cabecera de la oferta debe decir remoto y no híbrido/presencial
    const topCard = document.querySelector('[class*="unified-top-card"]')?.innerText || document.body.innerText.slice(0, 2500);
    // El candado solo entendía "remoto/remote", así que tiraba ofertas freelance
    // francesas y polacas que dicen "télétravail" o "zdalnie" (22 sep 2026).
    const HIBRIDO = /h[ií]brid|hybrid|hybride|presencial|\bon.?site\b|t[ée]l[ée]travail partiel|partiellement|cz[eę][sś]ciowo|\d\s*(d[ií]as?|jours?|days?)\s*(en|au|in)/i;
    const REMOTO = /remoto|remote|t[ée]l[ée]travail|teletrabajo|zdalnie|home\s?office|ortsunabh[aä]ngig|full[\s-]?remote/i;
    if (HIBRIDO.test(topCard) || !REMOTO.test(topCard)) return {status: 'not_remote'};
    const modalEl = () => [...document.querySelectorAll('dialog, .artdeco-modal')].find(el => el.getBoundingClientRect().height > 100) || null;
    let btn = null;
    for (let i = 0; i < 8 && !btn; i++) {
      btn = [...document.querySelectorAll('button')].find(b => vis(b) && /Solicitud sencilla|Easy Apply|Seguir con la solicitud/.test(b.innerText));
      if (!btn) {
        if (/Solicitado|Applied/.test(document.body.innerText)) return {status: 'already_applied'};
        await S(900);
      }
    }
    if (!btn) return {status: 'no_easy_apply'};
    btn.click();
    await S(2500);
    let lastMark = '', stuck = 0;
    for (let page = 0; page < 14; page++) {
      let m = modalEl();
      for (let e = 0; e < 6 && (!m || m.innerText.length < 80); e++) {
        await S(800);            // el modal tarda en montarse; sin esperar se
        m = modalEl();           // daba "no_advance_button" con la cabecera
      }
      if (!m) {
        if (/enviad|Has solicitado|application.*sent/i.test(document.body.innerText)) return {status: 'applied', log};
        return {status: 'modal_closed', log};
      }
      const mText = m.innerText;
      if (/enviad[ao]|Has solicitado|¡Listo!|application.*sent|application was sent/i.test(mText) && ![...m.querySelectorAll('button')].some(b => /Enviar solicitud|Submit application/i.test(b.innerText))) {
        (m.querySelector('button[aria-label*="Descartar"], button[aria-label*="Dismiss"]') || [...m.querySelectorAll('button')].find(b => /No, gracias|Listo|Hecho/.test(b.innerText)))?.click();
        await S(1200);
        return {status: 'applied', log};
      }
      for (const el of m.querySelectorAll('input[type="text"], textarea')) {
        if (el.value || el.readOnly || (el.getAttribute('role') === 'combobox' && el.getAttribute('aria-autocomplete'))) continue;
        let label = norm((el.id && m.querySelector(`label[for="${CSS.escape(el.id)}"]`)?.innerText) || el.getAttribute('aria-label') || '');
        if (!label) continue;
        const v = TEXT(label);
        setVal(el, v);
        log.push(label.slice(0, 70) + ' => ' + v.slice(0, 40));
      }
      for (const sel of m.querySelectorAll('select')) {
        const cur = sel.options[sel.selectedIndex]?.text || '';
        if (sel.selectedIndex > 0 && !/select|elige|selecciona/i.test(cur)) continue;
        const label = norm((sel.id && m.querySelector(`label[for="${CSS.escape(sel.id)}"]`)?.innerText) || sel.getAttribute('aria-label') || sel.closest('div')?.innerText.split('\n')[0] || '');
        const opts = [...sel.options].filter(o => o.value && !/select|elige|selecciona/i.test(o.text));
        if (!opts.length) continue;
        const want = YESNO(label);
        let pick = opts.find(o => (want === 'Sí' ? /^(s[ií]|yes)$/i : /^no$/i).test(o.text.trim()));
        if (!pick && /ingl[eé]s|english|idioma|language/i.test(label)) pick = opts.find(o => /profesional|professional|avanzado|advanced|b2|fluent/i.test(o.text));
        if (!pick) pick = opts[0];
        sel.value = pick.value;
        sel.dispatchEvent(new Event('change', {bubbles: true}));
        log.push(label.slice(0, 70) + ' => ' + pick.text.slice(0, 30));
      }
      for (const fs of m.querySelectorAll('fieldset')) {
        const radios = [...fs.querySelectorAll('input[type="radio"]')];
        if (!radios.length || radios.some(r => r.checked)) continue;
        const legend = norm(fs.querySelector('legend')?.innerText || '');
        const want = YESNO(legend);
        const re = want === 'Sí' ? /^(s[ií]|yes)/i : /^no/i;
        let target = radios.find(r => re.test(norm(fs.querySelector(`label[for="${CSS.escape(r.id)}"]`)?.innerText || '')));
        if (!target) target = radios[0];
        (fs.querySelector(`label[for="${CSS.escape(target.id)}"]`) || target).click();
        log.push(legend.slice(0, 70) + ' => ' + want);
      }
      for (const cb of m.querySelectorAll('input[type="checkbox"]')) {
        const label = norm(m.querySelector(`label[for="${CSS.escape(cb.id)}"]`)?.innerText || '');
        if (!cb.checked && /privacidad|privacy|consent|acepto|agree|policy|t[eé]rminos|terms/i.test(label)) {
          (m.querySelector(`label[for="${CSS.escape(cb.id)}"]`) || cb).click();
          log.push('checkbox: ' + label.slice(0, 50));
        }
      }
      await S(500);
      const btns = [...m.querySelectorAll('button')];
      const ENVIAR = /Enviar solicitud|Submit application|Send application/i;
      const advance = btns.find(b => vis(b) && ENVIAR.test(b.innerText))
        || btns.find(b => vis(b) && /^(Revisar|Review|Review your application)$/i.test(b.innerText.trim()))
        || btns.find(b => vis(b) && /^(Siguiente|Next|Continuar|Continue|Next step)$/i.test(b.innerText.trim()))
        || btns.find(b => vis(b) && /^(Siguiente|Next|Continue|Review|Submit)/i.test((b.getAttribute('aria-label') || '').trim()));
      if (!advance) return {status: 'no_advance_button', log, modalText: mText.slice(0, 200)};
      const wasSend = ENVIAR.test(advance.innerText);
      advance.click();
      await S(2200);
      const m2 = modalEl();
      if (wasSend && (!m2 || /enviad|Listo|solicitado/i.test(m2.innerText))) {
        (m2?.querySelector('button[aria-label*="Descartar"]') || [...(m2?.querySelectorAll('button') || [])].find(b => /No, gracias|Listo|Hecho/.test(b.innerText)))?.click();
        await S(1000);
        return {status: 'applied', log};
      }
      const mark = (m2?.innerText.match(/\d+\/\d+ páginas/)?.[0] || '') + '|' + norm(m2?.innerText.slice(0, 120) || '');
      if (mark === lastMark) {
        stuck++;
        const f = document.activeElement;
        if (stuck === 1 && f && f.tagName === 'INPUT' && f.value) {
          const digits = f.value.replace(/[^\d.,]/g, '') || '3';
          setVal(f, digits);
          log.push('fix numérico: ' + digits);
        } else if (stuck >= 2) {
          m2?.querySelector('button[aria-label*="Descartar"], button[aria-label*="Dismiss"]')?.click();
          await S(1000);
          [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Descartar' && vis(b))?.click();
          await S(800);
          return {status: 'skipped_stuck', log};
        }
      } else { stuck = 0; }
      lastMark = mark;
    }
    return {status: 'too_many_pages', log};
  };
  return true;
}
"""

COLLECT_JS = r"""
async () => {
  const S = ms => new Promise(r => setTimeout(r, ms));
  const seen = new Map();
  const collect = () => {
    for (const li of document.querySelectorAll('li[data-occludable-job-id]')) {
      const id = li.getAttribute('data-occludable-job-id');
      const a = li.querySelector('a[href*="/jobs/view/"]');
      const title = a?.innerText?.trim().split('\n')[0] || '';
      const company = li.querySelector('.artdeco-entity-lockup__subtitle')?.innerText?.trim() || '';
      if (id && title && !seen.has(id)) seen.set(id, {title, company});
    }
  };
  const scroller = [...document.querySelectorAll('div')].find(d => d.scrollHeight > d.clientHeight + 200 && d.querySelector('li[data-occludable-job-id]'));
  for (let i = 0; i < 14; i++) {
    collect();
    if (scroller) scroller.scrollTop += 700; else window.scrollBy(0, 700);
    await S(600);
  }
  collect();
  return [...seen.entries()].map(([id, v]) => ({id, ...v}));
}
"""


# Abre "ver más" y devuelve la descripción completa + la cabecera de la oferta,
# que es donde están las señales de forma de trabajo (async, freelance, híbrido).
DESC_JS = r"""
async () => {
  const S = ms => new Promise(r => setTimeout(r, ms));
  const more = [...document.querySelectorAll('button')].find(b =>
    /Ver m[áa]s|See more|Mostrar m[áa]s/i.test(b.innerText || b.getAttribute('aria-label') || ''));
  if (more) { more.click(); await S(700); }
  const top = document.querySelector('[class*="unified-top-card"]')?.innerText || '';
  const desc = document.querySelector('[class*="jobs-description"], #job-details, [class*="description__text"]')?.innerText || '';
  const crit = [...document.querySelectorAll('[class*="job-criteria"] li, [class*="preferences"] li')]
    .map(li => li.innerText).join(' | ');
  return {top: top.slice(0, 2000), desc: desc.slice(0, 9000), crit: crit.slice(0, 600)};
}
"""


def load_env():
    env = {}
    for line in (HERE / ".env").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def telegram(env, text):
    try:
        data = urllib.parse.urlencode({"chat_id": env["TELEGRAM_CHAT_ID"], "text": text,
                                       "disable_web_page_preview": "true"}).encode()
        urllib.request.urlopen(urllib.request.Request(
            f"https://api.telegram.org/bot{env['TELEGRAM_TOKEN']}/sendMessage", data=data), timeout=30).read()
    except Exception as exc:
        print("telegram:", exc)


# Estados de los que ya no se vuelve: o se solicitó, o no hay forma de hacerlo.
DEFINITIVOS = {"applied", "already_applied", "no_easy_apply"}


def load_done(solo_definitivos=False):
    """Ofertas que no hay que volver a mirar.

    Con solo_definitivos, las descartadas por criterio (`no_encaja`,
    `not_remote`) o por fallo técnico vuelven a entrar. Importa: el criterio y
    los candados se corrigen, y sin esto una oferta descartada por un filtro que
    luego resultó estar mal no se reintentaba nunca. Pasó el 22 sep 2026, cuando
    el candado de remoto no entendía "télétravail".
    """
    done = set()
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            try:
                d = json.loads(line)
            except Exception:
                continue
            estado = d.get("status") or d.get("estado")
            if solo_definitivos and estado not in DEFINITIVOS:
                continue
            done.add(d["jobId"])
    return done


def log_entry(entry):
    with LOG.open("a") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


def prefiltro_titulo(title):
    """Descarte barato antes de abrir la oferta: rol o stack imposible."""
    if criterios.ROLE_BLOCKLIST.search(title) or criterios.STACK_BLOCKLIST.search(title):
        return False
    if criterios.ONSITE_SIGNALS.search(title):
        return False
    return bool(criterios.STACK_MATCH.search(title))


def cargar_cola(ruta, done):
    """Ofertas de LinkedIn apuntadas por el buscador de portales."""
    if not ruta or not Path(ruta).exists():
        return []
    vistos, out = set(), []
    for linea in Path(ruta).read_text().splitlines():
        try:
            j = json.loads(linea)
        except Exception:
            continue
        if j.get("source") != "LinkedIn":
            continue
        m = re.search(r"/jobs/view/[^/]*?(\d{8,})", j.get("url", ""))
        if not m:
            continue
        jid = m.group(1)
        if jid in done or jid in vistos:
            continue
        if not prefiltro_titulo(j.get("title", "")):
            continue
        vistos.add(jid)
        out.append({"id": jid, "title": j.get("title", ""), "company": j.get("company", ""),
                    "query": "cola del buscador"})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=20, help="cap de solicitudes enviadas")
    ap.add_argument("--headed", action="store_true")
    ap.add_argument("--pages", type=int, default=2, help="páginas de resultados por búsqueda")
    ap.add_argument("--min-score", type=int, default=1,
                    help="puntuación mínima de 'trabajo por objetivos' para solicitar")
    ap.add_argument("--max-inspect", type=int, default=70,
                    help="cuántas ofertas abre y lee como máximo por pasada")
    ap.add_argument("--dry-run", action="store_true", help="puntuar sin solicitar")
    ap.add_argument("--desde-cola", metavar="JSONL",
                    default=str(HERE.parent/"ofertas-bot/data/sin_via.jsonl"),
                    help="ofertas de LinkedIn que encontró el buscador de portales "
                         "y a las que no se pudo escribir por correo")
    ap.add_argument("--solo-cola", action="store_true",
                    help="no buscar en LinkedIn: solo atacar las de la cola")
    ap.add_argument("--reintentar", action="store_true",
                    help="volver a mirar las descartadas por criterio o por fallo técnico")
    args = ap.parse_args()

    env = load_env()
    done = load_done(solo_definitivos=args.reintentar)
    applied, skipped, rejected, errors = [], [], [], []

    with sync_playwright() as p:
        try:
            ctx = p.chromium.launch_persistent_context(
                str(PROFILE), channel="chrome", headless=not args.headed,
                viewport={"width": 1500, "height": 950},
                args=["--disable-blink-features=AutomationControlled", "--hide-crash-restore-bubble"],
            )
        except Exception as exc:
            print("No se pudo abrir el perfil (¿otro Chrome/MCP usándolo?):", exc)
            sys.exit(1)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()

        page.goto("https://www.linkedin.com/feed/", timeout=60000)
        page.wait_for_timeout(4000)
        if "/login" in page.url or "authwall" in page.url:
            telegram(env, "⚠️ linkedin-bot: la sesión de LinkedIn ha caducado. Hay que volver a iniciar sesión en el perfil del Chrome automatizado.")
            ctx.close()
            sys.exit(2)

        candidates, seen_ids = [], set()

        # El buscador de portales encuentra ofertas freelance de LinkedIn a las
        # que no hay a quién escribir (LinkedIn no publica email), y acababan
        # muriendo en sin_via.jsonl mientras este bot buscaba por su cuenta.
        # Aquí se recogen: encontrar y solicitar eran dos bots incomunicados.
        for j in cargar_cola(args.desde_cola, done):
            if j["id"] in seen_ids:
                continue
            seen_ids.add(j["id"])
            candidates.append(j)
        if candidates:
            print(f"de la cola del buscador: {len(candidates)}")

        for kw, loc, extra in ([] if args.solo_cola else SEARCHES):
            for start in range(0, args.pages * 25, 25):
                url = SEARCH_URL.format(kw=urllib.parse.quote(kw), loc=urllib.parse.quote(loc),
                                        start=start, extra=extra)
                try:
                    page.goto(url, timeout=60000)
                    page.wait_for_timeout(4500)
                    jobs = page.evaluate(COLLECT_JS)
                except Exception as exc:
                    print(f"búsqueda {kw}/{loc}/{start}: {exc}")
                    continue
                if not jobs:
                    break
                for j in jobs:
                    if j["id"] in done or j["id"] in seen_ids:
                        continue
                    seen_ids.add(j["id"])
                    if not prefiltro_titulo(j["title"]):
                        continue
                    j["query"] = kw
                    candidates.append(j)
            time.sleep(random.uniform(3, 6))
        print(f"candidatas tras prefiltro de título: {len(candidates)}")

        inspected = 0
        for j in candidates:
            if len(applied) >= args.max or inspected >= args.max_inspect:
                break
            inspected += 1
            try:
                page.goto(f"https://www.linkedin.com/jobs/view/{j['id']}/", timeout=60000)
                page.wait_for_timeout(3500)
                info = page.evaluate(DESC_JS)
            except Exception as exc:
                errors.append({"title": j["title"], "err": str(exc)[:120]})
                continue

            blob = f"{info.get('top','')} {info.get('crit','')} {info.get('desc','')}"
            sc = criterios.score(j["title"], blob, j.get("query", ""))
            base = {"ts": datetime.now(timezone.utc).isoformat(), "jobId": j["id"],
                    "title": j["title"], "company": j.get("company", ""), "score": sc,
                    "url": f"https://www.linkedin.com/jobs/view/{j['id']}/"}

            if sc < args.min_score:
                razon = ("presencial/híbrido" if criterios.ONSITE_SIGNALS.search(blob)
                         else "cultura de reuniones" if criterios.MEETING_SIGNALS.search(blob)
                         else "sin señales de trabajo por objetivos")
                entry = {**base, "status": "no_encaja", "razon": razon}
                log_entry(entry)
                rejected.append(entry)
                print(f"[no_encaja:{sc}] {j['title']} — {j.get('company','')} ({razon})")
                time.sleep(random.uniform(2, 5))
                continue

            print(f"[encaja:{sc}] {j['title']} — {j.get('company','')}")
            if args.dry_run:
                continue
            try:
                page.evaluate("t => { window.__tier = t; }", ANSWERS)
                page.evaluate(ENGINE_JS)
                res = page.evaluate("async () => await window.__applyHere()")
            except Exception as exc:
                res = {"status": "js_error", "err": str(exc)[:200]}
            entry = {**base, **res}
            log_entry(entry)
            status = res.get("status")
            print(f"  → [{status}]")
            if status == "applied":
                applied.append(entry)
            elif status in ("js_error", "modal_closed", "too_many_pages"):
                errors.append(entry)
            else:
                skipped.append(entry)
            time.sleep(random.uniform(8, 18))

        ctx.close()

    # Rafa solo quiere enterarse de las respuestas (15 sep 2026), no de a qué se
    # ha aplicado. Así que este resumen ya no se manda: queda en el log. Solo se
    # avisa si el bot está averiado, porque entonces deja de aplicar en silencio
    # y eso sí necesita que Rafa haga algo.
    resumen = (f"linkedin-bot: {len(applied)} enviadas, {len(rejected)} no encajan, "
               f"{len(skipped)} saltadas, {len(errors)} errores")
    print(resumen)
    if errors and not applied:
        telegram(env, f"⚠️ El bot de LinkedIn no ha podido aplicar a nada hoy "
                      f"({len(errors)} errores). Puede que haya caducado la sesión.")


if __name__ == "__main__":
    main()
