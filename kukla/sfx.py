"""Deneme için kodla üretilen efektler (telif yok): adım, bardak, kâğıt, pat, gölge."""
import numpy as np, wave, re, json
SR=48000; x=np.zeros(int(19*SR)); r=np.random.default_rng(3)
def koy(t,s,g): i=int(t*SR); n=min(len(s),len(x)-i); x[i:i+n]+=s[:n]*g
def gur(d,a,b):   # bant sınırlı gürültü
    n=int(d*SR); f=np.fft.rfft(r.standard_normal(n)); h=np.fft.rfftfreq(n,1/SR); f[(h<a)|(h>b)]=0; s=np.fft.irfft(f,n); return s/np.abs(s).max()
T=lambda d: np.arange(int(d*SR))/SR
adim=lambda: np.sin(2*np.pi*95*T(.12))*np.exp(-T(.12)*45)+gur(.12,300,1800)*np.exp(-T(.12)*70)*.4
cam=lambda f: sum(np.sin(2*np.pi*f*k*T(.35))*np.exp(-T(.35)*(16+6*k))/k for k in (1,2.76,5.4))
kagit=lambda d: gur(d,1500,9000)*np.sin(np.pi*T(d)/d)**.7*(.6+.4*np.sin(2*np.pi*23*T(d)))
pop=lambda f=420: np.sin(2*np.pi*(f*T(.14)+900*T(.14)**2))*np.exp(-T(.14)*26)
R=json.loads(re.search(r'= (.*);',open('src/replik.js').read())[1]); S=[max(0,q['t']-.12) for q in R]
for i in range(5): koy(.08+i/4.4,adim(),.5)
for i,f in enumerate((2100,2500,2300)): koy(1.12+i*.07,cam(f),.10)
koy(S[1]+.15,pop(),.4); koy(S[1]+.3,pop(560),.3)
koy(S[2],kagit(.5),.35)
for i in range(4): koy(S[3]+.25+i*.55,cam(620+90*i),.10); koy(S[3]+.25+i*.55,adim(),.25)
koy(S[4],kagit(.35),.25); koy(S[4]+1.72,kagit(.45),.45)
koy(S[5]+.08,pop(330),.35); koy(S[5]+1.75,np.sin(2*np.pi*58*T(.6))*np.sin(np.pi*T(.6)/.6),.6)
w=wave.open('assets/sfx.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(x*.6,-1,1)*32767).astype('<i2').tobytes()); w.close(); print(np.abs(x).max())
