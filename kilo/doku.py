# Kendi tasarımımız 200'lük (gerçek banknotun kopyası değil: portre, banka adı, seri no yok) → kilo/doku/not.png, zarf.png
import os,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
K=os.path.dirname(os.path.abspath(__file__));F=lambda a,p:ImageFont.truetype(f'{K}/../masa/font/{a}.ttf',p)
def banknot(W=1600,H=720):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);u,v=x/W,y/H;a=np.array([176,140,206],np.float32);b=np.array([232,168,170],np.float32);c=np.array([150,170,214],np.float32)
    z=np.clip(1-np.hypot((u-.52)*1.7,v-.5)*1.5,0,1)[...,None];im=a*(1-z)+(b*(1-u[...,None])+c*u[...,None])*z
    im=Image.fromarray(im.astype(np.uint8));d=ImageDraw.Draw(im,'RGBA')
    for k in range(26):   # dalga çizgileri
        P=[(q,H*(.06+.036*k)+22*math.sin(q/150+k*.33)+9*math.sin(q/47+k)) for q in range(0,W+12,12)];d.line(P,(98,52,140,110),3)
    for cx,cy,R in((W*.805,H*.5,250),(W*.805,H*.5,170),(W*.14,H*.30,96)):   # gül motifi
        for k in range(18):
            P=[];o=k/18*2*math.pi/9
            for q in range(361):t=q/360*2*math.pi;r=R*(.72+.28*math.cos(9*t+o*9));P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
            d.line(P,(96,42,132,130),3)
    d.rectangle([22,22,W-23,H-23],outline=(96,52,132,255),width=6);d.rectangle([34,34,W-35,H-35],outline=(96,52,132,150),width=2)
    d.text((W*.805,H*.5),'200',(70,26,104,255),F('Anton-Regular',300),anchor='mm');d.text((80,H-64),'200',(88,40,122,255),F('Anton-Regular',150),anchor='ls');d.text((84,H*.30-34),'İKİ YÜZ',(88,40,122,255),F('BarlowCondensed-ExtraBold',84),anchor='lt');d.text((84,H*.30+52),'LİRA',(88,40,122,255),F('BarlowCondensed-ExtraBold',84),anchor='lt')
    return im
if __name__=='__main__':
    os.makedirs(f'{K}/doku',exist_ok=True);n=banknot();n.save(f'{K}/doku/not.png')
    r=np.random.default_rng(2);z=Image.fromarray(np.clip(np.array([222,196,150])+r.normal(0,5,(900,1400,1)),0,255).astype(np.uint8));d=ImageDraw.Draw(z)
    d.text((700,470),'MAAŞ',(52,34,30),F('Anton-Regular',330),anchor='mm');d.line([(330,755),(1070,755)],(52,34,30),8);z.save(f'{K}/doku/zarf.png')
