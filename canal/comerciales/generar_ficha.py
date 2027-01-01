"""Genera Preparacion-*.pdf y Apuntes-*.docx de un candidato.

Uso: python3 generar_ficha.py datos_candidato.py
El fichero de datos define las variables que se leen abajo (ver Alejandra-Bernues/datos.py).
"""
import copy, os, subprocess, sys, runpy
import docx
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AZUL = RGBColor(0x0E, 0x72, 0xB2)
AQUI = os.path.dirname(os.path.abspath(__file__))
D = runpy.run_path(sys.argv[1])
carpeta = os.path.join(AQUI, D['carpeta'])
slug = D['carpeta']


def sombrear(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def linea_inferior(p):
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement('w:pBdr'); bot = OxmlElement('w:bottom')
    for k, v in (('val', 'single'), ('sz', '6'), ('space', '4'), ('color', '0E72B2')):
        bot.set(qn('w:' + k), v)
    b.append(bot); pPr.append(b)


def titulo_seccion(doc, texto):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(14); p.paragraph_format.space_after = Pt(4)
    r = p.add_run(texto); r.bold = True; r.font.size = Pt(12.5); r.font.color.rgb = AZUL
    p.paragraph_format.keep_with_next = True


def vinetas(doc, items):
    for t in items:
        p = doc.add_paragraph(t, style='List Bullet'); p.paragraph_format.space_after = Pt(2)


def cita(doc, texto):
    p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.8)
    r = p.add_run(texto); r.italic = True


def preguntas(doc, prefijo, lista):
    t = doc.add_table(rows=0, cols=2); t.autofit = False
    t.columns[0].width = Cm(1.2); t.columns[1].width = Cm(15.4)
    for i, q in enumerate(lista, 1):
        c = t.add_row().cells
        c[0].width = Cm(1.2); c[1].width = Cm(15.4)
        r = c[0].paragraphs[0].add_run(f'{prefijo}{i}'); r.bold = True; r.font.color.rgb = AZUL
        c[1].paragraphs[0].add_run(q)


# ---------- Preparación ----------
doc = docx.Document()
st = doc.styles['Normal']; st.font.name = 'Noto Sans'; st.font.size = Pt(10.5)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2)
p = doc.add_paragraph(); r = p.add_run(D['nombre']); r.font.size = Pt(22); r.font.color.rgb = AZUL
linea_inferior(p)
p = doc.add_paragraph(); r = p.add_run(D['cita']); r.bold = True

if D.get('linkedin'):
    titulo_seccion(doc, 'Respuestas en LinkedIn')
    t = doc.add_table(rows=0, cols=2); t.style = 'Table Grid'
for q, a in D.get('linkedin', []):
    c = t.add_row().cells; c[0].text = q; c[0].width = Cm(9); c[1].width = Cm(7.5)
    c[1].paragraphs[0].add_run(a).bold = True; sombrear(c[0], 'EAF3FA')

titulo_seccion(doc, '1. Por qué puede interesar'); vinetas(doc, D['por_que'])
titulo_seccion(doc, '2. Cómo presentarnos'); cita(doc, D['presentacion'])
titulo_seccion(doc, '3. El trato'); vinetas(doc, D['trato'])
titulo_seccion(doc, '4. Cómo se le paga'); vinetas(doc, D['pago'])
titulo_seccion(doc, '5. Reunión semanal'); cita(doc, D['reunion'])
doc.add_paragraph(D['reunion_nota'])
titulo_seccion(doc, f"6. Cómo trabaja: el experto es {D['el_ella']}")
doc.add_paragraph(D['t_intro'])
preguntas(doc, 'T', D['T'])
doc.add_paragraph(D['t_nota'])
titulo_seccion(doc, '7. Preguntas clave'); doc.add_paragraph('P1 y P2 son las dos preguntas principales: hazlas siempre.')
preguntas(doc, 'P', D['P'])
titulo_seccion(doc, '8. Largo plazo')
doc.add_paragraph(D['l_intro'])
preguntas(doc, 'L', D['L'])
titulo_seccion(doc, '9. Cierre'); cita(doc, D['cierre'])
p = doc.add_paragraph(); p.add_run('Mala señal: ').bold = True; p.add_run(D['mala_senal'])

tmp = os.path.join(carpeta, f'Preparacion-{slug}.docx')
doc.save(tmp)
subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', carpeta, tmp],
               check=True, capture_output=True)
os.remove(tmp)

# ---------- Apuntes (a partir del Word de otro candidato) ----------
ap = docx.Document(os.path.join(AQUI, 'Pedro-Latorre', 'Apuntes-Pedro-Latorre.docx'))
ap.paragraphs[0].runs[0].text = f"Apuntes: {D['nombre']}"
for r in ap.paragraphs[0].runs[1:]: r.text = ''
tabla = ap.tables[0]
filas = D['T'] + D['P'] + D['L'] + ['¿Acepta la reunión semanal? ¿Qué día?']
modelo = tabla.rows[1]._tr
while len(tabla.rows) - 1 < len(filas):
    tabla._tbl.append(copy.deepcopy(modelo))
while len(tabla.rows) - 1 > len(filas):
    tabla._tbl.remove(tabla.rows[-1]._tr)
for fila, texto in zip(tabla.rows[1:], filas):
    par = fila.cells[0].paragraphs[0]
    par.runs[0].text = texto
    for r in par.runs[1:]: r.text = ''
ap.save(os.path.join(carpeta, f'Apuntes-{slug}.docx'))
print('OK', carpeta)
