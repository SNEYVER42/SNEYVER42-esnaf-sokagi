# Baskı infografik sahneleri (kupür ve maaş).  python3 kilo/baski.py <kare,kare..> → /tmp/k0000.jpg ; kare(n) ekle.py'den çağrılır
import sys,os,math
K_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[K_]
import importlib.util as iu;_s=iu.spec_from_file_location('kupur',f'{K_}/../kupur/ciz.py');K=iu.module_from_spec(_s);_s.loader.exec_module(K)
import akis as Z,skia,cv2,numpy as np
D,L,R,Y,X0,X1,GE,W,H,cl,yum,cik,say=K.D,K.L,K.R,K.Y,K.X0,K.X1,K.GE,K.W,K.H,K.cl,K.yum,K.cik,K.say
K.W_,K.B=Z.KEL,Z.BAS;at=Z.at
KS=[(a/30,b/30) for a,b,c,_ in Z.ARALIK if c=='k']
def ust(no,ad):
    D.kut(L,X0,196,GE,7);D.yaz(L,X0,182,'HESAP TABLOSU','b',50);D.yaz(L,X1,182,f'{no} / 5','b',50,'s');D.yaz(R,W/2,182,ad,'s',46,'o')
    for x in(46,W-46):D.dai(L,x,1280,17,kal=2.5);D.cz(L,x-28,1280,x+28,1280,2.5);D.cz(L,x,1252,x,1308,2.5)
def kupur(i,x,y,w,a=1.,yazi=True,don=0.):   # küçük banknot simgesi
    h=w*.45;c=D.C[i];c.save();c.translate(x+w/2,D.y0+y+h/2);c.rotate(don);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),w*.03,w*.03),D.boya(a))
    q=D.boya(1,sil=True);q2=D.boya(1,sil=True,kal=max(1.5,w*.012));c.drawRect(skia.Rect.MakeXYWH(-w*.45,-h*.40,w*.90,h*.80),q2)
    if yazi:ft=skia.Font(K.FN['a'],h*.52);t='200';c.drawString(t,-ft.measureText(t)/2,h*.21,ft,q)
    else:c.drawCircle(0,0,h*.22,q)
    c.restore()
def s0(t):
    ust(1,'KAÇ BANKNOT?');u=cik((t-at(4)+.25)/.35);w=1080*(.9+.1*u);x=(W-w)/2;y=300
    if u>0:
        h=w*.45;r=skia.Path();r.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,D.y0+y,w,h),26,26));D.C[Y].drawPath(r,D.boya(u));D.tram(R,x,y,w,h,lambda a,b:.10+.35*cl(1-math.hypot((a-.70)*1.9,b-.5)*1.5),17,r);D.C[L].drawPath(r,D.boya(u,kal=8));D.C[L].drawRect(skia.Rect.MakeXYWH(x+26,D.y0+y+26,w-52,h-52),D.boya(u,kal=3))
        for k in range(14):
            P=skia.Path();a0=k/14*2*math.pi/8
            for q in range(181):a=q/180*2*math.pi;rr=185*(.74+.26*math.cos(8*a+a0*8));(P.moveTo if q==0 else P.lineTo)(x+w*.70+rr*math.cos(a),D.y0+y+h/2+rr*math.sin(a))
            D.C[L].drawPath(P,D.boya(.8*u,kal=2))
        D.yaz(L,x+w*.70,y+h/2+82,'200','a',235,'o',a=u);D.yaz(L,x+62,y+h*.42,'İKİ YÜZ','b',96,a=u);D.yaz(L,x+62,y+h*.42+92,'LİRA','b',96,a=u)
    D.dam(L,W/2,930,'EN BÜYÜK BANKNOT','b',112,t-at(4,1)+.05,'o');v=t-at(5)+.05
    if v>0:n=4130e6*yum(v/(at(5,5)-at(5)+.25));D.yaz(R,W/2,1235,say(round(n/1e6)*1e6) if v<at(5,5)-at(5)+.3 else '4.130.000.000','a',262,'o',en=GE)
    D.dam(L,W/2,1405,'TANE LAZIM','b',138,t-at(5,5)+.03,'o')
    for i in range(24):
        q=cl((v-.25-i*.055)/.16)
        if q>0:kupur(L if i%5 else R,X0+(i%6)*GE/6+8,1500+(i//6)*104,GE/6-16,q,True)
def s1(t):
    ust(2,'BU KADAR VAR MI?');D.dam(L,X0,318,"TÜRKİYE'DE DOLAŞAN",'b',112,t-at(6)+.10,en=GE);D.dam(L,X0,520,"200'LÜKLERİN",'a',165,t-at(6,2)+.05);a=at(6)+.35;b=at(6,4);n=int(93*yum((t-a)/(b-a+.2)))
    for i in range(100):kupur(R if i<n else L,X0+(i%10)*GE/10+5,575+(i//10)*66,GE/10-10,1. if i<n else .22,False)
    D.yaz(R,X0,1570,f"%{n}'"+('ü' if n==93 else ''),'a',225,a=cl((t-a)/.2)) if n else 0;D.dam(L,X0+690,1425,'NEREDEYSE','b',118,t-at(6,3)+.05,en=540);D.dam(L,X0+690,1572,'HEPSİ!','a',150,t-at(6,4)+.05,en=540)
    D.yaz(L,X0,1700,'1 simge = 44,6 milyon banknot (Kasım 2026)','s',58,a=cl((t-a)/.3))
def s2(t):
    ust(3,'ASGARİ ÜCRETLİYE BÖL');P,h=K.harita(X0,D.y0+270,GE);u=yum((t-at(20)+.3)/1.6);D.C[Y].drawPath(P,D.boya());c=(.42,.5);D.tram(L,X0,270,GE,h,lambda a,b:.17 if math.hypot(a-c[0],(b-c[1])*.5)<u*.8 else 0,19,P);D.C[L].drawPath(P,D.boya(kal=5))
    if u>0:
        g=np.random.default_rng(3)
        for i in range(26):
            x,y=g.uniform(.08,.93),g.uniform(.25,.75);q=cl((t-at(20,1)-i*.045)/.16)
            if q>0 and all(P.contains(X0+x*GE+e,D.y0+270+y*h) for e in(-46,46)):kupur(R,X0+x*GE-42,270+y*h-19,84,q,False)
    D.dam(R,X0,270+h+205,'6.856.151','a',250,t-at(21)-.10,en=GE);D.dam(L,X0,270+h+335,'ASGARİ ÜCRETLİ','b',128,t-at(21,6)+.05);y=270+h+430;k=GE/6;a=at(21,7)-.05
    D.dam(L,X0,y+95,'12 AY BOYUNCA','a',130,t-a);AY=['OCA','ŞUB','MAR','NİS','MAY','HAZ','TEM','AĞU','EYL','EKİ','KAS','ARA']
    for i in range(12):
        q=cl((t-a-.15-i*.085)/.14)
        if q>0:x_,y_=X0+(i%6)*k+7,y+150+(i//6)*205;D.kut(L,x_,y_,k-14,185,min(1,q*2));D.kut(L,x_+9,y_+62,k-32,114,sil=True);D.yaz(L,x_+k/2-7,y_+49,AY[i],'b',54,'o',sil=True);kupur(R,x_+22,y_+80,k-58,q,True)
def s3(t):
    ust(4,'KİŞİ BAŞI NE DÜŞER?');D.dam(L,W/2,370,'HER AY, KİŞİ BAŞI','b',138,t-at(22)+.12,'o');D.dam(R,W/2,680,'10.040 TL','a',330,t-at(22,4)+.08,'o',en=GE);a=at(22,1)
    for i in range(50):
        q=cl((t-a-i*.030)/.14);x=X0+(i%5)*GE/5+10
        if q>0:kupur(L if i%7 else R,x,765+(i//5)*105-(1-cik(q))*60,214,min(1,q*2),True,(i*37%9-4)*.35)
    D.yaz(L,W/2,1890,"50 tane 200'lük","s",78,"o",a=cl((t-at(22,6))/.25))
def s4(t):
    ust(5,'YENİ MAAŞ');y1=1850;k=1130/46561;bx,bw=X0+20,500;h1=36521*k*yum((t-at(23)+.15)/.9);h2=10040*k*cik((t-at(24)+.05)/.45);D.kut(L,X0,y1,GE,8)
    if h1>1:D.kut(L,bx,y1-h1,bw,h1)
    if h1>300:D.yaz(L,bx+bw/2,y1-h1*.50,'36.521','a',178,'o',sil=True);D.yaz(L,bx+bw/2,y1-h1*.50+100,'asgari ücret','s',82,'o',sil=True)
    if h2>1:
        D.kut(R,bx,y1-h1-h2-8,bw,h2)
        if h2>170:D.yaz(R,bx+bw/2,y1-h1-h2/2+52,'+10.040','a',158,'o',sil=True)
    q=t-at(23);D.dam(L,X0,370,'2027 ASGARİ ÜCRETİ','b',112,q+.1);D.dam(L,X0,585,'36.521 TL','a',200,t-at(23,3)+.05)
    x=bx+bw+60;v=t-at(24,2)
    if v>-.1:
        D.dam(L,x,1000,'ELİNE','b',120,v+.12,en=X1-x);D.dam(L,x,1120,'GEÇERDİ','b',120,v+.02,en=X1-x);D.dam(R,x,1370,say(36521+10040*cik((v+.05)/1.1)) if v<1.05 else '46.561','a',290,v+.05,en=X1-x);D.dam(R,x,1530,'TL','a',150,v+.05);D.dam(L,x,1700,'HER AY','b',150,t-at(24,8)+.05,en=X1-x)
BOL=[[(KS[0][0],s0),(at(6)-.35,s1)],[(KS[1][0],s2),(at(22)-.35,s3),(at(23)-.35,s4)]]
def kare(n):
    t=n/30;b=0 if t<KS[0][1] else 1;S=BOL[b];i=max([0]+[j for j,(a,_) in enumerate(S) if t>=a]);cam=i*H
    if i and t<S[i][0]+K.GEC:cam=(i-1+yum((t-S[i][0])/K.GEC))*H
    bas=S[i][0];bit=S[i+1][0] if i+1<len(S) else KS[b][1];z=1+.025*yum((t-bas-K.GEC)/(bit-bas-K.GEC-.1));D.hazir(cam,z)
    for j,(_,f) in enumerate(S):
        if abs(j*H-cam)<H:D.y0=j*H;f(t)
    K.altyazi(t);return K.baskila(cam,z)
if __name__=='__main__':
    for n in map(int,sys.argv[1].split(',')):cv2.imwrite(f'/tmp/k{n:04d}.jpg',cv2.resize(kare(n)[...,::-1],(540,960),interpolation=cv2.INTER_AREA))
