"""Her çekimde kafaların tamamını kadraja alan sabit kamera kaydırma/uzaklaştırma payını bulur -> on/kadraj.hpp
kullanım: kadraj.py  (önce derle.sh; kadraj.hpp boşken çalıştırılır)"""
import subprocess,collections,math,sys
F="misafir marti sivri horoz kapi iglo kanepe kale karpuz ada karinca".split()
T=math.tan(math.radians(21));FOV={}
ATLA={('marti',None)}
EL={}  # elle: (film,çekim):(dx,dy,k) ya da None (dokunma)
try:exec(open('on/kadraj_el.py').read())
except FileNotFoundError:pass
out=["// otomatik: python3 on/kadraj.py","const int kd_=[]{"]
for a in F:
    r=subprocess.run(['on/film',a,'1','640','denet','8'],capture_output=True,text=True).stdout
    S=collections.defaultdict(lambda:collections.defaultdict(list))
    for l in r.splitlines():
        _,c,k,ad,x,y,z,br,kd=l.split();
        if ad.startswith(('karinca','sivri')):continue
        S[int(c)][ad].append(tuple(map(float,(x,y,z,br,kd))))
    for c,B in sorted(S.items()):
        if (a,c) in EL:
            if EL[a,c]:out.append('KADRAJ["%s"][%d]={%.3ff,%.3ff,%.3ff};'%(a,c,*EL[a,c]))
            continue
        ty=T;tx=T*9/16;pts=[]
        for ad,L in B.items():
            q=min(L,key=lambda q:abs(q[0]/q[2])) # en ortadaki an
            if abs(q[0]/q[2])>tx*1.35 or abs(q[1]/q[2])>ty*1.15:continue # kadraj dışı kalması istenmiş
            if q[3]/q[2]<tx*.10:continue # uzak, küçük
            for o in L:
                if abs(o[0]/o[2]-q[0]/q[2])<tx*.25:pts.append(o)
        if not pts:continue
        kd=pts[0][4];best=None
        for ki in range(0,45):
            k=1+ki*.03;dz=kd*(k-1)
            lo=max((p[0]+p[3])-(p[2]+dz)*tx*.93 for p in pts);hi=min((p[0]-p[3])+(p[2]+dz)*tx*.93 for p in pts)
            yl=max((p[1]+p[3]*(1.8 if a=='kale' else 1.15))-(p[2]+dz)*ty*.97 for p in pts)
            if lo<=hi:
                dx=min(max(0,lo),hi) if lo>0 or hi<0 else 0
                if lo>0:dx=lo
                elif hi<0:dx=hi
                best=(dx/kd,max(0,yl)/kd,k);break
        if best and (abs(best[0])>.002 or best[1]>.002 or best[2]>1):
            out.append('KADRAJ["%s"][%d]={%.3ff,%.3ff,%.3ff};'%(a,c,*best));print(a,c,'%.2f %.2f %.2f'%best)
        if not best:print('SIGMADI',a,c)
out.append("return 0;}();")
open('on/kadraj.hpp','w').write("\n".join(out)+"\n")
