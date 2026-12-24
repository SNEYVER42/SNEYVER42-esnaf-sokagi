"""python3 on/ses_on.py <ad> -> out/fon_<ad>.wav (kodla üretilen ortam + efekt), süreyi yazar"""
import json,sys,math,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
ad=sys.argv[1];J=json.load(open(f'on/ses/{ad}.json'));W=J['kelime'];S=J['satir'];B=J.get('bas',.12)
D=J.get('son') or int(round(max(J['sure'],W[-1][2]+B)+B+1.1,3)*30)/30
SR=48000;N=int(D*SR);r=np.random.default_rng(sum(map(ord,ad)));x=np.zeros(N);t_=np.arange(N)/SR
T=lambda d:np.arange(int(d*SR))/SR
def f(a,lo=None,hi=None,n=2):
    if hi:a=sosfilt(butter(n,hi,'low',fs=SR,output='sos'),a)
    if lo:a=sosfilt(butter(n,lo,'high',fs=SR,output='sos'),a)
    return a
nr=lambda a:a/(abs(a).max()+1e-9);g=lambda d:r.standard_normal(int(d*SR))
def ek(t,a,k):
    i=int(max(0,t)*SR);a=a[:max(0,N-i)];x[i:i+len(a)]+=a*k
at=lambda L,w=0:W[S[L]+w][1]+B
son=lambda L,w=0:at(L,w)
osc=lambda h,d:np.sin(2*np.pi*np.cumsum(h if np.ndim(h) else np.full(int(d*SR),h))/SR)
def tok(t,h=160,k=.12,s=16,d=.4):u=T(d);ek(t,osc(h*(1+.3*np.exp(-u*60)),d)*np.exp(-u*s)+.3*osc(h*2.3,d)*np.exp(-u*s*2)+.12*nr(f(g(d),500,4000))*np.exp(-u*150),k)
def kut(t,k=.3):tok(t,62,k,8,.7);u=T(.2);ek(t,nr(f(g(.2),120,900))*np.exp(-u*30),k*.6)
def vis(t,d=.3,k=.07,a=600,b=3500):u=T(d)/d;ek(t,nr(f(g(d),a,b))*np.sin(np.pi*u)**2,k)
def ding(t,h=880,k=.07,d=1.2):u=T(d);ek(t,sum(osc(h*c,d)*np.exp(-u*s)*a for c,s,a in[(1,4,1),(2.76,7,.45),(5.4,12,.25)]),k)
def pop(t,k=.09,h=420):u=T(.12);ek(t,osc(h*(1+1.4*u/.12),.12)*np.exp(-u*28),k)
def adim(a,b,hz=2.4,k=.05):
    for q in np.arange(a,b,1/hz):u=T(.09);ek(q+r.uniform(-.015,.015),nr(f(g(.09),200,1800))*np.exp(-u*55),k*r.uniform(.8,1.2))
def citir(t,k=.08,n=5):
    for i in range(n):u=T(.035);ek(t+i*.045+r.uniform(0,.02),nr(f(g(.035),900,6000))*np.exp(-u*110),k*r.uniform(.5,1))
def kagit(t,d=.3,k=.05):u=T(d)/d;m=np.repeat(r.random(int(d*60)+1),SR//60+1)[:int(d*SR)];ek(t,nr(f(g(d),1200,7000)*f(m,None,90))*np.sin(np.pi*u)**.6,k)
def gicir(t,d=.6,k=.04,h=420):v=T(d);ek(t,nr(f(osc(h+30*np.sin(v*9),d)**9,350,2600))*np.sin(np.pi*v/d)*(.6+.4*np.sin(v*70)),k)
def damla(t,k=.08,h=700):u=T(.18);ek(t,osc(h*(1+1.8*u),.18)*np.exp(-u*26),k)
def su_(t,d=.7,k=.08):
    v=T(d);ek(t,nr(f(g(d),250,2200))*np.minimum(1,v/.03)*np.exp(-v*4.5/d),k)
    for q in np.sort(r.uniform(0,d,9)):damla(t+q,k*.35,r.uniform(400,900))
def marti(t,k=.09,p=1.,n=1):
    for i in range(n):
        d=.42;v=T(d);h=(980+520*np.sin(np.pi*np.minimum(1,v/.3)))*p*(1-.25*v);y=osc(h,d)+.6*osc(h*2.02,d)+.35*osc(h*3.05,d);ek(t+i*.36,nr(f(y*(1+.35*np.sin(2*np.pi*31*v)),500,5200))*np.minimum(1,v/.03)*np.minimum(1,(d-v)/.12),k*(1-.12*i))
def cirp(a,b,k=.05,hz=6):
    for q in np.arange(a,b,1/hz):v=T(.12);ek(q,nr(f(g(.12),160,1300))*np.sin(np.pi*v/.12)**2,k)
def vizz(a,b,k=.045,h=560,kapi=.05):
    d=b-a;v=T(d);hh=h*(1+.035*np.sin(v*7.3)+.03*np.sin(v*3.1+1));y=osc(hh,d)+.5*osc(hh*2,d)+.3*osc(hh*3,d);ek(a,nr(f(y,300,3800))*(.55+.45*np.sin(v*2.7+.6)**2)*np.minimum(1,v/kapi)*np.minimum(1,(d-v)/kapi),k)
def horoz(t,k=.14,p=1.):
    for t0,d,h0,h1 in[(0,.14,520,640),(.18,.13,640,700),(.35,.16,680,760),(.55,.75,860,520)]:
        v=T(d);h=(h0+(h1-h0)*(v/d)**(1 if d<.5 else 2)+(90*np.sin(np.pi*v/d) if d>.5 else 0))*p;y=sum(osc(h*c,d)*a for c,a in[(1,1),(2,.8),(3,.55),(4,.3)]);ek(t+t0,nr(f(y*(1+.25*np.sin(2*np.pi*47*v)),350,4200))*np.minimum(1,v/.02)*np.minimum(1,(d-v)/.06),k)
def tavuk(t,k=.07,n=3):
    for i in range(n):d=.09;v=T(d);h=(620-160*v/d)*r.uniform(.92,1.1);ek(t+i*.19+(.06 if i==n-1 else 0),nr(f(osc(h,d)+.7*osc(h*2,d)+.4*osc(h*3,d),400,3600))*np.sin(np.pi*v/d)**.7,k)
def keci(t,k=.10,d=.7,p=1.):v=T(d);h=(410-60*v)*p*(1+.02*np.sin(2*np.pi*9*v));y=np.sign(osc(h,d))*.6+osc(h,d);ek(t,nr(f(y,500,2400))*(.55+.45*np.sign(np.sin(2*np.pi*11*v)))*np.minimum(1,v/.05)*np.minimum(1,(d-v)/.18),k)
def pengu(t,k=.07,p=1.):d=.32;v=T(d);h=(330+70*np.sin(np.pi*v/d))*p;ek(t,nr(f(np.sign(osc(h,d)),400,1700))*np.sin(np.pi*v/d)**.6*(.7+.3*np.sin(2*np.pi*38*v)),k)
def ruzgar(a,b,k=.09,lo=180,hi=900):d=b-a;v=T(d);ek(a,nr(f(g(d),lo,hi))*(.6+.4*np.sin(v*1.7+1)*np.sin(v*.6))*np.minimum(1,v/.3)*np.minimum(1,(d-v)/.3),k)
def deniz(a,b,k=.05):
    d=b-a;v=T(d);ek(a,nr(f(g(d),120,900))*(.45+.55*np.sin(np.pi*v/3.4)**2)*np.minimum(1,v/.2)*np.minimum(1,(d-v)/.3),k)
def cirit(a,b,k=.012):d=b-a;v=T(d);ek(a,np.sin(2*np.pi*4300*v)*(np.sin(2*np.pi*19*v)>0)*(np.sin(2*np.pi*.9*v)>.1),k)
def kus(a,b,k=.018):
    for q in np.arange(a,b,.9):
        for i in range(r.integers(2,5)):d=.08;v=T(d);ek(q+r.uniform(0,.4)+i*.11,osc(r.uniform(2600,3800)*(1+.12*np.sin(v*60)),d)*np.sin(np.pi*v/d),k*r.uniform(.4,1))
def ugul(a,b,k=.04,lo=350,hi=1500):
    d=b-a;v=T(d);c=sum(f(np.sign(osc(r.uniform(120,260)*(1+.05*np.sin(2*np.pi*r.uniform(.6,2.4)*v+r.uniform(0,6))),d)),lo,hi)*(.5+.5*np.sin(2*np.pi*r.uniform(1.5,4)*v+r.uniform(0,6)))for _ in range(10));ek(a,nr(c)*np.minimum(1,v/.25)*np.minimum(1,(d-v)/.3),k)
def kapi(t,k=.26):kut(t,k);u=T(.08);ek(t+.05,nr(f(g(.08),900,4200))*np.exp(-u*70),k*.45);tok(t+.07,310,k*.3,40,.15)
def horul(t,k=.06):d=1.1;v=T(d);ek(t,nr(f(g(d),90,420)*(.5+.5*np.sign(np.sin(2*np.pi*24*v))))*np.sin(np.pi*v/d)**1.5,k)
def bitis(t,k=.10):
    for i,h in enumerate([392,330,262]):ding(t+i*.13,h,k*.6,.5)
def tada(t,k=.05):
    for i,h in enumerate([523,659,784,1047]):ding(t+i*.07,h,k,.9)
def oku(a):exec(open('on/efekt.py').read(),globals());EF[a]()
oku(ad)
y=x*np.minimum(1,t_/.03)*np.minimum(1,(D-t_)/.15);import os;os.makedirs('out',exist_ok=True)
wavfile.write(f'out/fon_{ad}.wav',SR,np.int16(np.tanh(y*1.15)*30000));print(round(D,3))
