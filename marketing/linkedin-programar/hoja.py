# hoja de contactos para revisar imágenes: hoja.py <salida.jpg> <ancho_celda> <cols> img1 img2 ...
import sys
from PIL import Image
out,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ims=[]
for p in sys.argv[4:]:
    i=Image.open(p).convert('RGB'); i=i.resize((w,int(i.height*w/i.width))); ims.append(i)
h=max(i.height for i in ims); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*(w+6),rows*(h+6)),'white')
for n,i in enumerate(ims): S.paste(i,((n%cols)*(w+6),(n//cols)*(h+6)))
S.save(out,quality=85); print(out,S.size)
