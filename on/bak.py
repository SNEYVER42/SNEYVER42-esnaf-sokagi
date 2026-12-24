"""python3 on/bak.py <ad> [oran=.6] [çekimler a-b] [genişlik] -> /tmp/b_<ad>.jpg"""
import subprocess,sys,numpy as np
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor as E
ad=sys.argv[1];o=float(sys.argv[2]) if len(sys.argv)>2 else .6;W=int(sys.argv[4]) if len(sys.argv)>4 else 288;H=W*16//9
r=lambda a,b:subprocess.run(['on/film',ad,str(W),str(H),str(a),str(b)],capture_output=True)
c=[max(0,int(x)) for x in r('cekim',0).stdout.split()];n=int(r('sure',0).stdout);c.append(n);K=list(range(len(c)-1))
if len(sys.argv)>3 and sys.argv[3]!='-':a,b=map(int,sys.argv[3].split('-'));K=K[a:b+1]
f=[int(c[i]+(c[i+1]-c[i])*o) for i in K]
with E(2) as e:B=list(e.map(lambda q:r(q,1),f))
for q,b in zip(f,B):
    if len(b.stdout)!=W*H*3:print('HATA',q,b.returncode,b.stderr[-200:])
S=min(8,len(K));im=Image.new('RGB',(S*W,-(-len(K)//S)*H))
for i,b in enumerate(B):
    if len(b.stdout)==W*H*3:
        p=Image.frombytes('RGB',(W,H),b.stdout);ImageDraw.Draw(p).text((4,4),f'{K[i]}/{f[i]}',fill=(255,0,0));im.paste(p,(i%S*W,i//S*H))
S and im.save(f'/tmp/b_{ad}.jpg',quality=88);print(n,len(c)-1,c)
