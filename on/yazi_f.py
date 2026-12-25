# Yazı görüntüsü çizer (yazi.py ve kilo/ekle.py ortak)
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
KIL=sys.argv[1] in('fon','kilo')
def font(s,w=850):
    if KIL:return ImageFont.truetype('on/Anton-Regular.ttf' if s>150 else 'on/BarlowCondensed-ExtraBold.ttf',int(s*(1.06 if s>150 else 1.22)))
    f=ImageFont.truetype('Montserrat.ttf',s);f.set_variation_by_axes([w]);return f
def yaz(t,s,renk=(255,255,255),en=1240,kon=9,w=850):
    while True:
        f=font(s,w);b=f.getbbox(t,stroke_width=kon)
        if b[2]-b[0]<=en:break
        s-=4
    p=22;im=Image.new('RGBA',(b[2]-b[0]+2*p,b[3]-b[1]+2*p));o=(p-b[0],p-b[1])
    g=Image.new('L',im.size);ImageDraw.Draw(g).text((o[0],o[1]+7),t,font=f,fill=150,stroke_width=kon+2);g=g.filter(ImageFilter.GaussianBlur(7))
    im.paste((10,8,20,255),(0,0),g);ImageDraw.Draw(im).text(o,t,font=f,fill=renk+(255,),stroke_width=kon,stroke_fill=(20,14,28,255));return im
