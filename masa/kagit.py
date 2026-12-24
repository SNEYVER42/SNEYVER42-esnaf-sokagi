# Masa filminin basılı işleri → doku/*.png|jpg   (python3 masa/kagit.py)
import os,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from akis import *
D=os.path.dirname(os.path.abspath(__file__));F=lambda a,s,w=None:(lambda f:(f.set_variation_by_axes([w]) if w else None,f)[1])(ImageFont.truetype(f'{D}/font/{a}.ttf',int(s)))
r=np.random.default_rng(4)
def gur(h,w,k):return cv2.resize(r.random((max(2,h//k),max(2,w//k))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def kaydet(ad,im,q=92):im.save(f'{D}/doku/{ad}',quality=q)
def basim(mask,ink,kagit):  # mürekkep dokusu: hafif kesik, hafif taşma
    m=np.asarray(mask,np.float32)/255;h,w=m.shape;m=cv2.GaussianBlur(m,(0,0),.8);m*=.80+.2*gur(h,w,3);m*=.86+.14*gur(h,w,40)
    k=np.array(kagit,np.float32)*(1-.05*gur(h,w,2)-.05*gur(h,w,60))[...,None];return Image.fromarray(np.clip(k*(1-m[...,None])+np.array(ink,np.float32)*m[...,None],0,255).astype(np.uint8))
# --- şerit
PX=170;W=int(5.7*PX);H=int(BOY*PX);im=Image.new('L',(W,H));d=ImageDraw.Draw(im);pay=.2*PX
def sat(s,p,h,y):
    f=F('VT323-Regular',p*PX);w=d.textlength(s,f)
    assert w<=W-2*pay+4,(s,w,W-2*pay);x={'s':W-pay-w,'l':pay,'o':(W-w)/2}[h];d.text((x,y*PX-.1*p*PX),s,255,f,anchor='ls')
for _,s,p,h,y in Y:sat(s,p,h,y)
for i in range(NK):
    y=LIST0+(i+1)*ADIM;sat(f'{i+1}. KİŞİ',.6,'l',y);sat('?',.6,'s',y)
basim(im,(38,34,52),(244,240,229)).save(f'{D}/doku/serit.png')
# --- bordro 21x14.8 cm
P=110;W,H=int(21*P),int(14.8*P);im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
def T(x,y,s,a,p,an='ls',w=None,dd=None):(dd or d).text((x*P,y*P),s,255,F(a,p*P,w),anchor=an)
T(1.1,1.75,'ÜCRET PUSULASI','BarlowCondensed-ExtraBold',1.25);T(19.9,1.7,'DÖNEM: OCAK 2027','BarlowCondensed-SemiBold',.8,'rs')
d.line([(1.1*P,2.2*P),(19.9*P,2.2*P)],255,9)
for i,(a,b) in enumerate([('ÜCRET TÜRÜ','ASGARİ ÜCRET'),('ÇALIŞMA','30 GÜN'),('ÖDEME','AYLIK')]):
    y=3.35+i*1.12;T(1.3,y,a,'BarlowCondensed-Medium',.78);T(19.7,y,b,'BarlowCondensed-SemiBold',.82,'rs');d.line([(1.1*P,(y+.34)*P),(19.9*P,(y+.34)*P)],120,3)
d.rectangle([1.1*P,6.9*P,19.9*P,11.3*P],outline=255,width=9);T(1.7,8.05,'ELE GEÇEN NET MAAŞ','BarlowCondensed-SemiBold',.95);T(19.3,10.75,'36.521,10 TL','Anton-Regular',2.55,'rs')
T(1.3,12.6,'İMZA','BarlowCondensed-Medium',.7);d.line([(1.3*P,13.9*P),(7*P,13.9*P)],150,3)
im=basim(im,(28,34,58),(238,240,236))
# kırmızı kalem halkası
c=np.array(im);t=np.linspace(-.35,2*np.pi+.25,260);x=(13.35+6.75*np.cos(t)*(1+.03*np.sin(3*t))+.05*t)*P;y=(9.7+1.62*np.sin(t)*(1+.05*np.sin(2*t+1))-.04*t)*P
m=np.zeros(c.shape[:2],np.uint8);cv2.polylines(m,[np.stack([x,y],1).astype(np.int32)],False,255,15,cv2.LINE_AA);m=(m/255.*(.72+.28*gur(H,W,5)))[...,None];c=(c*(1-m)+c/255.*np.array([205,28,30])*m).astype(np.uint8);kaydet('bordro.jpg',Image.fromarray(c))
# --- yapışkan not 7.6 cm
P=150;W=H=int(7.6*P);im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
for y,s,p in((1.75,'826 milyar',1.7),(3.25,'asgari ücretliye',1.22),(4.5,'bölünse',1.35),(6.6,'bana kaç lira?',1.4)):d.text((W/2,y*P),s,255,F('Caveat',p*P,700),anchor='ms')
d.line([(1.2*P,7.1*P),(6.5*P,7.0*P)],255,9);im=im.rotate(1.2,resample=Image.BICUBIC);kaydet('not.jpg',basim(im,(26,40,120),(250,222,92)))
# --- gazete 29x40 cm, kurgu ad; yazılanlar kaynaklı bilgiler
P=80;W,H=29*P,40*P;im=Image.new('L',(W,H));d=ImageDraw.Draw(im);ort=lambda y,s,a,p,w=None:d.text((W/2,y*P),s,255,F(a,p*P,w),anchor='ms')
ort(2.55,'GÜNÜN HESABI','PlayfairDisplay',2.5,900)
for y,k in((3.05,8),(3.85,3)):d.line([(1.2*P,y*P),(27.8*P,y*P)],255,k)
ort(3.65,'EKONOMİ SAYFASI','OldStandard-Regular',.55)
def sig(s,a,w,p0,wt=None):
    while d.textlength(s,F(a,p0*P,wt))>w*P:p0*=.98
    return p0
p=sig('826 MİLYARLIK','Anton-Regular',26.4,9);d.text((W/2,9.2*P),'826 MİLYARLIK',255,F('Anton-Regular',p*P),anchor='ms');p=sig('FONLARA TASFİYE','Anton-Regular',26.4,9);d.text((W/2,14.1*P),'FONLARA TASFİYE',255,F('Anton-Regular',p*P),anchor='ms')
ort(15.75,'131 fonda 455 bin yatırımcının birikimi var','OldStandard-Bold',1.17)
d.line([(1.2*P,16.4*P),(27.8*P,16.4*P)],255,3)
import re;tr=open(f'{D}/../on/tr.hpp').read() if os.path.exists(f'{D}/../on/tr.hpp') else ''
CUM=('Sermaye Piyasası Kurulu, eylül ayında fonlarda alım satımı durdurdu ve tasfiye kararı aldı. Tasfiye edilen 131 fonun büyüklüğü 826 milyar lira. Fonlarda 455 bin 758 yatırımcı bulunuyor. Yatırımcılar birikimlerini ne zaman geri alacaklarını soruyor. '*30).split()
f=F('OldStandard-Regular',.46*P);kol=[(1.2,17.1,8.3,39),(10.35,17.1,8.3,39)] ;i=0
for x0,y0,w,y1 in kol+[(19.5,30.5,8.3,39)]:
    y=y0+.5
    while y<y1:
        s=[]
        while d.textlength(' '.join(s+[CUM[i%len(CUM)]]),f)<w*P:s.append(CUM[i%len(CUM)]);i+=1
        bos=(w*P-sum(d.textlength(q,f) for q in s))/max(1,len(s)-1);x=x0*P
        for q in s:d.text((x,y*P),q,255,f,anchor='ls');x+=d.textlength(q,f)+bos
        y+=.56
d.rectangle([19.5*P,17.1*P,27.8*P,29.6*P],outline=255,width=6);d.text((23.65*P,21.6*P),'455 BİN',255,F('Anton-Regular',2.3*P),anchor='ms');d.text((23.65*P,23.4*P),'KİŞİ BEKLİYOR',255,F('BarlowCondensed-ExtraBold',1.45*P),anchor='ms');d.line([(20.5*P,24.3*P),(26.8*P,24.3*P)],255,5)
for k,s in enumerate(('Para, dağıtılacak','boş para değil:','yatırımcının birikimi.')):d.text((23.65*P,(25.7+k*1.25)*P),s,255,F('OldStandard-Bold',.78*P),anchor='ms')
kaydet('gazete.jpg',basim(im,(30,28,30),(226,220,204)),90)
# --- hesap makinesi tuş etiketleri 6x5
TUS=[['◄','C','CE','%','√'],['7','8','9','÷','M+'],['4','5','6','×','M-'],['1','2','3','−','MR'],['0','00',',','+','*']];K=220;im=Image.new('L',(5*K,5*K));d=ImageDraw.Draw(im)
for j,s in enumerate(TUS):
    for i,q in enumerate(s):
        if q=='◄':d.polygon([(i*K+70,j*K+110),(i*K+140,j*K+65),(i*K+140,j*K+155)],fill=255)
        elif q=='√':d.line([(i*K+66,j*K+112),(i*K+86,j*K+104),(i*K+108,j*K+156),(i*K+140,j*K+64),(i*K+164,j*K+64)],255,12,joint='curve')
        else:d.text(((i+.5)*K,(j+.5)*K),q,255,F('BarlowCondensed-SemiBold',130 if len(q)<2 else 100),anchor='mm')
kaydet('tus.png',im)
# --- ekran: 12 hane, 7 parça
SEG=dict(zip('0123456789 ',['abcdef','bc','abged','abgcd','fgbc','afgcd','afgedc','abc','abcdefg','abcdfg','']))
def ekran(ad,s):
    im=Image.new('L',(1500,220));d=ImageDraw.Draw(im);s=s.rjust(12);X=40
    for q in s:
        a,b,k=70,140,15;x,y=X+10,38;G=dict(a=(x+k/2,y,x+a-k/2,y),b=(x+a,y+k/2,x+a,y+b/2-k/2),c=(x+a,y+b/2+k/2,x+a,y+b-k/2),d=(x+k/2,y+b,x+a-k/2,y+b),e=(x,y+b/2+k/2,x,y+b-k/2),f=(x,y+k/2,x,y+b/2-k/2),g=(x+k/2,y+b/2,x+a-k/2,y+b/2))
        for n,v in G.items():d.line(v,255 if n in SEG[q] else 16,k)
        X+=118
    im=im.transform(im.size,Image.AFFINE,(1,.12,-13,0,1,0),Image.BICUBIC);a=np.asarray(im,np.float32)/255;a=np.clip(a+.35*cv2.GaussianBlur(a,(0,0),14),0,1)[...,None];kaydet(ad,Image.fromarray((np.array([6,10,11])+a*np.array([90,245,215])).clip(0,255).astype(np.uint8)))
for i,s in enumerate(['0','826000000000','12','68833333333','6856151','10040','36521','46561','455758']):ekran(f'ekran{i}.png',s)
