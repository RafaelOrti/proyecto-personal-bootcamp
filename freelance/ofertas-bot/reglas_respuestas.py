"""Reglas para decidir si un correo es una RESPUESTA que merece avisar.

Compartidas por el vigilante IMAP (checker.py, inservible con Zoho Free) y por
el que lee el webmail con navegador (checker_web.py), que es el que funciona.
"""
import re

RESPUESTA = re.compile(
    r"^re:|^rv:|^fwd:|tu candidatura|su candidatura|your application|tu solicitud"
    r"|application (for|to|received|status|update)|candidatura|propuesta de colaboraci"
    r"|entrevista|interview|call|llamada|videollamada|reuni[óo]n"
    r"|disponibilidad|availability|next steps?|siguientes pasos|hablamos"
    r"|prueba t[ée]cnica|technical (test|challenge|interview)|code challenge"
    r"|tarifa|rate|presupuesto|propuesta|offer letter|oferta econ[óo]mica"
    r"|nos gustar[íi]a|we(\'| a)?d like|me gustar[íi]a|encantar[íi]a"
    r"|shortlist|seleccionad|contratar|hire|onboarding|colabora",
    re.IGNORECASE,
)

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

# Ni respuestas ni nada que hacer: maquinaria, avisos y correo comercial entrante.
IGNORAR = re.compile(
    r"noreply|no-reply|donotreply|newsletter|unsubscribe|notifications?@"
    r"|mailer-daemon|postmaster|digest|alerta|job alert|nuevas ofertas|new jobs"
    r"|zoho team|zohoaccounts|datafeed|undelivered mail|sign-?in to your"
    r"|reset password|otp for your|verification code"
    # spam comercial entrante: agencias que le venden a Codeintime, no respuestas
    r"|discovery calls?|expand your agency|grow your (agency|business|revenue)"
    r"|lead gen|we help (companies|agencies|businesses)|book(ing)? (more )?(calls|meetings)"
    r"|appointment setting|cold email|seo services|guest post|backlink",
    re.IGNORECASE,
)


def clasificar(remitente, asunto, escritos=()):
    """(avisar, etiqueta). `escritos`: direcciones a las que mandamos candidatura."""
    blob = f"{asunto} {remitente}"
    direccion = next(iter(re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", remitente.lower())), "")
    contestacion = direccion and direccion in escritos

    if not contestacion:
        if IGNORAR.search(remitente) or IGNORAR.search(asunto):
            return False, ""
        if not RESPUESTA.search(blob):
            return False, ""
    if RECHAZO.search(blob):
        return False, "rechazo"
    return True, ("contestación a una candidatura" if contestacion else "posible respuesta")
