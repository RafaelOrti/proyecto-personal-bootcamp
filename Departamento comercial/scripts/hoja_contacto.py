"""Hoja de contacto de un PDF para revisarlo de un vistazo.
Uso: python3 hoja_contacto.py fichero.pdf salida.png [dpi=30] [primera-última]"""
import sys, subprocess, tempfile, glob
from PIL import Image
pdf, out = sys.argv[1], sys.argv[2]
dpi = sys.argv[3] if len(sys.argv) > 3 else '30'
rng = sys.argv[4].split('-') if len(sys.argv) > 4 else None
with tempfile.TemporaryDirectory() as d:
    cmd = ['pdftoppm', '-r', dpi, '-png'] + (['-f', rng[0], '-l', rng[1]] if rng else [])
    subprocess.run(cmd + [pdf, f'{d}/p'], check=True)
    ims = [Image.open(f) for f in sorted(glob.glob(f'{d}/p*.png'))]
    w, h = ims[0].size; cols = 4; rows = (len(ims) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (w + 6), rows * (h + 6)), 'gray')
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
    sheet.save(out)
print(out, len(ims))
