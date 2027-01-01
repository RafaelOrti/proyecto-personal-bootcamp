from PIL import Image, ImageDraw, ImageFont, ImageFilter
L='/home/rafa/empresa/codeintime/logo/DEFINITIVO/'
F='/home/rafa/empresa/codeintime/logo/_generador/fonts/Montserrat[wght].ttf'
W,H=1920,1080
def font(sz,w=600):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def grad(c1,c2):
    im=Image.new('RGB',(W,H))
    px=im.load()
    for y in range(H):
        for x in range(0,W):
            t=min(1,(x/W*0.6+y/H*0.4))
            px[x,y]=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))
    return im
def make(name,c1,c2,logo,txt,deco):
    bg=grad(c1,c2)
    # formas suaves de fondo
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.ellipse((-150,-350,950,750),fill=deco+(40,))
    d.ellipse((1420,650,2320,1500),fill=deco+(28,))
    ov=ov.filter(ImageFilter.GaussianBlur(60))
    bg=Image.alpha_composite(bg.convert('RGBA'),ov)
    lg=Image.open(L+logo).convert('RGBA')
    lw=360; lg=lg.resize((lw,int(lg.height*lw/lg.width)),Image.LANCZOS)
    x=320; y=170
    bg.alpha_composite(lg,(x,y))
    d=ImageDraw.Draw(bg)
    f=font(34,700); t='codeintime.com'
    tw=d.textlength(t,font=f)
    d.text((x+(lw-tw)/2,y+lg.height+30),t,font=f,fill=txt)
    bg.convert('RGB').save(name)
make('fondo-meet-claro.png',(250,252,255),(226,238,248),'codeintime-logo.png',(14,114,178),(25,154,235))
make('fondo-meet-oscuro.png',(10,40,70),(14,90,145),'codeintime-logo-blanco.png',(220,236,248),(25,154,235))
