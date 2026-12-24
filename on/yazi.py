"""python3 on/yazi.py <ad> -> on/veri/<ad>.txt (zaman) + on/veri/<ad>.yz (yazı görüntüleri, RGBA)"""
import json,sys,re,os,struct
sys.path.insert(0,'on')
from metin import M
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ad=sys.argv[1];d=json.load(open(f'on/ses/{ad}.json'));B=d.get('bas',.12);W=d['kelime']
KIL=ad=='fon'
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
os.makedirs('on/veri',exist_ok=True);I=[]
for i,(t,a,b) in enumerate(W):
    t=t.strip('.,:"”“');I.append((f'k{i}',yaz(t,124)))
b,s=M[ad][0];I+=[('b0',yaz(b,118,en=1300,kon=11)),('b1',yaz(s,118,(255,214,44),en=1300,kon=11))]
for t in dict.fromkeys(re.findall(r'NOT\("([^"]+)"',open(f'on/{ad}.hpp').read() if os.path.exists(f'on/{ad}.hpp') else '')):
    z=t.lstrip('$@#');o=t[:len(t)-len(z)];I.append(('n'+t.replace(' ','_'),yaz(z,230 if '@' in o else 110,((250,196,84) if KIL else (255,206,52)) if '$' in o else (255,96,82) if '#' in o else (255,255,255) if '@' in o else (255,240,200),en=1330 if '@' in o else 1240,kon=13 if '@' in o else 9)))
son=W[-1][2]+B
with open(f'on/veri/{ad}.txt','w') as f:
    print(round(max(d['sure'],son)+B+1.1,3),len(W),len(d['satir']),file=f);print(*d['satir'],file=f)
    for t,a,b in W:print(round(a+B,3),round(b+B,3),file=f)
with open(f'on/veri/{ad}.yz','wb') as f:
    f.write(struct.pack('i',len(I)))
    for n,im in I:n=n.encode();f.write(struct.pack('iii',len(n),*im.size)+n+im.tobytes())
