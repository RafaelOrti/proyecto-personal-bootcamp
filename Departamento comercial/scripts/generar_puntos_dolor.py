"""Genera el documento «Puntos de dolor» de cada herramienta: HTML fuente y PDF, junto al
dossier comercial de cada proyecto (la ruta sale de herramientas.py).

Uso: python3 generar_puntos_dolor.py [--lang en|de|fr|it] [Herramienta ...]     (sin argumentos, todas)

Con --lang, los textos salen de puntos_dolor_datos_<lang>.py (mismo formato que el español; solo
las claves que se pintan) y el PDF se llama <Herramienta>-puntos-de-dolor-<lang>.pdf. Las fuentes
no se traducen.

El contenido está en puntos_dolor_datos.py (un bloque por herramienta) y las fuentes en
puntos_dolor_fuentes.py. Cada cifra lleva su fuente con {fuente:clave}; la lista de fuentes del
documento se numera sola en el orden en que aparecen. Después de generar, ejecuta
montar_carpetas.py para que el PDF llegue a las carpetas de los comerciales.
"""
import html, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from herramientas import TOOLS, DOLOR, BANCA_HERR
import importlib
from puntos_dolor_fuentes import FUENTES

# Rótulos fijos de la plantilla, por idioma
ROT = {
    'es': dict(pie='Puntos de dolor · Uso interno del comercial', guia='Guía para el comercial', eyebrow='Puntos de dolor',
               s1='A quién se le vende', th=('Dónde', 'Decide (firma)', 'Lo usa cada día'),
               s2='Los {n} puntos de dolor', s2sub='en sus palabras · lo que cuesta · lo que hace {nombre}',
               cuesta='Lo que le cuesta', resuelve='Cómo lo resuelve {nombre}',
               s3='Preguntas para descubrir el dolor', s3sub='primera reunión: pregunta y escucha',
               s4='Objeciones típicas y qué responder', s5='El cliente ideal', senales='Señales de que {nombre} le encaja',
               s6='Fuentes', cierre='Datos consultados en octubre de 2026.'),
    'en': dict(pie='Pain points · For internal sales use', guia='Sales guide', eyebrow='Pain points',
               s1='Who you sell to', th=('Where', 'Decides (signs)', 'Uses it every day'),
               s2='The {n} pain points', s2sub='in their words · what it costs them · what {nombre} does',
               cuesta='What it costs them', resuelve='How {nombre} solves it',
               s3='Questions to uncover the pain', s3sub='first meeting: ask and listen',
               s4='Typical objections and how to answer', s5='The ideal customer', senales='Signs that {nombre} is a fit',
               s6='Sources', cierre='Data consulted in October 2026. Sources are cited in their original language.'),
    'de': dict(pie='Pain Points · Interne Vertriebsunterlage', guia='Leitfaden für den Vertrieb', eyebrow='Pain Points',
               s1='Wem Sie verkaufen', th=('Wo', 'Entscheidet (unterschreibt)', 'Nutzt es täglich'),
               s2='Die {n} Pain Points', s2sub='in ihren Worten · was es kostet · was {nombre} tut',
               cuesta='Was es ihn kostet', resuelve='Wie {nombre} es löst',
               s3='Fragen, um den Schmerz aufzudecken', s3sub='erstes Gespräch: fragen und zuhören',
               s4='Typische Einwände und Antworten', s5='Der ideale Kunde', senales='Signale, dass {nombre} passt',
               s6='Quellen', cierre='Daten abgerufen im Oktober 2026. Quellen in Originalsprache.'),
    'fr': dict(pie='Points de douleur · Usage interne commercial', guia='Guide pour le commercial', eyebrow='Points de douleur',
               s1='À qui vendre', th=('Où', 'Décide (signe)', 'L’utilise au quotidien'),
               s2='Les {n} points de douleur', s2sub='avec leurs mots · ce que ça coûte · ce que fait {nombre}',
               cuesta='Ce que ça lui coûte', resuelve='Comment {nombre} le résout',
               s3='Questions pour faire émerger le besoin', s3sub='premier rendez-vous : questionner et écouter',
               s4='Objections fréquentes et réponses', s5='Le client idéal', senales='Signes que {nombre} lui correspond',
               s6='Sources', cierre='Données consultées en octobre 2026. Sources citées dans leur langue d’origine.'),
    'it': dict(pie='Punti critici · Uso interno commerciale', guia='Guida per il commerciale', eyebrow='Punti critici',
               s1='A chi si vende', th=('Dove', 'Decide (firma)', 'Lo usa ogni giorno'),
               s2='I {n} punti critici', s2sub='con le sue parole · quanto gli costa · cosa fa {nombre}',
               cuesta='Quanto gli costa', resuelve='Come lo risolve {nombre}',
               s3='Domande per far emergere il problema', s3sub='primo incontro: chiedi e ascolta',
               s4='Obiezioni tipiche e cosa rispondere', s5='Il cliente ideale', senales='Segnali che {nombre} fa al caso suo',
               s6='Fonti', cierre='Dati consultati a ottobre 2026. Fonti citate in lingua originale.'),
}
# Logotipos con texto en español: versión por idioma
LOGO_TXT = {
    'Formacion': {'en': 'Training', 'de': 'Weiterbildung', 'fr': 'Formation', 'it': 'Formazione'},
    'Test-MiFID': {},
    'Informe-de-costes': {'en': 'Ex-post cost report', 'de': 'Ex-post-Kostenbericht', 'fr': 'Rapport ex post des coûts', 'it': 'Rendiconto ex post dei costi'},
}
LANG = 'es'
DOC = {}


def cargar(lang):
    global LANG, DOC
    LANG = lang
    DOC = importlib.import_module('puntos_dolor_datos' if lang == 'es' else f'puntos_dolor_datos_{lang}').DOC

CHROME = next((c for c in ('google-chrome', 'google-chrome-stable', 'chromium') if subprocess.run(['which', c], capture_output=True).returncode == 0), None)
GF = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Familjen+Grotesk:wght@500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=IBM+Plex+Sans:wght@500;600;700&display=swap'
MI = 'https://fonts.googleapis.com/icon?family=Material+Icons+Round'

# ------------------------------------------------------------------ marcas
# Colores, tipografía y logotipo de cada producto, copiados de su dossier comercial.
def _mark(icono, fondo):
    return (f'<span class="mark" style="background:{fondo}"><span class="mi">{icono}</span></span>')

MARCAS = {
    'Inspecheck': dict(font='Inter', ink='#0F2B3D', brand='#0369A1', brand2='#075985', soft='#D6ECFA', softer='#F0F8FE', bg='#F3F6F9', line='#E0E8EF', muted='#56677A', hi='#7DD3FC',
        dark='radial-gradient(120% 90% at 85% 0%, #0B5A8A 0%, #0F2B3D 60%, #071A26 100%)',
        logo='<svg class="logo" viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="14" fill="#0369a1"/><rect x="14" y="13" width="30" height="38" rx="5" fill="none" stroke="#fff" stroke-width="4.5"/><path d="M21 33l6 6 12-13" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="47" cy="47" r="9" fill="#38bdf8" stroke="#0369a1" stroke-width="3"/></svg><span>Inspe<b>check</b></span>'),
    'Inspecheck-Auto': dict(font='IBM Plex Sans', ink='#17252B', brand='#134E5E', brand2='#0E3C48', soft='#D9EBEE', softer='#F1F7F8', bg='#F4F6F6', line='#E1E8E9', muted='#5A6A70', hi='#F2A541',
        dark='radial-gradient(120% 90% at 85% 0%, #1D6474 0%, #17252B 60%, #0A1619 100%)',
        logo='<svg class="logo" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="#134E5E"/><circle cx="28" cy="28" r="15" fill="none" stroke="#fff" stroke-width="5"/><path d="M39 39 L50 50" stroke="#F2A541" stroke-width="7" stroke-linecap="round"/><path d="M21 28.5 L26.5 34 L35.5 23" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Inspecheck <b>Auto</b></span>'),
    'Synchronex': dict(font='Plus Jakarta Sans', ink='#141D31', brand='#2F4A7F', brand2='#1F2C47', soft='#DCE5F5', softer='#EEF3FB', bg='#F4F6FA', line='#E2E7F0', muted='#56607A', hi='#8FB8FF',
        dark='radial-gradient(120% 90% at 85% 0%, #2F4A7F 0%, #141D31 60%, #0B1120 100%)',
        logo='<svg class="logo" viewBox="0 0 32 32"><path d="M16 2.5 27.5 6.8v8.4c0 7.2-4.9 12.6-11.5 14.6C9.4 27.8 4.5 22.4 4.5 15.2V6.8z" fill="#2B4170" stroke="#5B79B3" stroke-width="1"/><path d="M10.6 14.6a5.6 5.6 0 0 1 9.6-3.4" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round"/><path d="M21 7.9v3.9h-3.9" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/><path d="M21.4 17.4a5.6 5.6 0 0 1-9.6 3.4" fill="none" stroke="#8FB8FF" stroke-width="2.3" stroke-linecap="round"/><path d="M11 24.1v-3.9h3.9" fill="none" stroke="#8FB8FF" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Synchronex</span>'),
    'Contalia': dict(font='Plus Jakarta Sans', ink='#0F1B33', brand='#2563C9', brand2='#1D4FA3', soft='#DBE7FB', softer='#EFF5FF', bg='#F4F6FA', line='#E2E7EF', muted='#56627A', hi='#8DB8FF',
        dark='radial-gradient(120% 90% at 85% 0%, #1D4FA3 0%, #0F1B33 60%, #08101F 100%)',
        logo='<svg class="logo" viewBox="0 0 40 40"><rect width="40" height="40" rx="10" fill="#2563C9"/><path d="M12 9h12l6 6v16a2 2 0 0 1-2 2H12a2 2 0 0 1-2-2V11a2 2 0 0 1 2-2z" fill="#fff" opacity=".95"/><path d="M24 9v6h6" fill="#BCD2F5"/><path d="M14.5 23.5l3.5 3.5 7-7.5" fill="none" stroke="#2563C9" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Contalia<b> AI</b></span>'),
    'Sensobox': dict(font='Plus Jakarta Sans', ink='#141034', brand='#4F46E5', brand2='#3730A3', soft='#E0E7FF', softer='#EEF2FF', bg='#F5F5FB', line='#E4E4F0', muted='#5A5C7A', hi='#A5B4FC',
        dark='radial-gradient(120% 90% at 85% 0%, #3730A3 0%, #141034 60%, #0B0920 100%)',
        logo='<svg class="logo" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#4F46E5"/><path d="M16 7.5 24 12v8l-8 4.5L8 20v-8z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/><path d="M8.4 12.2 16 16.5l7.6-4.3M16 16.5v8" fill="none" stroke="#A5B4FC" stroke-width="2" stroke-linejoin="round"/></svg><span>Sensobox</span>'),
    'Formacion': dict(font='Plus Jakarta Sans', ink='#0A1726', brand='#E4532D', brand2='#B83F1F', soft='#FDE1D7', softer='#FFF4EF', bg='#F5F6F8', line='#E4E7EC', muted='#566273', hi='#FF9A7D',
        dark='radial-gradient(120% 90% at 85% 0%, #7A2E1A 0%, #0A1726 60%, #060E18 100%)',
        logo='<svg class="logo" viewBox="0 0 40 40"><rect width="40" height="40" rx="11" fill="#F0623C"/><text x="20" y="28.5" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-weight="800" font-size="23" fill="#fff">C</text></svg><span>Conectian <b style="font-weight:500;opacity:.75">Formación</b></span>'),
    'Cesto': dict(font='Inter', ink='#17201a', brand='#1f7a3d', brand2='#12321d', soft='#e9f5ec', softer='#f4faf6', bg='#f5f6f4', line='#e3e7e1', muted='#6c7670', hi='#8fd3a5',
        dark='radial-gradient(120% 90% at 85% 0%, #1f7a3d 0%, #12321d 60%, #0a1d11 100%)',
        logo=_mark('shopping_basket', '#2f9a52') + '<span>Cesto</span>'),
    'Portal-Doc': dict(font='Plus Jakarta Sans', ink='#0B2230', brand='#0F766E', brand2='#115E59', soft='#CCFBF1', softer='#F0FDFA', bg='#F4F7F6', line='#E3EAE8', muted='#5B6B73', hi='#5EEAD4',
        dark='radial-gradient(120% 90% at 85% 0%, #134E4A 0%, #0B2230 60%, #071821 100%)',
        logo='<svg class="logo" viewBox="0 0 64 64"><rect width="64" height="64" rx="18" fill="#0F766E"/><path d="M20 44V20h13a9 9 0 0 1 0 18h-6" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="42" cy="44" r="4" fill="#5EEAD4"/></svg><span>Portal Doc</span>'),
    'Sentia': dict(font='Plus Jakarta Sans', ink='#17241d', brand='#5e8c76', brand2='#3d6b55', soft='#e2efe7', softer='#f3f8f5', bg='#f5f8f6', line='#e1e8e3', muted='#5f6e66', hi='#a3dbbd',
        dark='linear-gradient(165deg, #0e1d16 0%, #173025 60%, #1d3a2d 100%)',
        logo=_mark('favorite_border', 'linear-gradient(135deg, #8db3a0, #5e8c76)') + '<span>Sentia</span>'),
    'Llamadas': dict(font='Plus Jakarta Sans', ink='#15131f', brand='#6d3cf0', brand2='#5a2bd8', soft='#ece6ff', softer='#f6f3ff', bg='#f7f6fb', line='#e6e4ee', muted='#5f5c74', hi='#bba6ff',
        dark='linear-gradient(165deg, #08070e 0%, #15112a 55%, #1b1642 100%)',
        logo=_mark('phone_in_talk', 'linear-gradient(135deg, #7c3aed, #3b82f6)') + '<span>Llamadas <b>AI</b></span>'),
    'Archivo': dict(font='Plus Jakarta Sans', ink='#16161f', brand='#7c5cf6', brand2='#5d3fe0', soft='#eee9ff', softer='#f7f5ff', bg='#f7f7fa', line='#e5e5ec', muted='#5f5f72', hi='#b9a5fb',
        dark='linear-gradient(165deg, #0a0b10 0%, #13141d 55%, #1b1930 100%)',
        logo=_mark('inventory_2', 'linear-gradient(135deg, #8b5cf6, #6d4ee6)') + '<span>Archivo</span>'),
    'Enlace-Fiscal': dict(font='Familjen Grotesk', ink='#1D1B19', brand='#9E2A2B', brand2='#7A1F20', soft='#F3DCDC', softer='#FBEFEF', bg='#F7F4EE', line='#E2DBCE', muted='#6B655C', hi='#E8A3A4',
        dark='radial-gradient(120% 90% at 85% 0%, #5A1F20 0%, #1D1B19 60%, #121110 100%)',
        logo='<svg class="logo" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#9E2A2B"/><rect x="9" y="24" width="24" height="16" rx="8" fill="none" stroke="#F7F4EE" stroke-width="4.5"/><rect x="24" y="24" width="24" height="16" rx="8" fill="none" stroke="#F7F4EE" stroke-width="4.5"/><circle cx="54" cy="32" r="5" fill="#6EA0F5"/></svg><span>Enlace Fiscal</span>'),
}
# Banca: usan dossier.css de productos/ (Inter Display y el color de cada producto)
_BANCA_ACC = {
    'teal': dict(brand='#0D9488', brand2='#0F766E', soft='#E6F7F5', softer='#F3FBFA', line2='#CCEFEB', hi='#5EEAD4', rgb='20, 184, 166'),
    'indigo': dict(brand='#4F46E5', brand2='#4338CA', soft='#EEF0FF', softer='#F6F7FF', line2='#DADDFE', hi='#A5B4FC', rgb='99, 102, 241'),
    'amber': dict(brand='#D97706', brand2='#B45309', soft='#FFF7E6', softer='#FFFBF2', line2='#FDECC8', hi='#FCD34D', rgb='245, 158, 11'),
}
for herr, acc, logo in (('Advisa', 'teal', '<img class="logo-img" src="img/advisa-logo-white.svg" alt="Advisa">'),
                        ('Test-MiFID', 'teal', '<img class="logo" src="img/advisa-mark.svg" alt=""><span>Test MiFID</span>'),
                        ('Informe-de-costes', 'teal', '<img class="logo" src="img/advisa-mark.svg" alt=""><span>Informe ex-post de costes</span>'),
                        ('Compilo', 'indigo', '<img class="logo-img" src="img/compilo-logo-white.svg" alt="Compilo">'),
                        ('Fondia', 'amber', '<img class="logo-img" src="img/fondia-logo-white.svg" alt="Fondia">')):
    MARCAS[herr] = dict(font='Inter Display', ink='#0B1F3A', bg='#F5F7FA', line='#E3E8EF', muted='#5B6B7F', banca=True,
                        dark=f'radial-gradient(120% 90% at 88% -5%, rgba({_BANCA_ACC[acc]["rgb"]}, .38) 0%, rgba({_BANCA_ACC[acc]["rgb"]}, 0) 45%), linear-gradient(160deg, #0B1F3A 0%, #102A4C 60%, #0A1A31 100%)',
                        logo=logo, **_BANCA_ACC[acc])

CSS = r"""
@page { size: A4; margin: 15mm 15mm 14mm;
  @bottom-left { content: "%(pie)s"; font: 600 7.2pt Inter, sans-serif; color: #94A0AE; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 600 7.2pt Inter, sans-serif; color: #94A0AE; } }
:root { --ink: %(ink)s; --brand: %(brand)s; --brand2: %(brand2)s; --soft: %(soft)s; --softer: %(softer)s; --bg: %(bg)s; --line: %(line)s; --muted: %(muted)s; --hi: %(hi)s;
  --ok: #15803D; --ok-bg: #ECFDF3; --ok-line: #BBF7D0; --ko: #B42318; --ko-bg: #FEF3F2; --ko-line: #FECDCA; --amber-bg: #FFF8E6; --amber-line: #F6DFA4; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #fff; }
body { font-family: Inter, 'Helvetica Neue', Arial, sans-serif; color: var(--ink); font-size: 9.3pt; line-height: 1.45; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3, .wm { font-family: '%(font)s', Inter, sans-serif; letter-spacing: -0.02em; }
a { color: var(--brand2); text-decoration: none; word-break: break-all; }
.mi { font-family: 'Material Icons Round'; font-style: normal; font-weight: normal; font-size: 15px; line-height: 1; display: inline-block; -webkit-font-feature-settings: 'liga'; font-feature-settings: 'liga'; }

.hero { background: %(dark)s; color: #fff; border-radius: 5mm; padding: 8mm 10mm 7.5mm; margin-bottom: 5mm; }
.brandrow { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6mm; }
.wm { display: flex; align-items: center; gap: 2.6mm; font-weight: 800; font-size: 13pt; color: #fff; }
.wm b { color: var(--hi); font-weight: 800; }
.logo { width: 7.5mm; height: 7.5mm; flex: none; }
.logo-img { height: 7mm; display: block; }
.mark { width: 7.5mm; height: 7.5mm; border-radius: 2mm; display: grid; place-items: center; color: #fff; flex: none; }
.mark .mi { font-size: 17px; }
.tag { font-size: 7.4pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: rgba(255,255,255,.6); }
.eyebrow { display: inline-block; font-size: 7.6pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: var(--hi); border: 1px solid rgba(255,255,255,.22); background: rgba(255,255,255,.07); padding: 3px 9px; border-radius: 99px; }
h1, .hero h1 { font-size: 21pt; line-height: 1.12; font-weight: 800; margin: 3.5mm 0 3mm; color: #fff; }
h1 em { font-style: normal; color: var(--hi); }
.hero .lead { font-size: 10.4pt; color: rgba(255,255,255,.78); max-width: 165mm; }

h2 { font-size: 13.5pt; font-weight: 800; margin: 5.2mm 0 2.6mm; display: flex; align-items: center; gap: 2.5mm; break-after: avoid; }
h2 .n { display: inline-grid; place-items: center; width: 6.5mm; height: 6.5mm; border-radius: 50%%; background: var(--brand); color: #fff; font: 700 8.5pt Inter, sans-serif; letter-spacing: 0; }
h2 .sub { font: 500 8.6pt Inter, sans-serif; color: var(--muted); letter-spacing: 0; margin-left: auto; }
h3 { font-size: 10.6pt; font-weight: 700; }
.muted { color: var(--muted); }
sup.f { font-size: 6.4pt; font-weight: 700; color: var(--brand2); margin-left: .3mm; }

table.quien { width: 100%%; border-collapse: separate; border-spacing: 0; border: .3mm solid var(--line); border-radius: 3mm; overflow: hidden; font-size: 8.7pt; }
table.quien th { background: var(--softer); color: var(--brand2); text-align: left; font-size: 7.2pt; text-transform: uppercase; letter-spacing: .1em; padding: 2mm 3mm; border-bottom: .3mm solid var(--line); }
table.quien td { padding: 2mm 3mm; vertical-align: top; border-top: .3mm solid var(--line); }
table.quien tr:nth-child(2) td { border-top: 0; }
table.quien td:first-child { font-weight: 700; width: 36mm; }
.nota { font-size: 8.4pt; color: var(--muted); margin-top: 2mm; }

.dolor { border: .3mm solid var(--line); border-radius: 3.5mm; margin-bottom: 2.6mm; break-inside: avoid; overflow: hidden; }
.dolor .cab { display: flex; gap: 3mm; align-items: baseline; padding: 2.8mm 4mm 2.2mm; background: var(--softer); border-bottom: .3mm solid var(--line); }
.dolor .cab .k { flex: none; font: 800 9pt Inter, sans-serif; color: #fff; background: var(--brand); border-radius: 1.6mm; padding: .4mm 1.8mm; }
.dolor .cab h3 { flex: 1; }
.dolor .voz { font-style: italic; color: var(--brand2); font-weight: 500; padding: 2.2mm 4mm 0; }
.dolor .filas { display: grid; grid-template-columns: 1fr 1fr; gap: 0 5mm; padding: 1.8mm 4mm 2.6mm; }
.dolor .lbl { font-size: 6.9pt; font-weight: 800; text-transform: uppercase; letter-spacing: .12em; margin-bottom: .6mm; }
.dolor .cuesta .lbl { color: var(--ko); }
.dolor .resuelve .lbl { color: var(--ok); }
.dolor p { font-size: 8.8pt; }

.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.box { border: .3mm solid var(--line); border-radius: 3.5mm; padding: 3.5mm 4mm; break-inside: avoid; }
ul.l { list-style: none; }
ul.l li { position: relative; padding-left: 4.5mm; margin-bottom: 1.4mm; font-size: 8.8pt; }
ul.l li::before { content: ''; position: absolute; left: .5mm; top: 1.7mm; width: 1.6mm; height: 1.6mm; border-radius: 50%%; background: var(--brand); }
ol.preg { list-style: none; counter-reset: q; columns: 2; column-gap: 6mm; }
ol.preg li { counter-increment: q; position: relative; padding-left: 6mm; margin-bottom: 1.8mm; break-inside: avoid; font-size: 8.9pt; }
ol.preg li::before { content: counter(q); position: absolute; left: 0; top: .2mm; width: 4.3mm; height: 4.3mm; border-radius: 50%%; background: var(--soft); color: var(--brand2); font: 800 6.8pt/4.3mm Inter, sans-serif; text-align: center; }
.obj { break-inside: avoid; display: grid; grid-template-columns: 58mm 1fr; gap: 4mm; padding: 2.2mm 0; border-top: .3mm solid var(--line); font-size: 8.8pt; }
.obj:first-of-type { border-top: 0; }
.obj b { color: var(--ink); }
.ok { background: var(--ok-bg); border-color: var(--ok-line); }
.ok h3 { color: var(--ok); }
.ok ul.l li::before { background: var(--ok); }
.ko { background: var(--ko-bg); border-color: var(--ko-line); }
.ko h3 { color: var(--ko); }
.ko ul.l li::before { background: var(--ko); }
.box h3 { margin-bottom: 2mm; font-size: 9.8pt; }
.ojo { background: var(--amber-bg); border: .3mm solid var(--amber-line); border-radius: 3.5mm; padding: 3mm 4mm; margin-top: 4mm; break-inside: avoid; }
.ojo h3 { color: #92400E; font-size: 9.6pt; margin-bottom: 1.5mm; }
.ojo ul.l li::before { background: #D97706; }
ol.fuentes { padding-left: 5mm; font-size: 7.1pt; line-height: 1.35; color: var(--muted); }
ol.fuentes li { margin-bottom: .8mm; break-inside: avoid; }
ol.fuentes li b { color: var(--ink); font-weight: 600; }
.cierre { margin: -1mm 0 2.5mm; font-size: 7.8pt; color: var(--muted); break-after: avoid; }
"""


def esc(s):
    return html.escape(s, quote=False)


class Citas:
    """Sustituye {fuente:clave} por su número; numera en orden de aparición."""
    def __init__(self):
        self.orden = []

    def __call__(self, texto):
        def rep(m):
            nums = []
            for clave in m.group(1).split(','):
                clave = clave.strip()
                if clave not in FUENTES:
                    raise KeyError(f'Fuente desconocida: {clave}')
                if clave not in self.orden:
                    self.orden.append(clave)
                nums.append(str(self.orden.index(clave) + 1))
            return f'<sup class="f">[{",".join(nums)}]</sup>'
        t = esc(texto)
        t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
        return re.sub(r'\{fuente:([^}]+)\}', rep, t)


def construir(herr):
    d, m = DOC[herr], dict(MARCAS[herr])
    R = ROT[LANG]
    if LANG != 'es' and LANG in LOGO_TXT.get(herr, {}):
        m['logo'] = m['logo'].replace({'Formacion': 'Formación', 'Informe-de-costes': 'Informe ex-post de costes'}[herr], LOGO_TXT[herr][LANG])
    c = Citas()
    nombre = d['nombre']
    pie = f'{nombre} · {R["pie"]} · Codeintime'
    css = CSS % dict(m, pie=pie.replace('"', ''))
    out = [f'<!doctype html><html lang="{LANG}"><head><meta charset="utf-8">',
           f'<title>{esc(nombre)} · {R["eyebrow"]}</title>',
           '<!-- Generado por empresa/Departamento comercial/scripts/generar_puntos_dolor.py: no editar a mano -->',
           '<meta name="viewport" content="width=device-width, initial-scale=1">']
    if m.get('banca'):
        out.append('<link rel="stylesheet" href="dossier.css">')
    out += [f'<link href="{GF}" rel="stylesheet">', f'<link href="{MI}" rel="stylesheet">', f'<style>{css}</style></head><body>']

    # Portada
    out.append(f'''<section class="hero"><div class="brandrow"><span class="wm">{m["logo"]}</span><span class="tag">{R["guia"]}</span></div>
<span class="eyebrow">{R["eyebrow"]}</span>
<h1>{d["titulo"]}</h1>
<p class="lead">{c(d["lead"])}</p></section>''')

    # 1. A quién
    out.append(f'<h2><span class="n">1</span>{R["s1"]}</h2>')
    out.append('<table class="quien"><tr>' + ''.join(f'<th>{x}</th>' for x in R['th']) + '</tr>')
    for sector, decide, usa in d['quien']:
        out.append(f'<tr><td>{c(sector)}</td><td>{c(decide)}</td><td>{c(usa)}</td></tr>')
    out.append('</table>')

    # 2. Dolores
    out.append(f'<h2><span class="n">2</span>{R["s2"].format(n=len(d["dolores"]))}<span class="sub">{R["s2sub"].format(nombre=esc(nombre))}</span></h2>')
    for i, p in enumerate(d['dolores'], 1):
        out.append(f'''<div class="dolor"><div class="cab"><span class="k">{i}</span><h3>{c(p["t"])}</h3></div>
<p class="voz">{c(p["voz"])}</p>
<div class="filas"><div class="cuesta"><div class="lbl">{R["cuesta"]}</div><p>{c(p["cuesta"])}</p></div>
<div class="resuelve"><div class="lbl">{R["resuelve"].format(nombre=esc(nombre))}</div><p>{c(p["resuelve"])}</p></div></div></div>''')

    # 3. Preguntas
    out.append(f'<h2><span class="n">3</span>{R["s3"]}<span class="sub">{R["s3sub"]}</span></h2><ol class="preg">')
    out += [f'<li>{c(q)}</li>' for q in d['preguntas']]
    out.append('</ol>')

    # 4. Objeciones
    out.append(f'<h2><span class="n">4</span>{R["s4"]}</h2><div class="box">')
    for o, r in d['objeciones']:
        out.append(f'<div class="obj"><b>{c(o)}</b><span>{c(r)}</span></div>')
    out.append('</div>')

    # 5. Señales
    out.append(f'<h2><span class="n">5</span>{R["s5"]}</h2>')
    out.append(f'<div class="box ok"><h3>{R["senales"].format(nombre=esc(nombre))}</h3><ul class="l">' + ''.join(f'<li>{c(x)}</li>' for x in d['buenas']) + '</ul></div>')

    # 6. Fuentes
    out.append(f'<h2><span class="n">6</span>{R["s6"]}</h2>')
    out.append(f'<p class="cierre">{R["cierre"].format(nombre=esc(nombre))}</p>')
    out.append('<ol class="fuentes">')
    for clave in c.orden:
        titulo, org, url = FUENTES[clave]
        out.append(f'<li><b>{esc(titulo)}</b>. {esc(org)}. <a href="{html.escape(url)}">{esc(url)}</a></li>')
    out.append('</ol>')
    out.append('</body></html>')
    return '\n'.join(out)


def rutas(herr):
    """(html fuente, pdf) junto al dossier del proyecto."""
    suf = '' if LANG == 'es' else f'-{LANG}'
    pdf = DOLOR[herr][:-4] + suf + '.pdf'
    carpeta = os.path.dirname(TOOLS[herr][3])
    if herr in BANCA_HERR:
        fuente = os.path.join(os.path.dirname(carpeta), f'{herr.lower()}-puntos-de-dolor{suf}.html')  # productos/, al lado de dossier.css
    elif os.path.isdir(os.path.join(carpeta, 'fuente')):
        fuente = os.path.join(carpeta, 'fuente', f'puntos-de-dolor{suf}.html')
    else:
        fuente = os.path.join(carpeta, f'puntos-de-dolor{suf}.html')
    return fuente, pdf


def imprimir(fuente, pdf):
    with tempfile.TemporaryDirectory() as perfil:
        subprocess.run([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                        f'--user-data-dir={perfil}', '--virtual-time-budget=10000', '--run-all-compositor-stages-before-draw',
                        f'--print-to-pdf={pdf}', 'file://' + fuente], check=True, capture_output=True)
    paginas = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
    return re.search(r'Pages:\s+(\d+)', paginas).group(1)


if __name__ == '__main__':
    args = sys.argv[1:]
    lang = 'es'
    if '--lang' in args:
        i = args.index('--lang')
        lang = args[i + 1]
        del args[i:i + 2]
    cargar(lang)
    lista = args or list(DOC)
    for herr in lista:
        fuente, pdf = rutas(herr)
        with open(fuente, 'w') as f:
            f.write(construir(herr))
        os.makedirs(os.path.dirname(pdf), exist_ok=True)
        print(f'{herr}: {imprimir(fuente, pdf)} págs → {pdf}')
