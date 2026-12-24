"""Televizyon videosunun fon ve efekt sesleri (kodla, telifsiz): python3 ses_tv.py -> out/fon.wav"""
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=58.6;N=int(D*SR);r=np.random.default_rng(31);fon=np.zeros(N);x=np.zeros(N);B=.3
T=lambda d:np.arange(int(d*SR))/SR
def f(a,lo=None,hi=None,n=2):
    if hi:a=sosfilt(butter(n,hi,'low',fs=SR,output='sos'),a)
    if lo:a=sosfilt(butter(n,lo,'high',fs=SR,output='sos'),a)
    return a
nr=lambda a:a/(abs(a).max()+1e-9);g=lambda d:r.standard_normal(int(d*SR))
def ek(t,a,k,y=None):
    y=x if y is None else y;i=int(t*SR);a=a[:max(0,N-i)];y[i:i+len(a)]+=a*k
def zarf(P):return np.interp(np.arange(N)/SR,*zip(*P))
# oda/dış ortam: içeride kısık oda sesi, dışarıda hafif rüzgâr, gece cırcır böceği
DIS=[(0,1.3),(7.95,11.02),(12.0,13.62),(15.45,25.2),(28.62,41.12),(43.2,44.22),(45.38,51.32),(57.3,D)]
m=np.zeros(N)
for a,b in DIS:m[int(a*SR):int(b*SR)]=1
m=np.convolve(m,np.ones(1201)/1201,'same')
u=T(D);fon+=nr(f(g(D),160,850))*(.6+.4*np.sin(u*1.3)*np.sin(u*.47))*.05*m+nr(f(g(D),70,300))*.02*(1-m)
gece=m*(u>38.9);fon+=np.sin(2*np.pi*4300*u)*(np.sin(2*np.pi*19*u)>0)*(np.sin(2*np.pi*.9*u)>.1)*.006*gece
# karıncalar: televizyon hışırtısı (cızırtı olmasın diye tizi kesik, çok kısık)
def kar_(a,b,k):
    d=b-a;v=T(d);ek(a,nr(f(g(d),500,3800))*np.minimum(1,v/.03)*np.minimum(1,(d-v)/.05),k)
for a,b,k in[(6.7,7.95,.06),(11.02,12.0,.05),(14.75,15.45,.055),(27.1,27.7,.05),(29.45,30.72,.035),(33.55,34.7,.03),(53.97,54.2,.045)]:kar_(a,b,k)
def terlik(t,k=.05):u=T(.09);ek(t,nr(f(g(.09),350,2400))*np.exp(-u*60),k);ek(t+.05,nr(f(g(.05),900,4000))*np.exp(-T(.05)*110),k*.5)
def tok(t,h,k,s=14,d=.5):u=T(d);ek(t,np.sin(2*np.pi*(h*u+h*.02*(1-np.exp(-u*40))))*np.exp(-u*s)+.35*np.sin(2*np.pi*h*2.31*u)*np.exp(-u*s*1.8)+.12*nr(f(g(d),500,4000))*np.exp(-u*160),k)
def kagit(t,d,k):u=T(d)/d;a=f(g(d),1200,7000)*(r.random(int(d*SR))**.2);m=np.repeat(r.random(int(d*60)+1),SR//60+1)[:int(d*SR)];ek(t,nr(a*f(m,None,90))*np.sin(np.pi*u)**.6,k)
def adim(a,b,hz,k=.05):
    for q in np.arange(a,b,np.pi/hz):terlik(q+r.uniform(-.015,.015),k*r.uniform(.8,1.2))
adim(1.3,3.3,7.5,.07);adim(18.78,19.15,12);adim(51.32,52.3,6.4,.07)
for i in range(8):adim(37.3+i*.05,38.9,9,.02);adim(49.05+i*.05,51.2,8.6,.02)
def madeni(t,h,k,d=1.0):v=T(d);ek(t,sum(np.sin(2*np.pi*h*c*v)*np.exp(-v*s)*a for c,s,a in[(1,5,1),(2.76,8,.5),(5.4,13,.3)]),k)
def gicir(t,d,k,h=520):v=T(d);ek(t,nr(f(np.sin(2*np.pi*(h*v+30*np.sin(v*9)))**9,350,2600))*np.sin(np.pi*v/d)*(.6+.4*np.sin(v*70)),k)
gicir(.1,1.0,.03);gicir(9.25,.75,.045);gicir(12.1,.65,.045,470)
kagit(4.75,.4,.06);tok(5.15,150,.05,22);tok(6.28,240,.16,30,.25);tok(6.72,90,.12,14)
for q in np.arange(7.98,9.2,.21):tok(q,r.uniform(230,270),.08,26,.25)
for q in(15.75,19.72,20.24,20.78,21.75,23.5,46.8):kagit(q,.14,.05)
tok(27.62,300,.05,30,.2);tok(30.75,300,.04,30,.2)
madeni(33.05,620,.12,1.6);madeni(33.25,640,.05);madeni(35.2,1650,.06,.7);madeni(36.12,1500,.05,.6)
# çaydanlık fokurtusu
for q in np.sort(r.uniform(25.2,27.05,36)):v=T(.05);h_=r.uniform(260,560);ek(q,np.sin(2*np.pi*(h_*v+h_*4*v*v))*np.exp(-v*60),.03)
# karga
def gak(t,k,p=1.):
    d=.3;v=T(d);h_=(430-190*v)*p*(1+.03*np.sin(2*np.pi*38*v));y_=np.sign(np.sin(2*np.pi*np.cumsum(h_)/SR));ek(t,nr(f(y_,700,1900)+.5*f(y_,2100,2900)+.35*f(g(d),900,2600))*np.minimum(1,v/.02)*np.exp(-v*7),k)
gak(.75,.05);gak(17.0,.035,1.1);gak(35.75,.07);gak(36.6,.08,1.05);gak(47.62,.04,.95);gak(50.3,.05);gak(57.78,.13);gak(58.12,.09,.94)
for a,b in[(35.7,37.2),(49.1,51.2)]:
    for q in np.arange(a,b,.185):v=T(.12);ek(q,nr(f(g(.12),180,1300))*np.sin(np.pi*v/.12)**2,.05)
# maç uğultusu ve gol bağırışı: içeride açık, dışarıdan duvar ardından
def kalabalik(a,b,k,ust,at=.08):
    d=b-a;v=T(d);c=sum(f(np.sign(np.sin(2*np.pi*np.cumsum(r.uniform(130,300)*(1+.05*np.sin(2*np.pi*r.uniform(.6,2.4)*v+r.uniform(0,6))))/SR)),500,1200)*(.5+.5*np.sin(2*np.pi*r.uniform(1.5,4)*v+r.uniform(0,6)))for _ in range(16));ek(a,nr(f(nr(c)+.7*nr(f(g(d),400,1700)),200,ust))*np.minimum(1,v/at)*np.minimum(1,(d-v)/.25),k)
kalabalik(41.12,43.25,.05,1600,.3);kalabalik(43.2,44.25,.02,420);kalabalik(44.22,45.42,.24,2600);kalabalik(45.38,48.9,.06,430)
tok(52.38,75,.2,9,.6);gicir(52.4,.3,.03,300);tok(53.93,240,.16,30,.25)
# kapanış: televizyon sönerken inen ince ses (marşın ezgisi kullanılmadı)
v=T(.75);ek(55.95,np.sin(2*np.pi*(1500*v-850*v*v))*np.exp(-v*4),.04);tok(55.95,180,.14,24)
y=fon+x;t=np.arange(N)/SR;y*=np.minimum(1,t/.03)*np.minimum(1,(D-t)/.12);wavfile.write('out/fon_tv.wav',SR,np.int16(np.tanh(y*1.15)*30000))
