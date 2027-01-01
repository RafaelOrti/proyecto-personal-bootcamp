"""Reuniones: grabación y transcripción en el propio equipo, gratis, listas para /presupuesto.

Graba con ffmpeg el micrófono y lo que suena por los altavoces (vale para Meet, Zoom, Teams o una llamada
en manos libres). Transcribe con faster-whisper (código abierto, sin enviar el audio a nadie); se instala
con ./install.sh --reuniones y el modelo se descarga la primera vez.
"""
import datetime as dt
import re
import shutil
import subprocess
import unicodedata
from pathlib import Path

from .base import ARCHIVO, avisar
from .nube import subir


def transcribir(grabacion, modelo="small"):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise SystemExit("Falta faster-whisper: ./install.sh --reuniones")
    origen = Path(grabacion)
    print(f"  Transcribiendo {origen.name} con el modelo «{modelo}» (en este equipo)…")
    segmentos, info = WhisperModel(modelo, device="auto", compute_type="int8").transcribe(
        str(origen), language="es", vad_filter=True)
    lineas = [f"[{int(s.start // 60):02d}:{int(s.start % 60):02d}] {s.text.strip()}" for s in segmentos]
    destino = ARCHIVO / "reuniones" / f"{dt.date.today().isoformat()}-{origen.stem}.txt"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text("\n".join(lineas), encoding="utf-8")
    subir(silencioso=True)
    print(f"  {len(lineas)} frases · {info.duration / 60:.0f} min → {destino}")
    avisar(f"🎙️ Reunión transcrita: {origen.name} ({info.duration / 60:.0f} min). Siguiente: /presupuesto {destino}")
    return destino


def grabar(nombre, minutos=None):
    """Graba hasta Ctrl+C (o los minutos indicados), guarda el audio en reuniones/ y lo transcribe."""
    if not shutil.which("ffmpeg"):
        raise SystemExit("Falta ffmpeg: sudo apt install ffmpeg")
    plano = unicodedata.normalize("NFKD", nombre).encode("ascii", "ignore").decode().lower()
    slug = re.sub(r"[^a-z0-9]+", "-", plano).strip("-") or "reunion"
    destino = ARCHIVO / "reuniones" / f"{dt.datetime.now():%Y-%m-%d-%H%M}-{slug}.mp3"
    destino.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
           "-f", "pulse", "-i", "default", "-f", "pulse", "-i", "@DEFAULT_MONITOR@",
           "-filter_complex", "amix=inputs=2:duration=longest", "-ac", "1", "-ar", "16000", "-b:a", "48k"]
    if minutos:
        cmd += ["-t", str(int(minutos * 60))]
    print("  🔴 Grabando micrófono y altavoces. Avisa al empezar de que la reunión se graba.")
    print("     Para terminar: Ctrl+C" + (f" (o se para sola a los {minutos} min)" if minutos else ""))
    proc = subprocess.Popen(cmd + [str(destino)])
    try:
        proc.wait()
    except KeyboardInterrupt:
        proc.wait()   # ffmpeg recibe el mismo Ctrl+C y cierra el archivo bien
    if not destino.exists() or destino.stat().st_size < 1000:
        raise SystemExit("No se ha grabado nada: revisa el micrófono.")
    print(f"  Audio: {destino}")
    subir(silencioso=True)
    try:
        import faster_whisper  # noqa: F401
    except ImportError:
        avisar(f"🎙️ Reunión grabada: {destino.name}. Para transcribirla: ./install.sh --reuniones y ./empresa transcribir")
        return destino
    return transcribir(destino)


# --- grabación automática desde el calendario ----------------------------------------------

def _eventos(fuente):
    """Lee un calendario .ics (enlace privado de Zoho o Google Calendar, o un archivo)."""
    import urllib.request
    if fuente.startswith(("http://", "https://", "webcal://")):
        with urllib.request.urlopen(fuente.replace("webcal://", "https://"), timeout=20) as r:
            return r.read()
    return Path(fuente).expanduser().read_bytes()


def _participa(evento, filtros):
    """¿Está en la reunión algún email de la empresa (@dominio) o de los añadidos?"""
    correos = [str(a).lower().removeprefix("mailto:") for a in
               (evento.get("attendee") if isinstance(evento.get("attendee"), list) else [evento.get("attendee")])
               if a] + [str(evento.get("organizer") or "").lower().removeprefix("mailto:")]
    return any(c and (c.endswith(f) if f.startswith("@") else c == f) for c in correos for f in filtros)


def vigilar(bucle=False):
    """Arranca la grabación cuando empieza una reunión del calendario con la empresa dentro."""
    import time
    import icalendar
    import recurring_ical_events
    import yaml
    from .base import config, guardar, leer
    cfg = (config().get("reuniones") or {})
    fuentes, filtros = cfg.get("calendarios") or [], [f.lower() for f in cfg.get("emails") or []]
    if not fuentes or not filtros:
        raise SystemExit("Pon en config.local.yaml → reuniones: calendarios (enlace .ics) y emails (@dominio o direcciones)")
    margen = float(cfg.get("margen_minutos", 5))
    (ARCHIVO / "reuniones").mkdir(parents=True, exist_ok=True)
    while True:
        ahora = dt.datetime.now().astimezone()
        grabadas = leer("reuniones_grabadas")
        for fuente in fuentes:
            try:
                cal = icalendar.Calendar.from_ical(_eventos(fuente))
            except Exception as e:
                print(f"  No se puede leer el calendario: {e}")
                continue
            for ev in recurring_ical_events.of(cal).between(ahora - dt.timedelta(minutes=1), ahora + dt.timedelta(minutes=1)):
                ini, fin = ev.get("dtstart").dt, ev.get("dtend").dt
                if not isinstance(ini, dt.datetime) or not _participa(ev, filtros):
                    continue   # los eventos de día entero no son reuniones
                clave = f"{ev.get('uid')}@{ini.isoformat()}"
                if clave in grabadas or not (ini - dt.timedelta(minutes=1) <= ahora < fin):
                    continue
                titulo = str(ev.get("summary") or "reunion")
                minutos = (fin - ahora).total_seconds() / 60 + margen
                subprocess.Popen([str(Path(__file__).resolve().parents[2] / "empresa"), "grabar", titulo,
                                  "--minutos", f"{minutos:.1f}"], start_new_session=True,
                                 stdout=open(ARCHIVO / "reuniones" / "grabaciones.log", "a"), stderr=subprocess.STDOUT)
                grabadas.append(clave)
                guardar("reuniones_grabadas", grabadas)
                if shutil.which("notify-send"):
                    subprocess.run(["notify-send", "🔴 Grabando reunión", f"{titulo}\nAvisa al empezar de que se graba."])
                print(f"  🔴 {titulo}: grabando {minutos:.0f} min")
        if not bucle:
            return
        time.sleep(30)
