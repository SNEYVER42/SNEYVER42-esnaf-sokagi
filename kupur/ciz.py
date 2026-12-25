# Baskı infografik: tek uzun afiş, üç mürekkep (lacivert, kırmızı, sarı).  python3 kupur/ciz.py <ilk> <adet> <dosya.mp4|klasör/>
import sys,json,math,os,re,subprocess,numpy as np,cv2,skia
K=os.path.dirname(os.path.abspath(__file__));J=json.load(open(f'{K}/../on/ses/kupur.json'));W_=J['kelime'];S=J['satir'];B=J['bas'];SURE=J['son'];FPS=30;W,H=1440,2560
at=lambda L,w=0:W_[S[L]+w][1]+B
FN={a:skia.Typeface.MakeFromFile(f'{K}/../masa/font/{f}.ttf') for a,f in dict(a='Anton-Regular',b='BarlowCondensed-ExtraBold',s='BarlowCondensed-SemiBold',m='BarlowCondensed-Medium').items()}
# sayfa: (başlangıç anı). satırlar: 0 Sekiz 1 Bu ne 2 Bir asgari 3 Bu paradan 4 Yani 5 Altı milyon 6 Maaş 7 Ama 8 Yüz otuz 9 Kişi başı 10 Fonlar 11 Tasfiye 12 Peki 13 Sen
SAY=[0,at(2)-.35,at(4)-.35,at(5)-.35,at(7)-.35,at(10)-.35];GEC=.75
N1,N2,N3=round(826e9/36521.1/1e4),round(826e9/36521.1/12/2e4),455
assert (N1,N2)==(2262,94) and round(826e9/455758)==1812365 and 58*39==N1 and 35*13==N3
cl=lambda x:0. if x<0 else 1. if x>1 else x
yum=lambda x:(lambda u:u*u*(3-2*u))(cl(x))
cik=lambda x:1-(1-cl(x))**3
def say(n):return f'{int(n):,}'.replace(',','.')
r=np.random.default_rng(11)
# --- kâğıt ve mürekkep dokusu (afişle birlikte kayar)
PH=H+900
def gur(h,w,k):return cv2.resize(r.random((max(2,h//k)+1,max(2,w//k)+1),dtype=np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def ayna(a):return np.concatenate([a,a[::-1]])   # dikişsiz tekrar
_t=1-.055*gur(PH,W,3)-.025*gur(PH,W,46)-.04*gur(PH,W,320);_l=(r.random((PH,W))>.9985).astype(np.float32);_l=cv2.GaussianBlur(cv2.dilate(_l,np.ones((1,5))),(0,0),1.1);_t-=.10*_l
KAG=ayna(np.clip(_t[...,None]*np.array([243,234,214],np.float32),0,255).astype(np.uint8))
def leke(s):
    global r;r=np.random.default_rng(s);a=.86+.14*gur(PH,W,2);b=gur(PH,W,5);a-=.55*np.clip((b-.80)/.12,0,1)*(gur(PH,W,70)>.42);a*=.93+.07*gur(PH,W,200);return ayna(np.clip(a*255,0,255).astype(np.uint8))
LEK=[leke(s) for s in(1,2,3)];MUR=[(27,38,74),(222,62,42),(246,190,52)];KAY=[(0,0),(3.5,-2.5),(-4,3)]
LUT=[np.stack([np.clip(255-(255-c)*np.arange(256)/255.,0,255) for c in m],-1).astype(np.uint8).reshape(256,1,3) for m in MUR]
YUZ=[skia.Surface.MakeRaster(skia.ImageInfo.MakeA8(W,H)) for _ in range(3)]
L,R,Y=0,1,2
class Cizim:
    def __init__(s):s.y0=0
    def hazir(s,cam,z):
        s.C=[]
        for i,q in enumerate(YUZ):
            c=q.getCanvas();c.restoreToCount(1);c.clear(0);c.save();c.translate(W/2,H*.45);c.scale(z,z);c.translate(-W/2+KAY[i][0],-H*.45-cam+KAY[i][1]);s.C.append(c)
    def boya(s,a=1.,sil=False,kal=0,uc=False):
        p=skia.Paint(AntiAlias=True,Alphaf=cl(a))
        if sil:p.setBlendMode(skia.BlendMode.kDstOut)
        if kal:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(kal);p.setStrokeCap(skia.Paint.kRound_Cap if uc else skia.Paint.kButt_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
        return p
    def yaz(s,i,x,y,m,f,p,hiza='l',a=1.,k=1.,don=0.,sil=False,en=None):
        ft=skia.Font(FN[f],p);ft.setSubpixel(True);ft.setHinting(skia.FontHinting.kNone);w=ft.measureText(m)
        if en and w>en:p*=en/w;ft.setSize(p);w=ft.measureText(m)
        if a<=0:return w
        c=s.C[i];c.save();c.translate(x,s.y0+y);c.rotate(don);cx={'l':0,'o':-w/2,'s':-w}[hiza];c.translate(cx+w/2,-p*.36);c.scale(k,k);c.translate(-w/2,p*.36);c.drawString(m,0,0,ft,s.boya(a,sil));c.restore();return w
    def dam(s,i,x,y,m,f,p,t,hiza='l',don=0.,en=None,sil=False):  # damga gibi basılır
        u=cl(t/.13);return s.yaz(i,x,y,m,f,p,hiza,a=min(1,u*1.6) if t>0 else 0,k=1+.22*(1-cik(u)),don=don,en=en,sil=sil)
    def kut(s,i,x,y,w,h,a=1.,**k):s.C[i].drawRect(skia.Rect.MakeXYWH(x,s.y0+y,w,h),s.boya(a,**k))
    def cz(s,i,x,y,x2,y2,kal=4,a=1.,uc=False):s.C[i].drawLine(x,s.y0+y,x2,s.y0+y2,s.boya(a,kal=kal,uc=uc))
    def dai(s,i,x,y,q,a=1.,**k):
        if q>.1:s.C[i].drawCircle(x,s.y0+y,q,s.boya(a,**k))
    def tram(s,i,x,y,w,h,f,ad=17,klip=None):  # yarım ton: f(u,v)->0..1 doluluk
        c=s.C[i];c.save()
        if klip is not None:c.clipPath(klip,skia.ClipOp.kIntersect,True)
        else:c.clipRect(skia.Rect.MakeXYWH(x,s.y0+y,w,h),skia.ClipOp.kIntersect,True)
        P=skia.Path();n=0
        for j in range(int(h/ad*2)+2):
            for q in range(int(w/ad)+2):
                X=(q+.5*(j&1))*ad;Y_=j*ad*.5;d=f(X/w,Y_/h)
                if d>0:P.addCircle(x+X,s.y0+y+Y_,ad*.60*math.sqrt(min(1.25,d)))
        c.drawPath(P,s.boya());c.restore()
    def kisi(s,i,x,y,b,a=1.):  # büst simgesi, b: boy
        P=skia.Path();P.addCircle(x,s.y0+y-b*.72,b*.24);P.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-b*.36,s.y0+y-b*.42,b*.72,b*.62),b*.30,b*.30));c=s.C[i];c.save();c.clipRect(skia.Rect.MakeLTRB(x-b,s.y0+y-b*1.1,x+b,s.y0+y),skia.ClipOp.kIntersect,True);c.drawPath(P,s.boya(a));c.restore()
D=Cizim();X0,X1=110,1330;GE=X1-X0
def ustluk(no,ad):
    D.kut(L,X0,196,GE,7);D.yaz(L,X0,182,'HESAP TABLOSU','b',50);D.yaz(L,X1,182,f'{no} / 6','b',50,'s');D.yaz(R,W/2,182,ad,'s',46,'o')
    for x in(46,W-46):
        for y in(1280,):D.dai(L,x,y,17,kal=2.5);D.cz(L,x-28,y,x+28,y,2.5);D.cz(L,x,y-28,x,y+28,2.5)
def s0(t):
    ustluk(1,'FON VURGUNU')
    c=(W/2,820);kl=skia.Path();kl.addCircle(c[0],D.y0+c[1],560);D.dai(Y,*c,560);g=t*.12
    D.tram(R,c[0]-560,c[1]-560,1120,1120,lambda u,v:max(0,min(.55,(u*.75+v*.85-.72)*.8)),20,kl)
    D.dai(L,*c,560,kal=9);D.dai(L,*c,508,kal=4)
    for i in range(72):a=i/72*2*math.pi+g*.25;D.cz(L,c[0]+520*math.cos(a),c[1]+520*math.sin(a),c[0]+546*math.cos(a),c[1]+546*math.sin(a),6)
    D.yaz(L,W/2,1025,'826','a',600,'o');D.dam(L,W/2,1560,'MİLYAR','a',420,t-at(0,4)+.06,'o',en=GE)
    D.dam(R,W/2,1740,'LİRA','a',180,t-at(0,5)+.05,'o')
    q=t-at(1)+.05
    if q>0:
        P=skia.Path();P.moveTo(240,D.y0+1080);P.cubicTo(520,D.y0+1040,900,D.y0+1050,1200,D.y0+1078);P.cubicTo(900,D.y0+1080,600,D.y0+1090,330,D.y0+1118);D.C[R].drawPath(P,(lambda p:(p.setPathEffect(skia.DashPathEffect.Make([3000,3000],3000*(1-cik(q/.5))*.65)),p)[1])(D.boya(kal=17,uc=True)))
        D.dam(L,W/2,1880,'BU NE KADAR PARA?','b',118,t-at(1,3)+.05,'o')
def s1(t):
    ustluk(2,'KAÇ MAAŞ EDER?');D.dam(L,X0,330,'BİR ASGARİ ÜCRET','b',104,t-at(2)+.15);D.dam(R,X0,612,'36.521 TL','a',270,t-at(2,3)+.08,en=GE)
    a,b=at(3)-.05,at(3,7)+.45;n=int(N1*yum((t-a)/(b-a)));ad=GE/58;y0=930;P,Q=skia.Path(),skia.Path()
    for i in range(N1):
        x,y=X0+(i%58+.5)*ad,D.y0+y0+(i//58+.5)*ad;(P if i<n else Q).addCircle(x,y,ad*.37 if i<n else 2.2)
    D.C[L].drawPath(P,D.boya());D.C[L].drawPath(Q,D.boya(.75))
    if n and n<N1:D.dai(R,X0+(n%58+.5)*ad,y0+(n//58+.5)*ad,ad*.9)
    if n:w=D.yaz(L,X0,868,f'{n*1e4/1e6:.1f}'.replace('.',',')+' MİLYON','a',172);D.dam(L,X0+w+34,868,'MAAŞ','a',172,t-at(3,8)+.05)
    D.yaz(L,X0,1836,'1 nokta = 10.000 maaş','s',66,a=cl((t-a)/.3))
def s2(t):
    ustluk(3,'KAÇ KİŞİYE YETER?');D.dam(R,X0,478,'1,88 MİLYON','a',236,t-at(4,1)+.12,en=GE);D.dam(L,X0,615,'KİŞİNİN BİR YILLIK MAAŞI','b',122,t-at(4,7)+.05,en=GE)
    a=at(4,1);kx,ky=GE/12,132
    for i in range(N2):
        u=cl((t-a-i*.022)/.16)
        if u>0:D.kisi(L if i%12 or 1 else R,X0+(i%12+.5)*kx,790+(i//12)*ky,112*(.6+.4*cik(u)),min(1,u*2))
    D.yaz(L,X1,1810,'1 simge = 20.000 kişi','s',66,'s',a=cl((t-a)/.4));D.yaz(L,X0,1810,'22,6 milyon ÷ 12 ay','s',66,a=cl((t-at(4,9))/.3))
_s=open(f'{K}/../on/tr.hpp').read();g_=lambda n:np.array([[float(x.rstrip('f')) for x in q.split(',')] for q in re.findall(r'\{([-\d.f,]+)\}',re.search(n+r'\[\](?:\[\d\])?=\{(.*?)\};',_s,re.S).group(1))]);TV=g_('TRV');TR_=g_('TRR').astype(int)
def harita(x,y,w):
    k=w/(TV[:,0].max()-TV[:,0].min());P=skia.Path();mx,my=TV[:,0].min(),TV[:,1].max()
    for a,n in TR_:
        for i in range(n):q=TV[a+i];(P.moveTo if i==0 else P.lineTo)(x+(q[0]-mx)*k,y+(my-q[1])*k)
        P.close()
    return P,(my-TV[:,1].min())*k
def s3(t):
    ustluk(4,'BÖLSEK NE DÜŞER?');P,h=harita(X0,D.y0+260,GE);u=yum((t-at(5)+.4)/1.4);D.C[Y].drawPath(P,D.boya());c=(.42,.5)
    D.tram(L,X0,260,GE,h,lambda a,b:.17 if math.hypot(a-c[0],(b-c[1])*.5)<u*.8 else 0,19,P);D.C[L].drawPath(P,D.boya(kal=5))
    D.dam(L,X0,262+h+166,'6.856.151','a',178,t-at(5)-.05);D.dam(L,X1,262+h+161,'ASGARİ ÜCRETLİ','b',92,t-at(5,7)+.05,'s')
    y1=1850;k=845/46561;bx,bw=X0+20,430;h1=36521*k*yum((t-at(5,9)+.1)/.8);h2=10040*k*cik((t-at(5,13)+.05)/.45)
    D.kut(L,X0,y1,GE,8)
    if h1>1:D.kut(L,bx,y1-h1,bw,h1)
    if h1>300:D.yaz(L,bx+bw/2,y1-h1*.50,'36.521','a',150,'o',sil=True);D.yaz(L,bx+bw/2,y1-h1*.50+92,'asgari ücret','s',74,'o',sil=True)
    if h2>1:
        D.kut(R,bx,y1-h1-h2-7,bw,h2)
        if h2>150:D.yaz(R,bx+bw/2,y1-h1-h2/2+48,'+10.040','a',132,'o',sil=True)
    q=t-at(5,13)
    D.dam(R,X0+520,1130,'KİŞİ BAŞI HER AY','b',92,t-at(5,9)+.05,en=700);D.dam(R,X0+520,1330,'+10.040 TL','a',190,q+.05,en=700)
    v=t-at(6)
    if v>0:D.dam(L,X0+520,1530,'MAAŞ OLURDU','b',98,v,en=700);D.dam(L,X0+520,1815,say(36521+10040*cik((t-at(6,1)+.1)/.7))+' TL' if t<at(6,1)+.65 else '46.561 TL','a',250,t-at(6,1)+.1,en=700)
def s4(t):
    ustluk(5,'PARA KİMİN?');D.dam(L,X0,370,'131 FON','a',160,t-at(8)+.12);a=at(7)+.45;k=GE/22
    for i in range(131):
        u=cl((t-a-i*.0125)/.14)
        if u>0:q=k*.74*(.5+.5*cik(u));D.kut(L if (i*7)%5 else R,X0+(i%22+.5)*k-q/2,415+(i//22+.5)*k-q/2,q,q)
    D.dam(R,X0,932,'455 BİN KİŞİ','a',160,t-at(8,4)+.08);D.yaz(L,X1,1680,'1 simge = 1.000 kişi','s',56,'s',a=cl((t-at(8,8))/.3));kx,ky=GE/35,46;b=at(8,4)
    for i in range(N3):
        u=cl((t-b-i*.0042)/.14)
        if u>0:D.kisi(L,X0+(i%35+.5)*kx,1030+(i//35)*ky,38*(.6+.4*cik(u)),min(1,u*2))
    c=t-at(9);D.dam(L,X0,1692,'KİŞİ BAŞI ORTALAMA','b',92,c+.08);D.dam(R,X0,1895,'1.812.365 TL','a',172,t-at(9,3)+.05,en=GE)
def s5(t):
    ustluk(6,'ŞİMDİ NE OLACAK?');x=X0+46;u=yum((t-at(10)+.3)/.8);v=yum((t-at(11))/.6);w=yum((t-at(12))/.8);D.cz(L,x,330,x,330+470*u+360*v,12)
    for i in range(int(w*13)):D.cz(R,x,1185+i*48,x,1185+i*48+26,12)
    for y,q,i in((350,t-at(10)+.2,L),(790,t-at(11)+.1,L)):D.dai(i,x,y,34*cik(q/.2) if q>0 else 0);D.dai(i,x,y,15 if q>.1 else 0,sil=True)
    D.dam(R,X0+130,395,'EYLÜL 2026','b',110,t-at(10,1)+.08);D.dam(L,X0+130,590,'FONLAR DURDURULDU','a',190,t-at(10,2)+.05,en=GE-130)
    q=t-at(11)
    if q>0:
        m=skia.Matrix();c=D.C[R];c.save();c.translate(790,D.y0+930);c.rotate(-5);z=1+.35*(1-cik(q/.14));c.scale(z,z);p=D.boya(min(1,q/.08),kal=16);c.drawRect(skia.Rect.MakeXYWH(-500,-145,1000,290),p);p.setStrokeWidth(5);c.drawRect(skia.Rect.MakeXYWH(-476,-121,952,242),p);ft=skia.Font(FN['a'],205);tw=ft.measureText('TASFİYE KARARI');ft.setSize(205*min(1,890/tw));tw=ft.measureText('TASFİYE KARARI');c.drawString('TASFİYE KARARI',-tw/2,ft.getSize()*.40,ft,D.boya(min(1,q/.08)));c.restore()
    q=t-at(12)
    if q>0:
        D.dam(L,X0+130,1330,'PARA, SAHİPLERİNE','b',150,t-at(12,1)+.05,en=GE-130);D.dam(L,X0+130,1540,'DÖNECEK Mİ?','a',230,t-at(12,4)+.05,en=715)
        c=(1170,1600);z=cik((t-at(12,4))/.35)
        if z>0:D.dai(Y,*c,165*z);D.yaz(L,c[0],c[1]+105,'?','a',290,'o',k=z)
    D.dam(R,X0+130,1840,'SEN NE DERSİN?','b',150,t-at(13)+.08,en=770)
SF=[s0,s1,s2,s3,s4,s5]
def altyazi(t):
    for k,(m,a,b) in enumerate(W_):
        a+=B-.03;b=min(W_[k+1][1]+B-.03 if k+1<len(W_) else 99,b+B+.45)
        if a<=t<b:
            for c in D.C:c.restoreToCount(1);c.save()
            D.y0=0;m=m.strip('.,?:')+('?' if '?' in m else '');ft=skia.Font(FN['b'],132);w=ft.measureText(m)+84;y=2076;q=(k*37%5-2)*.35
            for i,c in enumerate(D.C):c.save();c.translate(W/2,y);c.rotate(q);rc=skia.Rect.MakeXYWH(-w/2,-84,w,168);c.drawRect(rc,D.boya(1,sil=i>0) if i==0 else D.boya(1,sil=True));c.restore()
            c=D.C[0];c.save();c.translate(W/2,y);c.rotate(q);c.drawString(m,-ft.measureText(m)/2,46,ft,D.boya(1,sil=True));c.restore();return
def kare(n):
    t=n/FPS;i=max(j for j,a in enumerate(SAY) if t>=a);cam=i*H
    if i and t<SAY[i]+GEC:cam=(i-1+yum((t-SAY[i])/GEC))*H
    bas=SAY[i];bit=SAY[i+1] if i<5 else SURE;hiz=lambda j:1+.030*(cl((t-SAY[j])/((SAY[j+1] if j<5 else SURE)-SAY[j])));z=1+.025*yum((t-bas-GEC)/(bit-bas-GEC-.1))*(1-0);D.hazir(cam,z)
    for j in range(6):
        if abs(j*H-cam)<H:D.y0=j*H;SF[j](t)
    altyazi(t);return baskila(cam,z)
def baskila(cam,z):
    # doku afişe yapışık: aynı yakınlaşma ve kayma
    M=np.float32([[z,0,W/2-z*W/2],[0,z,H*.45-z*(H*.45+0)]]);y=cam%(2*PH);tile=lambda a:np.take(a,np.arange(int(y)-4,int(y)+H+8),axis=0,mode='wrap');M[1,2]-=z*(y-int(y)+4);sar=lambda a:cv2.warpAffine(tile(a),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    im=sar(KAG)
    for i,q in enumerate(YUZ):
        a=np.asarray(q.makeImageSnapshot().toarray(colorType=skia.kAlpha_8_ColorType)).reshape(H,W)
        if a.max():a=cv2.multiply(a,sar(LEK[i]),scale=1/255.);im=cv2.multiply(im,cv2.applyColorMap(a,LUT[i]) if 0 else cv2.LUT(cv2.merge([a,a,a]),LUT[i].reshape(1,256,3)),scale=1/255.)
    return im
if __name__=='__main__':
    if len(sys.argv)<2:print(int(SURE*FPS));sys.exit()
    if ',' in sys.argv[1] or len(sys.argv)<4:
        for n in map(int,sys.argv[1].split(',')):cv2.imwrite(f'/tmp/k{n:04d}.jpg',cv2.resize(kare(n)[...,::-1],(720,1280),interpolation=cv2.INTER_AREA))
    else:
        a,m=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-framerate','30','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-threads','2','-crf','18','-preset','medium','-maxrate','14M','-bufsize','28M','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[3]],stdin=subprocess.PIPE)
        for n in range(a,a+m):p.stdin.write(kare(n).tobytes())
        p.stdin.close();assert p.wait()==0
