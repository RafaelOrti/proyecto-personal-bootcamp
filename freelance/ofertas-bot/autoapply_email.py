#!/usr/bin/env python3
"""Envía la candidatura por email a las ofertas que dejó en cola jobboards.py.

Muchos portales (We Work Remotely, RemoteOK, bolsas pequeñas) publican un email
de contacto en la descripción. Este script escribe a ese email con el pitch de
trabajo por objetivos y el CV adjunto, y avisa por Telegram de lo enviado.

Sale desde el correo de Codeintime (Zoho), no desde el Gmail personal: encaja
con que factura vía la LLC y evita depender de una app password de Google.

Config en .env: SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS_FILE.
Si no están, cae al Gmail de siempre (GMAIL_USER/GMAIL_APP_PASSWORD).
Sin ninguna de las dos no envía nada: deja la cola intacta y lo dice.

Uso:
  python3 autoapply_email.py            # envía lo pendiente (máx. MAX_EMAILS)
  python3 autoapply_email.py --dry-run  # enseña qué enviaría
"""
import argparse
import json
import os
import re
import smtplib
import ssl
import sys
import time
import urllib.parse
import urllib.request
from email.message import EmailMessage
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUEUE_FILE = Path(os.environ.get("QUEUE_FILE", HERE / "data/candidaturas_pendientes.jsonl"))
SENT_FILE = Path(os.environ.get("SENT_FILE", HERE / "data/candidaturas_enviadas.jsonl"))
CV = Path(os.environ.get("CV_PATH", "/home/rafa/empresa/freelance/RAFAELORIOLORTICARRIOCV.pdf"))
MAX_EMAILS = int(os.environ.get("MAX_EMAILS", "6"))

# no escribir a direcciones que no son de candidatura
BAD_EMAIL = re.compile(r"noreply|no-reply|newsletter|unsubscribe|support@|privacy|legal|abuse|"
                       r"example\.com|sentry|wixpress|mailer", re.IGNORECASE)

# Sale desde rafael.oriol@codeintime.com y solo para encargos freelance, así
# que el tono es el de una empresa que se ofrece para el proyecto, no el de un
# candidato pidiendo un empleo (16 sep 2026).
ASUNTO = "Disponible para {title} — desarrollo full stack, 100% remoto"
ASUNTO_GENERICO = "Disponible para vuestro proyecto — desarrollo full stack, 100% remoto"
ASUNTO_EN = "Available for {title} — full stack development, fully remote"
ASUNTO_EN_GENERICO = "Available for your project — full stack development, fully remote"

# Los títulos de Hacker News son el texto del comentario entero, no un puesto.
# Sin limpiarlos el asunto sale "Candidatura — SEEKING FREELANCER | SWITZERLAND
# | REMOTE www..." y el correo parece spam, con el dominio de Codeintime de por
# medio. Si no se puede sacar un puesto decente, mejor un asunto genérico.
RUIDO_TITULO = re.compile(r"seeking freelancer|seeking work|who is hiring|^\W+", re.IGNORECASE)
PUESTO = re.compile(
    r"\b((?:senior |lead |principal |staff |full[\s-]?stack |backend |frontend |python |react "
    r"|node|javascript|typescript|ai |ml |devops )*"
    r"(?:developer|engineer|programmer|desarrollador|ingenier[oa]|architect|consultant))\b",
    re.IGNORECASE,
)


def titulo_limpio(j):
    """Un puesto presentable para el asunto, o '' si no se puede sacar."""
    bruto = (j.get("title") or "").strip()
    if j.get("source") == "HN" or RUIDO_TITULO.search(bruto):
        for trozo in re.split(r"[|\n•·]", bruto):
            trozo = trozo.strip()
            if RUIDO_TITULO.search(trozo) or len(trozo) < 5:
                continue
            m = PUESTO.search(trozo)
            if m:
                return m.group(1).strip()
        m = PUESTO.search(bruto)
        return m.group(1).strip() if m else ""
    return bruto[:90]
CUERPO = """Hola,

Os escribo por {title}{en_empresa}. Me puedo encargar.

Soy Rafael Oriol Orticarrio, desarrollador full stack con 8 años de experiencia
en React, Node y TypeScript, además de Python e IA (LLMs, visión artificial).
Trabajo a través de mi empresa, Codeintime, así que va todo facturado.

Trabajo 100% en remoto y por entregables: acordamos alcance y plazos, os voy
enseñando avances y los cumplo con autonomía, sin necesidad de reuniones diarias.

Os dejo mi perfil adjunto. Si os encaja, decidme y concretamos presupuesto.

Un saludo,
Rafael Oriol Orticarrio
Codeintime
{email} · +34 634 629 900
github.com/RafaelOrti · codeintime.com
"""


CUERPO_EN = """Hi,

I am writing about {title}{en_empresa}. I can take it on.

I am Rafael Oriol Orticarrio, a full stack developer with 8 years of experience
in React, Node and TypeScript, plus Python and AI (LLMs, computer vision). I work
through my own company, Codeintime, so everything is properly invoiced.

I work fully remotely and by deliverables: we agree on scope and deadlines, I
show you progress as I go, and I meet them autonomously, with no need for daily
meetings.

My profile is attached. If it looks like a fit, let me know and we can work out
the budget.

Best regards,
Rafael Oriol Orticarrio
Codeintime
{email} · +34 634 629 900
github.com/RafaelOrti · codeintime.com
"""

# Señales de que la oferta está escrita en español. Sin esto se escribiría en
# castellano a Supabase o a una empresa suiza, que es tirar la candidatura.
ES = re.compile(r"\b(buscamos|empresa|desarrollador|experiencia|conocimientos|salario"
                r"|tecnolog[íi]as|equipo|puesto|ofrecemos|requisitos|a[ñn]os|trabajo"
                r"|remoto|jornada|espa[ñn]a|valorable|imprescindible)\b", re.IGNORECASE)
EN = re.compile(r"\b(we|you|our|the|and|for|with|are|is|have|looking|experience"
                r"|team|role|remote|work|years|please|about)\b", re.IGNORECASE)


def en_espanol(j):
    """True si conviene escribir en castellano."""
    blob = f"{j.get('title','')} {j.get('resumen','')}"
    return len(ES.findall(blob)) > len(EN.findall(blob))


def load_env():
    env = dict(os.environ)
    envfile = HERE / ".env"
    if envfile.exists():
        for line in envfile.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip())
                env[k.strip()] = v.strip()
    return env


def credenciales(env):
    """(usuario, clave, host, puerto). Zoho de Codeintime si está configurado."""
    pass_file = env.get("SMTP_PASS_FILE")
    user = env.get("SMTP_USER")
    if user and pass_file and Path(pass_file).exists():
        return (user, Path(pass_file).read_text().strip(),
                env.get("SMTP_HOST", "smtp.zoho.eu"), int(env.get("SMTP_PORT", "465")))
    return (env.get("GMAIL_USER"), env.get("GMAIL_APP_PASSWORD"), "smtp.gmail.com", 465)


def telegram(env, text):
    try:
        data = urllib.parse.urlencode({"chat_id": env["TELEGRAM_CHAT_ID"], "text": text,
                                       "disable_web_page_preview": "true"}).encode()
        urllib.request.urlopen(urllib.request.Request(
            f"https://api.telegram.org/bot{env['TELEGRAM_TOKEN']}/sendMessage", data=data), timeout=30).read()
    except Exception as exc:
        print("telegram:", exc)


# Puestos atados a un país donde Rafa no puede trabajar. Se comprueba aquí, en
# el último paso, porque colándose por cualquier fuente acabábamos escribiendo a
# ofertas con "Legal to work in the US".
SOLO_FUERA = re.compile(
    r"\b(us|u\.s\.|usa|united states|canada|latam|apac|india|brazil|australia)"
    r"[\s\-]?(only|based|citizens?|residents?|work authorization)"
    r"|legal to work in the (us|u\.s\.|united states)"
    r"|must be (located |based )?in the (us|u\.s\.|united states)"
    r"|authorized to work in the (us|u\.s\.|united states)"
    r"|\((?:us|u\.s\.|usa) only\)|remote \((?:us|u\.s\.|usa)\)",
    re.IGNORECASE,
)


def ya_enviadas():
    """Direcciones escritas y dominios escritos en los últimos 30 días.

    Lo del dominio es por los alias: a center.app se le escribió como
    omar+hn-contractor@ y volvió a salir como omar+hn@, que es la misma persona.
    """
    correos, dominios = set(), set()
    limite = time.time() - 30 * 24 * 3600
    if SENT_FILE.exists():
        for line in SENT_FILE.read_text().splitlines():
            try:
                d = json.loads(line)
                em = d["email"].lower()
                correos.add(em)
                if d.get("ts", 0) > limite:
                    dominios.add(em.split("@")[-1])
            except Exception:
                pass
    return correos, dominios


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    env = load_env()

    if not QUEUE_FILE.exists():
        print("no hay cola de candidaturas todavía")
        return
    pendientes = []
    for line in QUEUE_FILE.read_text().splitlines():
        try:
            pendientes.append(json.loads(line))
        except Exception:
            pass
    hechas, dominios = ya_enviadas()
    pendientes = [j for j in pendientes
                  if j.get("email") and j["email"].lower() not in hechas
                  and j["email"].lower().split("@")[-1] not in dominios
                  and not BAD_EMAIL.search(j["email"])
                  and not SOLO_FUERA.search(f"{j.get('title','')} {j.get('resumen','')}")
                  ][:MAX_EMAILS]
    if not pendientes:
        print("nada pendiente de enviar")
        return

    user, pwd, host, port = credenciales(env)
    if args.dry_run or not (user and pwd):
        for j in pendientes:
            t = titulo_limpio(j)
            print(f"[{'dry-run' if args.dry_run else 'SIN CREDENCIAL'}] → {j['email']}\n"
                  f"     asunto: {ASUNTO.format(title=t) if t else ASUNTO_GENERICO}")
        if not (user and pwd):
            print("\nFalta GMAIL_USER / GMAIL_APP_PASSWORD en .env: la cola se queda intacta.")
        return
    if not CV.exists():
        print(f"no encuentro el CV en {CV}")
        sys.exit(1)

    cv_bytes = CV.read_bytes()
    enviados = []
    ctx = ssl.create_default_context()
    with smtplib.SMTP_SSL(host, port, context=ctx) as smtp:
        smtp.login(user, pwd)
        for j in pendientes:
            msg = EmailMessage()
            msg["From"] = user
            msg["To"] = j["email"]
            titulo = titulo_limpio(j)
            empresa = j.get("company") or ""
            if empresa in ("?", "Hacker News", "cliente directo"):
                empresa = ""
            if en_espanol(j):
                msg["Subject"] = ASUNTO.format(title=titulo) if titulo else ASUNTO_GENERICO
                msg.set_content(CUERPO.format(
                    title=f"la oferta de {titulo}" if titulo else "la oferta que habéis publicado",
                    en_empresa=f" en {empresa}" if empresa else "", email=user))
            else:
                msg["Subject"] = ASUNTO_EN.format(title=titulo) if titulo else ASUNTO_EN_GENERICO
                msg.set_content(CUERPO_EN.format(
                    title=f"the {titulo} role" if titulo else "the role you posted",
                    en_empresa=f" at {empresa}" if empresa else "", email=user))
            msg.add_attachment(cv_bytes, maintype="application", subtype="pdf",
                               filename="CV-Rafael-Oriol-Orticarrio.pdf")
            try:
                smtp.send_message(msg)
                enviados.append(j)
                SENT_FILE.parent.mkdir(parents=True, exist_ok=True)
                with SENT_FILE.open("a") as fh:
                    fh.write(json.dumps({"ts": time.time(), "email": j["email"],
                                         "title": j["title"], "company": j["company"],
                                         "url": j["url"]}, ensure_ascii=False) + "\n")
                print(f"enviado → {j['email']}  {j['title']}")
            except Exception as exc:
                print(f"fallo con {j['email']}: {exc}")
            time.sleep(4)

    if enviados and env.get("TELEGRAM_TOKEN"):
        lines = [f"📧 {len(enviados)} candidaturas enviadas por email:"]
        lines += [f"• {j['title']} — {j['company']} → {j['email']}" for j in enviados]
        telegram(env, "\n".join(lines))


if __name__ == "__main__":
    main()
