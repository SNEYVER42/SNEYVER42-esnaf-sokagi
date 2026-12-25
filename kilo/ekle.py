# python3 kilo/ekle.py [ilk son] → out/kilo.sessiz.mp4 : üç çizerin karelerini sıraya dizer, altyazı ve başlıkları yazar
# girdiler: kilo/bl/NNNN.jpg (Blender), kilo/cpp/NNNN-MMMM.mp4 (C++), baski.py (canlı)
import sys,os,glob,math,subprocess,numpy as np,cv2
A=[int(x) for x in sys.argv[1:3]];K=os.path.dirname(os.path.abspath(__file__));os.chdir(f'{K}/..');sys.argv=['yazi','kilo'];sys.path[:0]=[K,'on']
import akis as Z,baski
from yazi_f import yaz
W,H=1440,2560;at=Z.at;ilk,son=(A+[0])[:2] if A else (0,Z.TOP);sek=lambda t:0 if t<=0 else 1 if t>=1 else 1-2**(-9*t)*math.cos(13*t);cl=lambda x:min(1,max(0,x))
B_,S_,K_=(255,255,255),(250,196,84),(255,240,200);G={}
def png(m,p,r,en=1300):
    if (m,p,r) not in G:G[m,p,r]=np.asarray(yaz(m,p,r,en=en,kon=13 if p>150 else 9))
    return G[m,p,r]
def koy(im,m,p,r,y,k=1.,a=1.,en=1300):   # y: 0..1 dikey merkez
    if k<=.02 or a<=0:return
    q=png(m,p,r,en);h,w=q.shape[:2];X=W/2-w*k/2;Y=y*H-h*k/2;x0,y0=max(0,int(X)-2),max(0,int(Y)-2);x1,y1=min(W,int(X+w*k)+3),min(H,int(Y+h*k)+3)
    M=np.float32([[k,0,X-x0],[0,k,Y-y0]]);f=q.astype(np.float32);f[...,:3]*=f[...,3:]/255;f=cv2.warpAffine(f,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR)*a;s=im[y0:y1,x0:x1];s[:]=np.clip(s*(1-f[...,3:]/255)+f[...,:3],0,255).astype(np.uint8)
def altyazi(im,t):
    for i,(m,a,b) in enumerate(Z.KEL):
        a+=Z.BAS-.03;b=min(Z.KEL[i+1][1]+Z.BAS-.03 if i+1<len(Z.KEL) else 99,b+Z.BAS+.45)
        if a<=t<b:return koy(im,m.strip('.,:!?')+('?' if '?' in m else '!' if '!' in m else ''),124,B_,.765,.82+.18*sek((t-a)/.12))
def baslik(im,t,s):
    if s=='depo':
        q=1-cl((t-3.1)/.2);koy(im,'826 MİLYAR LİRA',200,S_,.115,1+.05*math.exp(-9*t),q);koy(im,'NAKİT OLSA NASIL TAŞINIR?',112,B_,.190,1+.05*math.exp(-9*t),q)
    elif s=='zarf':koy(im,'ASGARİ ÜCRETLİYE DAĞITSAN',112,K_,.086,sek((t-at(2)+.05)/.35));koy(im,'KAÇ LİRA DÜŞER?',215,S_,.168,sek((t-at(2,3)+.05)/.35))
    elif s=='kantar':koy(im,'PARAYI TARTTIK',116,K_,.105,sek((t-at(8)+.05)/.35))
    elif s=='altin':koy(im,'135 TON ALTIN',230,S_,.125,sek((t-at(18,1)+.05)/.35));koy(im,'25 Aralık fiyatıyla, yaklaşık',100,K_,.205,1,cl((t-at(18,5))/.25))
CP=sorted((int(os.path.basename(p)[:4]),int(os.path.basename(p)[5:9]),p) for p in glob.glob('kilo/cpp/*.mp4'));cap=[None,None,-1]
def cpp(n):
    for a,b,p in CP:
        if a<=n<b:
            if cap[1]!=p:cap[:]=[cv2.VideoCapture(p),p,a]
            while True:
                ok,f=cap[0].read();assert ok,(n,p);cap[2]+=1
                if cap[2]>n:return f[...,::-1].copy()
    raise SystemExit(f'C++ karesi yok {n}')
def kare(n):
    a,b,c,s=next(q for q in Z.ARALIK if q[0]<=n<q[1]);t=n/30
    if c=='k':return baski.kare(n)
    if c=='c':im=cpp(n)
    else:
        im=cv2.imread(f'kilo/bl/{n:04d}.jpg');assert im is not None,n;im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)[...,::-1];im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),1.6),-.35,0)
    baslik(im,t,s);altyazi(im,t);return im
if __name__=='__main__':
    if len(A)==1:
        cv2.imwrite(f'/tmp/e{ilk:04d}.jpg',cv2.resize(kare(ilk)[...,::-1],(540,960),interpolation=cv2.INTER_AREA));sys.exit()
    os.makedirs('out',exist_ok=True);p=subprocess.Popen('ffmpeg -nostdin -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1440x2560 -framerate 30 -i - -vf noise=c0s=3:c0f=t,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -crf 18 -preset medium -maxrate 12M -bufsize 24M -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709'.split()+[f'out/kilo.sessiz{"" if not A else f"_{ilk:04d}"}.mp4'],stdin=subprocess.PIPE)
    for n in range(ilk,son):p.stdin.write(np.ascontiguousarray(kare(n)).tobytes())
    p.stdin.close();assert p.wait()==0
