"""Yağmur videosunun fon ve efekt sesleri (kodla, telifsiz): python3 ses.py -> out/fon.wav"""
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=58.6;N=int(D*SR);r=np.random.default_rng(12);fon=np.zeros(N);x=np.zeros(N);B=.3
T=lambda d:np.arange(int(d*SR))/SR
def f(a,lo=None,hi=None,n=2):
    if hi:a=sosfilt(butter(n,hi,'low',fs=SR,output='sos'),a)
    if lo:a=sosfilt(butter(n,lo,'high',fs=SR,output='sos'),a)
    return a
nr=lambda a:a/(abs(a).max()+1e-9);g=lambda d:r.standard_normal(int(d*SR))
def ek(t,a,k,y=None):
    y=x if y is None else y;i=int(t*SR);a=a[:max(0,N-i)];y[i:i+len(a)]+=a*k
def zarf(P):return np.interp(np.arange(N)/SR,*zip(*P))
# yağmur: yumuşak hışırtı + tek tek damlalar; güneşte susar, sonda geri gelir
ya=zarf([(0,1),(19.2,1),(19.6,.8),(37.6,1),(37.9,.12),(43,.12),(43.2,1),(47.6,1),(50,.8),(50.4,0),(57.1,0),(57.6,1),(D,1)])
hs=nr(f(g(D),700,5200))*(.8+.2*np.sin(T(D)*.7)*np.sin(T(D)*.23));al=nr(f(g(D),120,480));fon+=(hs*.055+al*.03)*ya
for _ in range(1500):
    t=r.uniform(0,D-.1);d=.03;u=T(d);h=r.uniform(900,2600);ek(t,np.sin(2*np.pi*(h*u+h*3*u*u))*np.exp(-u*170),r.uniform(.004,.02)*ya[int(t*SR)],fon)
# rüzgâr
w=nr(f(g(D),180,900));fon+=w*(.6+.4*np.sin(T(D)*5)*np.sin(T(D)*1.7))*zarf([(0,0),(34.3,0),(35.2,.13),(36.4,.1),(37.6,0),(D,0)])
def terlik(t,k=.05):u=T(.09);ek(t,nr(f(g(.09),350,2400))*np.exp(-u*60),k);ek(t+.05,nr(f(g(.05),900,4000))*np.exp(-T(.05)*110),k*.5)
for a,b,hz in[(4.2,7.7,8.6),(9.9,13.4,8.6),(17.9,22.9,8.6),(23.8,27.9,8.6),(31.8,34.6,8.6),(50.3,55.1,7.4)]:
    for q in np.arange(a,b,np.pi/hz):terlik(q+r.uniform(-.015,.015),.05*r.uniform(.7,1.2))
def tok(t,h,k,s=14,d=.5):u=T(d);ek(t,np.sin(2*np.pi*(h*u+h*.02*(1-np.exp(-u*40))))*np.exp(-u*s)+.35*np.sin(2*np.pi*h*2.31*u)*np.exp(-u*s*1.8)+.12*nr(f(g(d),500,4000))*np.exp(-u*160),k)
def kagit(t,d,k):u=T(d)/d;a=f(g(d),1200,7000)*(r.random(int(d*SR))**.2);m=np.repeat(r.random(int(d*60)+1),SR//60+1)[:int(d*SR)];ek(t,nr(a*f(m,None,90))*np.sin(np.pi*u)**.6,k)
kagit(4.2,.4,.1);kagit(5.8,1.2,.035);ek(7.75,nr(f(g(.12),200,1800))*np.exp(-T(.12)*40),.2) # ıslak şap
kagit(9.85,.3,.07);tok(13.15,120,.3,20);tok(13.42,85,.34,16);kagit(13.15,.4,.09)
# leğen: damlalar davul gibi
for q in np.sort(r.uniform(18.4,23.4,30)):
    yk=1 if 19.45<q<22.1 else .45;tok(q,r.choice([196,220,262,294])*r.uniform(.99,1.01),.085*yk*r.uniform(.6,1.2),18,.3)
for i,q in enumerate([20.72,20.9,21.08,21.26,21.62,21.8,21.89,21.98]):tok(q,[220,262][i%2],.12,17,.3)
u=T(1.3);ek(22.95,sum(np.sin(2*np.pi*h*u)*np.exp(-u*s)*k for h,s,k in[(311,5,1),(842,7,.5),(1630,10,.3),(2490,14,.2)]),.13);tok(22.95,130,.25)
for q in np.sort(r.uniform(24,29.3,16)):tok(q,r.choice([196,220,262]),.03,20,.25)
u=T(.9);ek(28.1,nr(np.sign(np.sin(2*np.pi*(24*u+9*u*u)))*0+f(np.sin(2*np.pi*(24*u+9*u*u))**21,250,1500))*np.sin(np.pi*u/.9),.07) # gıcırtı
u=T(.35);ek(31.05,nr(f(g(.35),300,2200))*np.sin(np.pi*u/.35)**2,.07);tok(31.78,175,.2,9,.5);tok(32.0,190,.09,11,.4) # leğen yere
kagit(32.3,.5,.05);kagit(35.5,1.4,.13)
# kalem
for a,d in[(37.9,.3),(38.15,.35),(38.35,.5),(38.75,.4),(39.1,.35),(40.2,.3),(40.35,.3),(41.45,.35)]:u=T(d);ek(a,nr(f(g(d),1800,6500))*(.55+.45*np.sin(2*np.pi*13*u))*np.sin(np.pi*u/d)**.4,.05)
tok(44.35,105,.28,15);tok(44.92,98,.3,15);[ek(46.1+i*.11,nr(f(g(.02),1500,7000))*np.exp(-T(.02)*300),.13) for i in range(8)]
ek(48.75,nr(f(g(.28),90,1500))*np.exp(-T(.28)*16),.3);tok(48.77,150,.16,22)
def can(t,k):u=T(1.6);ek(t,sum(np.sin(2*np.pi*h*u)*np.exp(-u*s)*a for h,s,a in[(1870,3,1),(3120,4,.5),(4980,6,.35),(6900,9,.2)]),k)
can(50.05,.035);can(50.22,.022)
# kuşlar
for q in np.sort(r.uniform(50.6,56.9,15)):
    d=r.uniform(.06,.13);h=r.uniform(3000,4600)
    for i in range(r.integers(1,4)):u=T(d);ek(q+i*.13,np.sin(2*np.pi*(h*u+r.uniform(-4000,5000)*u*u))*np.sin(np.pi*u/d)**2,.012)
# ıslık: kendi küçük ezgimiz, insan gibi kaymalı ve nefesli
n=[(0,.22,7),(.25,.2,9),(.5,.42,11),(1.0,.2,9),(1.25,.2,11),(1.5,.55,14),(2.2,.2,12),(2.45,.2,11),(2.7,.6,9)];S0=51.15;d=3.6;u=T(d);h=np.interp(u,*zip(*[p for a,b,m in n for p in((a+.03,784*2**(m/12-.6)),(a+b,784*2**(m/12-.6)*r.uniform(.992,1.006)))]));am=f(np.interp(u,*zip(*[p for a,b,m in n for p in((a,0),(a+.04,1),(a+b-.05,.8),(a+b,0))])),None,25);h=h*(1+.006*np.sin(2*np.pi*5.6*u)*np.clip(u%1,0,1));ek(S0,am*(np.sin(2*np.pi*np.cumsum(h)/SR)+.1*nr(f(g(d),1200,4000))),.042)
# ördek
def vak(t,k,p=1.):
    d=.17;u=T(d);h=(250-420*u)*p;s=np.sign(np.sin(2*np.pi*np.cumsum(h)/SR));ek(t,nr(f(s,650,1500)+.7*f(s,2100,2900))*np.minimum(1,u/.012)*np.exp(-u*11),k)
vak(3.62,.09);vak(9.45,.08);vak(15.25,.08);vak(23.35,.09,1.15);vak(37.2,.07);vak(47.3,.06,1.2);vak(56.75,.13);vak(58.05,.08,1.1)
# gök gürültüsü
u=T(1.6);ek(57.0,nr(f(g(1.6),28,170,3))*np.minimum(1,u/.05)*np.exp(-u*1.7)*(.7+.3*np.sin(u*19)),.75)
y=fon+x;t=np.arange(N)/SR;y*=np.minimum(1,t/.03)*np.minimum(1,(D-t)/.12);wavfile.write('out/fon.wav',SR,np.int16(np.tanh(y*1.15)*30000))
