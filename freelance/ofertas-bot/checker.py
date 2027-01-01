#!/usr/bin/env python3
"""Vigila el Gmail de Rafa y avisa por Telegram SOLO de las RESPUESTAS.

Rafa no quiere ofertas para aplicar él (15 sep 2026): los bots aplican solos y
esto es lo único que le llega. Por eso aquí no se reenvía cualquier correo de
plataforma, sino lo que de verdad es una respuesta a una candidatura:

  1. viene de alguien a quien escribimos (candidaturas_enviadas.jsonl),
  2. o es un "Re:" a nuestro asunto de candidatura,
  3. o es una plataforma freelance hablando de una oportunidad concreta,
  4. o trae señales claras de respuesta ("tu candidatura", "interview"…).

Y se separa lo accionable del rechazo automático: los rechazos no despiertan a
nadie, se cuentan y salen en el resumen diario. Las 253 candidaturas que ya
había mandado el bot de LinkedIn no avisaban de nada porque esto no corría.
"""
import email
import email.header
import imaplib
import json
import os
import re
import time
import urllib.parse
import urllib.request

def _credenciales():
    """Buzón a vigilar: el de Codeintime (Zoho) si está configurado, si no Gmail.

    Zoho se eligió el 15 sep 2026 para no depender de una app password de
    Google: su SMTP ya funcionaba. Requiere activar IMAP en el panel de Zoho
    (Ajustes → Correo → IMAP), que viene desactivado de fábrica.
    """
    pass_file = os.environ.get("IMAP_PASS_FILE")
    user = os.environ.get("IMAP_USER")
    if user and pass_file and os.path.exists(pass_file):
        with open(pass_file) as fh:
            return os.environ.get("IMAP_HOST", "imap.zoho.eu"), user, fh.read().strip()
    return "imap.gmail.com", os.environ["GMAIL_USER"], os.environ["GMAIL_APP_PASSWORD"]


IMAP_HOST, GMAIL_USER, GMAIL_APP_PASSWORD = _credenciales()
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
POLL_SECONDS = int(os.environ.get("POLL_SECONDS", "300"))
STATE_FILE = os.environ.get("STATE_FILE", "/data/state.json")
SENT_FILE = os.environ.get("SENT_FILE", "/data/candidaturas_enviadas.jsonl")
RESPUESTAS_FILE = os.environ.get("RESPUESTAS_FILE", "/data/respuestas.jsonl")

# remitentes que interesan → etiqueta bonita
PLATFORMS = {
    # plataformas freelance (trabajo por objetivos por definición)
    "malt.es": "Malt", "malt.com": "Malt",
    "shakersworks.com": "Shakers",
    "lemon.io": "Lemon.io",
    "gun.io": "Gun.io",
    "contra.com": "Contra",
    "freelancermap": "freelancermap",
    "toptal.com": "Toptal",
    "upwork.com": "Upwork",
    "fiverr.com": "Fiverr",
    "workana.com": "Workana",
    "twago.com": "twago",
    "codeable.io": "Codeable",
    "braintrust.com": "Braintrust",
    "usebraintrust.com": "Braintrust",
    "turing.com": "Turing",
    "arc.dev": "Arc.dev",
    "andela.com": "Andela",
    "a.team": "A.Team",
    "wellfound.com": "Wellfound",
    "angel.co": "Wellfound",
    "remote.com": "Remote.com",
    "deel.com": "Deel",
    # bolsas de empleo remoto
    "linkedin.com": "LinkedIn",
    "weworkremotely.com": "We Work Remotely",
    "remoteok.com": "RemoteOK",
    "remotive.com": "Remotive",
    "himalayas.app": "Himalayas",
    "jobicy.com": "Jobicy",
    "workingnomads.com": "Working Nomads",
    "infojobs.net": "InfoJobs",
    "tecnoempleo.com": "Tecnoempleo",
}

# palabras que sugieren oferta/proyecto (si no, se ignora el correo, p. ej. newsletters)
KEYWORDS = re.compile(
    r"proyecto|project|oportunidad|opportunit|oferta|offer|mission|misi[oó]n"
    r"|match|invitaci[oó]n|invitation|job|puesto|role|reto|propuesta|proposal"
    r"|interested|interesado|contact|verif|confirm|welcome|bienvenid",
    re.IGNORECASE,
)

# Alguien contesta a una candidatura: esto sí merece despertar a Rafa.
RESPUESTA = re.compile(
    r"^re:|^rv:|^fwd:|tu candidatura|su candidatura|your application|tu solicitud"
    r"|application (for|to|received|status|update)|candidatura"
    r"|entrevista|interview|call|llamada|videollamada|reuni[óo]n"
    r"|disponibilidad|availability|next steps?|siguientes pasos|hablamos"
    r"|prueba t[ée]cnica|technical (test|challenge|interview)|code challenge"
    r"|tarifa|rate|presupuesto|propuesta|offer letter|oferta econ[óo]mica"
    r"|nos gustar[íi]a|we(\'| a)?d like|me gustar[íi]a|encantar[íi]a"
    r"|shortlist|seleccionad|contratar|hire|onboarding",
    re.IGNORECASE,
)

# Rechazo automático: se cuenta, no se avisa. No hay nada que hacer con ello.
RECHAZO = re.compile(
    r"no (hemos |te |le )?(seguir|continuar|avanzar)|no continuamos"
    r"|unfortunately|desafortunadamente|lamentamos|we regret|regretfully"
    r"|not (moving|move) forward|not (be )?(proceeding|selected|a match|a fit)"
    r"|no ha sido selecc|no encaja|otro candidato|another candidate"
    r"|hemos decidido no|decided not to|position (has been )?(filled|closed)"
    r"|vacante (cubierta|cerrada)|proceso (cerrado|finalizado)"
    r"|keep your (cv|resume|profile) on file|te mantendremos en",
    re.IGNORECASE,
)

# Nada de esto es una respuesta: es la maquinaria del propio envío.
IGNORAR = re.compile(
    r"noreply|no-reply|donotreply|newsletter|unsubscribe|notifications?@"
    r"|mailer-daemon|postmaster|digest|alerta|job alert|nuevas ofertas|new jobs",
    re.IGNORECASE,
)


def destinatarios_escritos():
    """Emails a los que hemos mandado candidatura: si contestan, es respuesta."""
    out = set()
    try:
        with open(SENT_FILE) as fh:
            for line in fh:
                try:
                    out.add(json.loads(line)["email"].lower().strip())
                except Exception:
                    pass
    except FileNotFoundError:
        pass
    return out


def cuerpo_email(msg):
    """Primeros caracteres del texto, para poder distinguir rechazo de interés."""
    try:
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    return part.get_payload(decode=True).decode(
                        part.get_content_charset() or "utf-8", "replace")[:2000]
            return ""
        return msg.get_payload(decode=True).decode(
            msg.get_content_charset() or "utf-8", "replace")[:2000]
    except Exception:
        return ""


def clasificar(sender, subject, cuerpo, escritos):
    """(avisar, etiqueta) para un correo entrante."""
    low_sender = sender.lower()
    direccion = next(iter(re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", low_sender)), "")
    blob = f"{subject} {cuerpo}"

    contestacion = direccion in escritos
    plataforma = next((tag for dom, tag in PLATFORMS.items() if dom in low_sender), None)

    # una respuesta de alguien a quien escribimos vale aunque el asunto sea raro
    if not contestacion:
        if IGNORAR.search(low_sender) or IGNORAR.search(subject):
            return False, ""
        if not (RESPUESTA.search(blob) or (plataforma and KEYWORDS.search(blob))):
            return False, ""

    if RECHAZO.search(blob):
        return False, "rechazo"
    return True, (plataforma or "respuesta directa")


def decode(value):
    if not value:
        return ""
    parts = email.header.decode_header(value)
    out = ""
    for text, enc in parts:
        out += text.decode(enc or "utf-8", "replace") if isinstance(text, bytes) else text
    return out


def telegram_send(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = urllib.parse.urlencode(
        {"chat_id": TELEGRAM_CHAT_ID, "text": text, "disable_web_page_preview": "true"}
    ).encode()
    urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=30).read()


def load_state():
    try:
        with open(STATE_FILE) as fh:
            return json.load(fh)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"last_uid": 0}


def save_state(state):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w") as fh:
        json.dump(state, fh)


def anotar_respuesta(registro):
    os.makedirs(os.path.dirname(RESPUESTAS_FILE) or ".", exist_ok=True)
    with open(RESPUESTAS_FILE, "a") as fh:
        fh.write(json.dumps(registro, ensure_ascii=False) + "\n")


def check_once(state):
    escritos = destinatarios_escritos()
    box = imaplib.IMAP4_SSL(IMAP_HOST)
    try:
        box.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        box.select("INBOX", readonly=True)
        last = state["last_uid"]
        _, data = box.uid("search", None, f"UID {last + 1}:*")
        uids = [int(u) for u in (data[0].split() if data and data[0] else []) if int(u) > last]
        for uid in sorted(uids):
            # el cuerpo hace falta para separar "nos interesa" de un "no" automático
            _, msg_data = box.uid("fetch", str(uid), "(BODY.PEEK[])")
            raw = b"".join(p[1] for p in msg_data if isinstance(p, tuple))
            msg = email.message_from_bytes(raw)
            sender = decode(msg.get("From", ""))
            subject = decode(msg.get("Subject", ""))
            cuerpo = cuerpo_email(msg)

            avisar, etiqueta = clasificar(sender, subject, cuerpo, escritos)
            if etiqueta == "rechazo":
                state["rechazos"] = state.get("rechazos", 0) + 1
            elif avisar:
                extracto = " ".join(cuerpo.split())[:400]
                telegram_send(f"📬 TE HAN RESPONDIDO · {etiqueta}\n"
                              f"{subject}\n(de: {sender})\n\n{extracto}")
                anotar_respuesta({"ts": time.time(), "de": sender, "asunto": subject,
                                  "etiqueta": etiqueta, "extracto": extracto})
            state["last_uid"] = uid
            save_state(state)
        resumen_diario(state)
    finally:
        try:
            box.logout()
        except Exception:
            pass


def resumen_diario(state):
    """Una línea al día con lo que no merece aviso: rechazos y actividad."""
    hoy = time.strftime("%Y-%m-%d")
    if state.get("resumen_dia") == hoy:
        return
    if state.get("resumen_dia"):                 # no en el primer arranque
        rech = state.get("rechazos", 0)
        if rech:
            telegram_send(f"📊 Ayer: {rech} respuestas negativas (no hacen falta acciones).")
    state["resumen_dia"] = hoy
    state["rechazos"] = 0
    save_state(state)


def main():
    state = load_state()
    # primera pasada: no reenviar el histórico, solo situarse en el último correo
    if state["last_uid"] == 0:
        box = imaplib.IMAP4_SSL(IMAP_HOST)
        box.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        box.select("INBOX", readonly=True)
        _, data = box.uid("search", None, "ALL")
        uids = data[0].split() if data and data[0] else []
        state["last_uid"] = int(uids[-1]) if uids else 0
        save_state(state)
        box.logout()
        telegram_send("🤖 Vigilante de respuestas activo. A partir de ahora solo te escribo "
                      "cuando alguien CONTESTE a una candidatura. Los rechazos automáticos no "
                      "te despiertan: salen contados en un resumen diario.")
    while True:
        try:
            check_once(state)
        except imaplib.IMAP4.error as exc:
            if "enable imap" in str(exc).lower():
                print("IMAP desactivado en Zoho: actívalo en Ajustes → Correo → IMAP "
                      "(y en la consola de administración si lo pide).", flush=True)
            else:
                print("imap:", exc, flush=True)
        except Exception as exc:  # red caída, timeout… seguir intentando
            print("error:", exc, flush=True)
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
