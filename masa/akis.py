# Masa filminin ortak zaman çizelgesi: şerit satırları, ses anları. ciz.py, kagit.py ve ses_masa.py bunu okur.
OFF,SURE,FPS=.6,39.2,30   # ses OFF sn'de başlar
# (konuşma anı, yazı, punto cm, hiza)  konuşma anı None = baştan basılı
C='-'*24
SATIR=[(None,'1.240,00 +',.62,'s'),(None,'385,50 +',.62,'s'),(None,'96,75 +',.62,'s'),(None,'1.722,25 *',.62,'s'),(None,C,.5,'o'),
(None,'FON VURGUNU',1.05,'o'),(None,'KİŞİ BAŞI KAÇ LİRA?',.66,'o'),(None,C,.5,'o'),
(6.95,'826.000.000.000',.84,'s'),(9.75,'÷ 12 AY',.84,'s'),(11.0,C,.5,'o'),(11.15,'HER AY:',.6,'l'),(11.4,'68.833.333.333',.84,'s'),
(14.95,'÷ 6.856.151 KİŞİ',.78,'s'),(18.0,C,.5,'o'),(18.45,'KİŞİ BAŞI, HER AY:',.6,'l'),(19.15,'10.040 TL',1.32,'s'),
(24.45,'ASGARİ ÜCRET 2027:',.6,'l'),(24.6,'+ 36.521 TL',1.1,'s'),(25.25,C,.5,'o'),(25.5,'46.561 TL',1.42,'s'),(27.8,'HER AY',.9,'s'),
(30.75,C,.5,'o'),(31.05,'SAHİBİ:',.7,'l'),(31.35,'455 BİN KİŞİ',1.1,'o'),(33.2,C,.5,'o')]
UST,ADIM=24.,.5    # ilk satırın üstündeki boş kâğıt, liste satır yüksekliği
def yer():
    y=UST;R=[]
    for t,s,p,h in SATIR:y+=p*.86;R.append((t,s,p,h,y));y+=.13   # y: satırın alt kenarı (cm)
    return R
Y=yer();LIST0=Y[-1][4]+.2;AKT=34.3;NK=130   # listede "1. KİŞİ ?" akışı
BOY=LIST0+NK*ADIM+2
ON=1.38          # basım yarığı ile son satır arası görünür pay
def besle(t):
    """t: video sn → yarıktan çıkmış kâğıt boyu (cm)"""
    v=t-OFF;L=[y for a,_,_,_,y in Y if a is None][-1]
    for a,_,_,_,y in Y:
        if a is not None and v>a:
            u=min(1,(v-a)/.16);L=L+(y-L)*u*u*(3-2*u)
    if v>AKT:q=v-AKT;h=9.;r=1.;L+=h*(q*q/(2*r) if q<r else q-r/2)
    return L+ON
def basili(t):
    """o ana kadar basılmış son satırın alt sınırı (cm)"""
    v=t-OFF;return besle(t)-ON+.2 if v>AKT else max(y for a,_,_,_,y in Y if a is None or v>=a)+.115
if __name__=='__main__':
    assert abs(826e9/12-68833333333)<1 and round(826e9/12/6856151)==10040 and round(826e9/12/6856151+36521.1)==46561
    assert besle(SURE)<BOY,(besle(SURE),BOY)
    a=[besle(i/FPS) for i in range(int(SURE*FPS))];assert all(q>=p for p,q in zip(a,a[1:]));print('tamam',BOY,a[0],a[-1])
