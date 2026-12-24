"""Efekt sesleri (kodla sentez, telifsiz): python3 ses.py <sahne> → out/<sahne>.wav"""
import numpy as np,sys,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;s=sys.argv[1];D=dict(ipek=11,kurt=9.5,sinan=13.6,astro=8.45+2.08+2.3)[s];N=int(D*SR);x=np.zeros(N);r=np.random.default_rng(4)
T=lambda d:np.arange(int(d*SR))/SR
def f(a,lo=None,hi=None):
    if hi:a=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),a)
    if lo:a=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),a)
    return a
def ekle(t,a,g):
    i=int(t*SR)
    if i<N:a=a[:N-i];x[i:i+len(a)]+=a*g
gur=lambda d:r.standard_normal(int(d*SR))
def norm(a):return a/(abs(a).max()+1e-9)
def ruzgar(g,hi=600):a=norm(f(gur(D),120,hi));ekle(0,a*(.6+.4*np.sin(T(D)*.9)*np.sin(T(D)*.37+1)),g)
def tel(t,h,d=2.5,g=.1):u=T(d);ekle(t,sum(np.sin(2*np.pi*h*k*u*(1+.0004*k*k))*np.exp(-u*(1.6+k*1.1))/k for k in range(1,7)),g)
def vur(t,h=55,d=1.2,g=.5):u=T(d);ekle(t,np.sin(2*np.pi*(h*u+h*.35*(1-np.exp(-u*18))/18*8))*np.exp(-u*4.5),g)
def hus(t,d=.8,g=.2,lo=300,hi=3500):u=T(d)/d;ekle(t,norm(f(gur(d),lo,hi))*np.sin(np.pi*u)**2,g)
def yas(H,g):u=T(D);ekle(0,sum(np.sin(2*np.pi*h*u+k)+.5*np.sin(2*np.pi*h*1.004*u) for k,h in enumerate(H))*np.minimum(1,u/1.5)*np.minimum(1,(D-u)/1.5),g)
if s=='ipek':
    ruzgar(.05);yas([73.4,110,146.8],.028);G=[293.7,311.1,370,392,440,466.2,554.4,587.3]
    for i,t in enumerate([.7,1.9,2.9,3.9,4.6,5.4,6.1,7.4]):tel(t,G[i%8],2.6,.09);vur(t,60,.8,.22);hus(t-.25,.5,.05)
    for i,t in enumerate(np.arange(1,7.6,.42)):vur(t,95 if i%2 else 70,.35,.12)
    hus(7.2,2.6,.12);vur(8.4,45,2.5,.45);[tel(8.4+k*.07,h,3,.05) for k,h in enumerate([293.7,370,440,587.3])]
if s=='kurt':
    ruzgar(.09,900);PER=.46;t=0.
    while t<4.7:
        for o in(0,.12,.5,.62):
            q=t+o*PER
            if q<4.75:d=.09;ekle(q,norm(f(gur(d),900,6000))*np.exp(-T(d)*45),.11);vur(q,80,.14,.2)
        t+=PER
    d=1.05;u=T(d)/d;ekle(4.7,norm(f(gur(d),700,7000))*np.minimum(1,u*12)*(1-u)**1.2,.3);ekle(4.7,norm(f(gur(d),200,900))*(1-u),.12)
    d=.25;ekle(5.72,norm(f(gur(d),1500,8000))*np.exp(-T(d)*30),.25);vur(5.72,110,.3,.2)
    for t in(5.5,6.7,6.95,7.9,8.1):
        d=.13;u=T(d);ekle(t,np.sin(2*np.pi*(3200*u+5200*u*u))*np.sin(np.pi*u/d)**2,.07)
    for i in range(5):hus(5.95+i*.75,.42,.05,500,2200)
    yas([110,164.8],.016);tel(6.3,440,3,.05);tel(7.2,554.4,3,.05);tel(8.1,659.3,3,.05)
if s=='sinan':
    ruzgar(.025);yas([98,146.8,196],.018);vur(.1,50,2,.3);hus(2.2,2.1,.1,150,1200);ekle(2.4,norm(f(gur(1.9),60,260))*np.sin(np.pi*T(1.9)/1.9),.16);hus(4.9,1.1,.07)
    for i in range(6):tel(4.4+i*.09,392*2**([0,2,4,7,9,12][i]/12),1.6,.05)
    for n in range(7):
        t=8.42+n*.62
        if t<12.8:vur(t,130,.9,.13);tel(t+.9,587.3,1.8,.045);tel(t+1.0,880,1.8,.025)
if s=='astro':
    yas([130.8,196,246.9],.012)
    for i,t in enumerate(np.arange(.1,10.4,.5)):
        d=.18;u=T(d);h=[261.6,329.6,392,329.6][i%4];ekle(t,np.sin(2*np.pi*h*u)*np.exp(-u*22),.07)
    hus(.5,.7,.06);vur(2.1,90,.4,.35);vur(2.2,75,.3,.2);hus(4.65,.35,.08);hus(8.2,.35,.08)
    d=.9;u=T(d);ekle(10.75,np.sin(2*np.pi*(420*u-150*u*u))*np.exp(-u*1.5)*(.8+.2*np.sin(u*38)),.13)
    hus(10.7,.9,.14);ekle(11.1,norm(f(gur(1.7),400,3000))*(.6+.4*np.sin(T(1.7)*70)),.05)
    for i,h in enumerate([311,293.7,277.2,261.6]):tel(11.25+i*.26,h,.8 if i<3 else 1.6,.12)
u=np.arange(N)/SR;x*=np.minimum(1,u/.15)*np.minimum(1,(D-u)/.4);wavfile.write(f'out/{s}.wav',SR,np.int16(np.tanh(x*1.6)*26000))
