"""Criterio único de Rafa para ofertas: por objetivos, 100% remoto, sin reuniones.

Lo usan tanto el bot de LinkedIn (auto-solicitud) como el de portales (alertas).
Regla de oro: el salario NO filtra. Filtra la forma de trabajar.

Qué buscamos:
  - Freelance / contractor / por proyecto / retainer (facturable vía Codeintime).
  - Empleo remoto pero orientado a entregables: async-first, sin dailies,
    horario flexible, equipo distribuido, autonomía.

Qué se descarta aunque pague 80k:
  - Híbrido, presencial, relocation.
  - Cultura de reuniones: dailies, ceremonias scrum, core hours amplios,
    "always available", on-call nocturno.
"""
import re

# "autónomo" solo cuenta como forma de contratación, no como adjetivo
# ("perfil autónomo", "de forma autónoma" salen en cualquier oferta de plantilla).
AUT = (r"(?:como|ser|siendo|r[ée]gimen de|alta (?:de|como)|figura de|contrato de"
       r"|modalidad|factura(?:r|s)? como|en r[ée]gimen de)\s+aut[óo]nomos?\b")

# --- señales BUENAS: trabajo por objetivos -----------------------------------
ASYNC_SIGNALS = re.compile(
    r"async[\s\-]?first|asynchronous|asincron|as[ií]ncron"
    r"|remote[\s\-]?first|fully remote|100% remote|100% remoto|totalmente remoto"
    r"|results?[\s\-]?(oriented|driven|based)|outcome[\s\-]?(based|driven|oriented)"
    r"|por objetivos|orientad[oa] a (objetivos|resultados)|by objectives"
    r"|deliverable|entregable|milestone|por proyecto|project[\s\-]?based|per project"
    r"|no meetings|few meetings|meeting[\s\-]?light|minimal meetings|sin reuniones"
    r"|flexible (hours|schedule)|horario flexible|your own hours|set your own"
    r"|autonom[ýyi]|autonom[íi]a|self[\s\-]?(directed|managed|starter)"
    r"|distributed team|equipo distribuido|work from anywhere|anywhere in the world"
    r"|freelance|freelancer|contractor|independent contractor|" + AUT + r""
    r"|retainer|part[\s\-]?time|media jornada|por horas|hourly|\bb2b\b|factura",
    re.IGNORECASE,
)

# --- señales MALAS: cultura de reuniones / presencia --------------------------
MEETING_SIGNALS = re.compile(
    r"daily stand-?up|dailies|daily meeting|reuni[óo]n diaria|reuniones diarias"
    r"|ceremonias? (scrum|[áa]giles)|scrum ceremon|sprint (planning|review|retro)"
    r"|core hours|solapamiento horario|overlap (of )?\d+\s*(h|hours)"
    r"|always available|siempre disponible|on[\s\-]?call 24|guardias"
    r"|de 9 a (18|19|6)|9 to 5|jornada completa presencial",
    re.IGNORECASE,
)

ONSITE_SIGNALS = re.compile(
    r"h[íi]brid|hybrid|presencial|on[\s\-.]?site|in[\s\-]?office|oficina en"
    r"|in[\s\-]?person|relocation|reubicaci[óo]n|mudarse|\d\s*d[íi]as? (a la semana )?en (la )?oficina"
    r"|\d\s*days? (per week )?in (the )?office",
    re.IGNORECASE,
)

# --- roles que NO interesan (nada de esto encaja con el perfil de Rafa) -------
ROLE_BLOCKLIST = re.compile(
    r"recruiter|talent acquisition|headhunt|comercial|ventas|sales\b|setter|closer"
    r"|marketing|community manager|content creator|redactor|copywriter|youtube|moderator"
    r"|\bwriter\b|\beditor\b|course (director|writer|creator)|curriculum"
    r"|profesor|docente|teacher|tutor|insegnante|academic|advisor|formador|instructor"
    r"|annotation|annotator|anotador|transcrib|encuestas?|survey|rater\b|evaluator"
    r"|thesis|tesis|\btfg\b|\btfm\b|dissertation|homework|assignment|coursework"
    r"|profit[\s\-]?shar|revenue[\s\-]?shar|equity[\s\-]?only|unpaid|sin remunerar"
    r"|\banalyst\b|analista|no experience required|sin experiencia"
    r"|designer|dise[ñn]ador|\bux\b|\bui/ux\b"
    r"|customer (support|success|service|experience)|support specialist|soporte telef"
    r"|product (manager|owner|marketing)|project manager|scrum master|\bpmo\b"
    r"|enfermer|m[ée]dic|abogad|contab|administrativ|recepcion|call ?center|teleoperador"
    r"|\bsap\b|salesforce|blue yonder|workday|servicenow|sharepoint|dynamics 365"
    r"|\bsales engineer\b|account (manager|executive)",
    re.IGNORECASE,
)

# --- stacks que Rafa no toca --------------------------------------------------
STACK_BLOCKLIST = re.compile(
    r"\bphp\b|wordpress|drupal|magento|prestashop|\bruby\b|\brails\b|\.net\b|\bc#"
    r"|\bjava\b(?!script)|spring boot|\bscala\b|\babap\b|cobol|delphi"
    r"|\bandroid\b|\bios\b|swift\b|kotlin|flutter|xamarin|unity|unreal"
    r"|golang|\bgo\b (developer|engineer)|\baem\b|adobe experience manager"
    r"|embedded|firmware|\bplc\b|\bvhdl\b|verilog|labview|\bmatlab\b"
    r"|react[\s\-]?native|ionic|cordova|robotic|mechanical|\bcad\b|solidworks|autocad",
    re.IGNORECASE,
)

# --- lo que sí sabe hacer -----------------------------------------------------
STACK_MATCH = re.compile(
    r"react|node|typescript|javascript|python|full.?stack|back.?end|front.?end"
    r"|next\.?js|express|nest|mongo|postgres|\bsql\b|fastapi|django|flask"
    r"|machine.?learning|\bml\b|\bai\b|\bia\b|llm|gpt|langchain|rag\b|agent"
    r"|computer.?vision|visi[óo]n artificial|opencv|tensorflow|pytorch"
    r"|automat|n8n|make\.com|zapier|integrac|integration|\bapi\b|scraping|bot\b"
    r"|devops|docker|kubernetes|aws|ci/?cd|software (engineer|developer)|desarrollador",
    re.IGNORECASE,
)


def score(title: str, text: str = "", tags: str = "") -> int:
    """Puntúa una oferta. >= 1 significa 'esto es lo que Rafa quiere'.

    title: título de la oferta. text: descripción (si se tiene). tags: etiquetas.
    """
    blob = f"{title} {tags} {text}"
    if ROLE_BLOCKLIST.search(title) or STACK_BLOCKLIST.search(title):
        return -99
    if ONSITE_SIGNALS.search(blob):
        return -99
    if not STACK_MATCH.search(f"{title} {tags}"):
        return -99

    pts = 0
    hits = set(m.group(0).lower() for m in ASYNC_SIGNALS.finditer(blob))
    pts += min(len(hits), 4)              # hasta 4 puntos por señales de objetivos
    # Una tarifa por hora o por día ES la señal de freelance, aunque no salga la
    # palabra: "AI Engineer | €100/hr | Remote" puntuaba 0 y se descartaba.
    # Y freelance se dice de muchas formas en Europa (ZZP, indépendant, P. IVA).
    if re.search(r"freelance|contractor|" + AUT + r"|\bb2b\b|por proyecto|project[\s\-]?based|retainer"
                 r"|\bzzp\b|ind[ée]pendant|selbst[sä]ndig|freiberuflich|partita iva|libero profession"
                 r"|[€$£]\s?\d{2,4}\s?(/|per\s)\s?(h|hr|hour|hora|day|d[ií]a|jour|tag)"
                 r"|\d{2,4}\s?[€$£]\s?(/|per\s)\s?(h|hr|hour|hora|day|d[ií]a|jour|tag)"
                 r"|\bper hour\b|\bper day\b|tarif journalier|daily rate",
                 blob, re.IGNORECASE):
        pts += 2                          # freelance pesa: es lo que puede facturar
    if MEETING_SIGNALS.search(blob):
        pts -= 3                          # cultura de reuniones: casi siempre descarta
    return pts


def quiere(title: str, text: str = "", tags: str = "", minimo: int = 1) -> bool:
    return score(title, text, tags) >= minimo


# --- región: solo Europa / mundo -------------------------------------------
EU_OK = re.compile(
    r"worldwide|anywhere|global|europe|europa|emea|\bue\b|\beu\b|\bcet\b|\butc\b|international"
    r"|spain|españa|portugal|france|francia|germany|alemania|italy|italia|netherlands|holanda"
    r"|ireland|irlanda|belgium|b[ée]lgica|poland|polonia|sweden|denmark|finland|norway|austria"
    r"|switzerland|suiza|czech|romania|greece|hungary|estonia|lithuania|latvia|bulgaria|croatia"
    r"|united kingdom|\buk\b|reino unido",
    re.IGNORECASE,
)
NON_EU = re.compile(
    r"\b(india|australia|new zealand|south korea|korea|japan|jap[óo]n|china|singapore|philippines"
    r"|vietnam|turkey|turqu[íi]a|israel|brazil|brasil|argentina|mexico|m[ée]xico|colombia|chile|peru"
    r"|canada|canad[áa]|united states|usa|u\.s\.|texas|california|new york|florida|latam|americas?"
    r"|apac|africa|nigeria|kenya|egypt|pakistan|indonesia|thailand|malaysia|emiratos|\buae\b)\b",
    re.IGNORECASE,
)


def region_ok(location: str) -> bool:
    """True si la oferta es compatible con vivir en España."""
    if not location:
        return True
    if EU_OK.search(location):
        return True
    return not NON_EU.search(location)


# ---------------------------------------------------------------------------
# Carriles (sept 2026): separar el encargo freelance del empleo de plantilla.
#
# El problema que resolvía esto: el scoring de arriba premia señales de
# "remoto/flexible" que casi cualquier oferta de plantilla cumple, así que
# llegaban "Senior DevOps" y "Head of Engineering" en vez de encargos.
# Ahora hay dos carriles y se avisa distinto de cada uno.
# ---------------------------------------------------------------------------

# Señal DURA de encargo. Va en dos niveles a propósito: el título y las
# etiquetas son cortos y fiables, la descripción son 9.000 caracteres donde
# "budget" o "contract" salen en cualquier oferta de plantilla. Buscar ahí lo
# mismo etiquetaba "Head of Engineering" como encargo.
FREELANCE_HARD = re.compile(                     # título y etiquetas
    r"freelance|freelancer|contractor|" + AUT + r"|self[\s\-]?employed"
    r"|\bb2b\b|por proyecto|project[\s\-]?based|per[\s\-]?project|fixed[\s\-]?price|precio cerrado"
    r"|retainer|iguala|\bgig\b|\bc2c\b|corp[\s\-]?to[\s\-]?corp"
    r"|contract (role|position|basis|work)|contrato mercantil"
    r"|hourly rate|por horas|\$\d+\s*/\s*(h|hour|hora)|€\s*\d+\s*/\s*(h|hora)",
    re.IGNORECASE,
)
FREELANCE_CUERPO = re.compile(                   # descripción: solo lo inequívoco
    r"freelance|freelancer|independent contractor|as a contractor|" + AUT + r""
    r"|\bb2b\b|\bc2c\b|corp[\s\-]?to[\s\-]?corp|\b1099\b"
    r"|por proyecto|project[\s\-]?based|fixed[\s\-]?price|precio cerrado|retainer"
    r"|contrato mercantil|contract basis|hourly rate",
    re.IGNORECASE,
)

# Presupuestos que no compensan ni siendo barato: moneda de carrera a la baja.
MONEDA_OK = re.compile(r"\b(USD|EUR|GBP|CAD|AUD|CHF)\b", re.IGNORECASE)


def presupuesto(texto):
    """Saca (minimo, moneda, por_hora) de un texto tipo '(Budget: $250 - $750 USD)'.

    Devuelve (None, "", False) si no encuentra presupuesto. Freelancer.com lo
    mete siempre al final de la descripción; otras fuentes no lo traen.
    """
    m = re.search(
        r"budget\s*:?\s*[^\d]{0,4}([\d.,]+)\s*(?:-|–|a|to)?\s*[^\d]{0,4}([\d.,]+)?\s*([A-Z]{3})?"
        r"(\s*/\s*(?:hr?|hour|hora))?",
        texto or "", re.IGNORECASE)
    if not m:
        return None, "", False
    try:
        low = float(m.group(1).replace(".", "").replace(",", ""))
    except ValueError:
        return None, "", False
    return low, (m.group(3) or "").upper(), bool(m.group(4))


def presupuesto_ok(texto, min_proyecto=100, min_hora=15):
    """True si el encargo no es de los de 10 $. Si no publica presupuesto, pasa."""
    low, moneda, por_hora = presupuesto(texto)
    if low is None:
        return True                       # sin dato: que decida Rafa
    if moneda and not MONEDA_OK.search(moneda):
        return False                      # INR, PKR y compañía: no compensa
    return low >= (min_hora if por_hora else min_proyecto)


def carril(title, text="", tags="", marketplace=False):
    """'freelance' | 'empleo' | None (descartada).

    marketplace=True para fuentes que SOLO publican encargos (Freelancer.com,
    el hilo de HN): ahí no hace falta buscar la palabra, lo es por definición.
    """
    if score(title, text, tags) == -99:   # blocklists, presencial o fuera de stack
        return None
    # En un marketplace las etiquetas las pone quien contrata y son fiables: si
    # el encargo pide Android, Unity o PHP, no es para Rafa aunque el título calle.
    if marketplace and (STACK_BLOCKLIST.search(tags) or ROLE_BLOCKLIST.search(tags)):
        return None
    if marketplace:
        return "freelance"
    if FREELANCE_HARD.search(f"{title} {tags}") or FREELANCE_CUERPO.search(text or ""):
        return "freelance"
    return "empleo"
