# python3 kilo/ciz.py <kare,kare..|parça/toplam> [ölçek%] [örnek] → kilo/bl/0000.jpg   Gerçekçi para deposu (Blender Cycles). 1 birim = 1 m
import sys,os
K=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[K,f'{K}/../masa'];import akis as Z
exec(open(f'{K}/../masa/ciz.py').read().split('# --- masa: ceviz')[0].replace('from akis import *','from akis import *;OFF=0'))  # malzeme ve geometri yardımcıları
D=K;R.fps=30;sc.view_settings.exposure=-.28
from mathutils import Matrix
def ds(ad,m,me):return m
# --- para: deste, palet
nt=resim('not.png')
def tablo(ad,im,ro=.7):
    n=N(ad);t=n('TexImage',{0:n('UVMap',uv_map='u').outputs[0]},image=im,extension='EXTEND');rn=n('ObjectInfo').outputs['Random'];return n.bag(Base_Color=t.outputs[0],Roughness=ro,Specular_IOR_Level=.25)
UST=tablo('ust',nt)
n=N('kenar');g=n('NewGeometry').outputs['Position'];tc=n('TexCoord').outputs['Object'];z=n('SeparateXYZ',{0:tc}).outputs[2];ln=n.gur(n.esne(tc,(3.,3.,900.)),1.,3,.7);le=n.gur(n.esne(tc,(9.,9.,30.)),1.,3)
KEN=n.bag(Base_Color=n.mix(ln,n.mix(n.ar(le,.35,.65),(.24,.12,.32),(.50,.32,.52)),(.70,.56,.70)),Roughness=.85,Normal=n.kab(ln,.5,.002))
n=N('bant');BAN=n.bag(Base_Color=(.80,.42,.13),Roughness=.6)
def deste(V,Fa,M,U,x,y,z,a,l=.16,w=.072,h=.0100,bant=True):
    """bir deste: üst (banknot), yanlar (kâğıt kenarı), bant"""
    c,s=math.cos(a),math.sin(a);P=lambda i,j,k:(x+i*c-j*s,y+i*s+j*c,z+k)
    def yuz(p,m,u=((0,0),(1,0),(1,1),(0,1))):
        q=len(V);V.extend(p);Fa.append((q,q+1,q+2,q+3));M.append(m);U.extend(u)
    A,B=l/2,w/2;yuz([P(-A,-B,h),P(A,-B,h),P(A,B,h),P(-A,B,h)],0)
    for (i,j),(k,o) in zip([(-A,-B),(A,-B),(A,B),(-A,B)],[(A,-B),(A,B),(-A,B),(-A,-B)]):yuz([P(i,j,0),P(k,o,0),P(k,o,h),P(i,j,h)],1)
    if bant:
        e=.0004;A=.017;B+=e;h+=e;yuz([P(-A,-B,h),P(A,-B,h),P(A,B,h),P(-A,B,h)],2);yuz([P(-A,-B,0),P(A,-B,0),P(A,-B,h),P(-A,-B,h)],2);yuz([P(A,B,0),P(-A,B,0),P(-A,B,h),P(A,B,h)],2)
def ag(ad,V,Fa,M,U,ms):
    o=nes(ad,V,Fa,ms[0],False);[o.data.materials.append(m) for m in ms[1:]];o.data.polygons.foreach_set('material_index',np.array(M,np.int32));o.data.polygons.foreach_set('use_smooth',[False]*len(Fa));uv(o,U);return o
AHS=N('ahs');tc=AHS('TexCoord').outputs['Object'];lf=AHS.gur(AHS.esne(tc,(2.,30.,30.)),1.,5);AHS=AHS.bag(Base_Color=AHS.mix(lf,(.42,.27,.13),(.62,.44,.25)),Roughness=.75,Normal=AHS.kab(lf,.3,.004))
def tahta(yer_=(0,0,0)):
    L=[]
    for i in range(6):L.append(kutu(yer_[0],yer_[1]-.36+i*.144,yer_[2]+.133,1.2,.10,.022,AHS,.003))
    for i in(-.55,0,.55):
        L.append(kutu(yer_[0]+i,yer_[1],yer_[2]+.111,.10,.8,.022,AHS,.003));L.append(kutu(yer_[0]+i,yer_[1],yer_[2]+.011,.10,.8,.022,AHS,.003))
        for j in(-.34,0,.34):L.append(kutu(yer_[0]+i,yer_[1]+j,yer_[2]+.061,.10,.11,.078,AHS,.003))
    return L
KAT=92
def paletkol(ad,s,kat=KAT,eksik=0.):
    """para paleti: yalnız görünen kabuk"""
    q=np.random.default_rng(s);V,Fa,M,U=[],[],[],[];c=bpy.data.collections.new(ad)
    for k in range(kat):
        ka=k*.0102+.145;ust=k==kat-1
        for i in range(7):
            for j in range(11):
                if not(ust or i in(0,6) or j in(0,10)):continue
                if ust and q.random()<eksik:continue
                deste(V,Fa,M,U,(i-3)*.1625+q.normal(0,.0016),(j-5)*.0732+q.normal(0,.0010),ka,q.normal(0,.010)+(pi if q.random()<.5 else 0),bant=True)
    for o in [ag(ad,V,Fa,M,U,(UST,KEN,BAN)),*tahta()]:
        [u.objects.unlink(o) for u in o.users_collection];c.objects.link(o)
    ic=kutu(0,0,.14+kat*.0051,1.12,.78,kat*.0102-.02,KEN,0);sc.collection.objects.unlink(ic);c.objects.link(ic);return c
PAL=[paletkol(f'pal{s}',s) for s in(1,2,3)]
kok=lambda:bpy.data.collections.new('grup')
def koy(g,c,x,y,z=0,a=0,s=1):
    o=bpy.data.objects.new('i',None);o.instance_type='COLLECTION';o.instance_collection=c;g.objects.link(o);o.location=(x,y,z);o.rotation_euler=(0,0,a);o.scale=(s,s,s);return o
# --- depo
n=N('beton');tc=n('TexCoord').outputs['Object'];a_=n.gur(tc,.35,7,.62,.4);b_=n.gur(tc,2.8,6,.65);cz=n.ar(n.gur(n.esne(tc,(.6,9.,1.)),1.,3),.66,.72)
BET=n.bag(Base_Color=n.mix(n.mt('ADD',n.mt('MULTIPLY',a_,.6),n.mt('MULTIPLY',b_,.4)),(.13,.13,.135),(.34,.33,.315)),Roughness=n.mt('SUBTRACT',n.ar(a_,.35,.65,.20,.46),n.mt('MULTIPLY',cz,.08)),Specular_IOR_Level=.5,Normal=n.kab(b_,.05,.01))
SARI=duz('sari',(.75,.45,.02),.55);CEL=duz('cel',(.45,.46,.48),.35,1.);KOYU=duz('koyu',(.03,.032,.036),.45);DUV=duz('duv',(.20,.22,.25),.8);LAM=duz('lam',(1,1,1),.5,0,(1,.86,.66),14.)
zem=kutu(0,10,-.5,60,240,1.,BET,0);depo=kok();sc.collection.children.link(depo)
SR=[-9.8,-8.9,-8.0,-7.1,-5.0,-4.1,-3.2,-2.3,-1.4,1.4,2.3,3.2,4.1,5.0,7.1,8.0,8.9,9.8];q=np.random.default_rng(5)
for x in SR:
    for j in range(46):
        for k in range(1 if abs(x)<2 else 2 if abs(x)<6 else 3):koy(depo,PAL[q.integers(3)],x+q.normal(0,.01),2.2+j*1.25,k*(.145+KAT*.0102)+.002*k,pi/2+(pi if q.random()<.5 else 0)+q.normal(0,.008))
for x in(-.8,.8,-5.7,5.7):depo.objects.link(o:=kutu(x,40,.003,.08,140,.004,SARI,0));sc.collection.objects.unlink(o)
for j in range(12):
    y=-1+j*5.
    for x in(-6.8,0,6.8):o=kutu(x,y,7.4,.5,2.6,.06,LAM,0);o.visible_camera=True
    kutu(0,y+2.4,7.9,26,.18,.35,CEL,0)
    for s in(-1,1):kutu(s*11.2,y+2.4,4,.22,.22,8,CEL,0)
kutu(0,58,4,60,.3,10,DUV,0)
for s in(-1,1):kutu(s*12.5,30,4,.2,90,10,DUV,0)
kutu(0,30,8.6,30,100,.2,DUV,0)
def alan(k,h_,b,g,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=b;l.energy=g;l.color=c;o=bpy.data.objects.new('a',l);o.location=k;o.rotation_euler=(Vector(h_)-Vector(k)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
for j in range(6):alan((0,2+j*9,7.2),(0,2+j*9,0),(9,5),620,(1,.87,.70))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.55,.7,1);w.node_tree.nodes['Background'].inputs[1].default_value=.10
# toz sisi: uzak sıralar açılır
sc.view_layers[0].use_pass_mist=False
# --- bavul (kanca)
bavul=kok();sc.collection.children.link(bavul)
def tasi(g,*L):
    for o in L:sc.collection.objects.unlink(o);g.objects.link(o)
    return L[0]
n=N('deri');tc=n('TexCoord').outputs['Object'];d_=n.gur(tc,60.,4);DER=n.bag(Base_Color=n.mix(n.gur(tc,6.,4),(.16,.055,.022),(.28,.10,.04)),Roughness=.42,Normal=n.kab(d_,.18,.003));PIR=duz('pirinc',(.72,.50,.2),.25,1.);KUM=duz('kumas',(.42,.30,.20),.95)
BX,BY,BZ=.0,.55,.0;bw,bd,bh=.64,.44,.13
for a in((0,0,.008,bw,bd,.016),(0,-bd/2,bh/2,bw,.016,bh),(0,bd/2,bh/2,bw,.016,bh),(-bw/2,0,bh/2,.016,bd,bh),(bw/2,0,bh/2,.016,bd,bh)):tasi(bavul,kutu(BX+a[0],BY+a[1],a[2],*a[3:],DER,.005))
kp=[kutu(0,0,.008,bw,.016,bd,DER,.005),kutu(0,-.035,.0,bw,.07,.016,DER,.004),kutu(0,-.035,bd-.0,bw,.07,.016,DER,.004),kutu(-bw/2,-.035,bd/2,.016,.07,bd,DER,.004),kutu(bw/2,-.035,bd/2,.016,.07,bd,DER,.004),kutu(0,-.012,bd/2,bw-.03,.01,bd-.03,KUM,.002)];kp[0].location.z+=bd/2-.008
e=bpy.data.objects.new('kp',None);bavul.objects.link(e);e.location=(BX,BY+bd/2+.004,bh+.004);e.rotation_euler=(math.radians(-16),0,0)
for o in kp:tasi(bavul,o);o.parent=e
for s in(-1,1):tasi(bavul,kutu(BX+s*.2,BY-bd/2-.012,bh-.03,.05,.012,.045,PIR,.003))
u=np.linspace(0,pi,24);sap=[(BX-.07*math.cos(a),BY-bd/2-.012-.035*math.sin(a)) for a in u]
for (x0,y0),(x1,y1) in zip(sap,sap[1:]):o=kutu(0,0,0,math.hypot(x1-x0,y1-y0)+.006,.016,.018,DER,.004);konum(o,((x0+x1)/2,(y0+y1)/2,.075),(0,0,math.degrees(math.atan2(y1-y0,x1-x0))));tasi(bavul,o)
V,Fa,M,U=[],[],[],[];q=np.random.default_rng(9)
for k in range(12):
    for i in range(3):
        for j in range(5):deste(V,Fa,M,U,BX+(i-1)*.185+q.normal(0,.002),BY+(j-2)*.079+q.normal(0,.0015),.017+k*.0102,q.normal(0,.02))
for x,y,a in((-.12,.02,.5),(.14,-.05,-.35),(.02,.09,.15)):deste(V,Fa,M,U,BX+x,BY+y,.017+12*.0102,a)
for x,y,a in((-.55,-.18,.7),(.52,-.05,-.5),(.60,.16,.2)):deste(V,Fa,M,U,BX+x,BY+y,.0005,a)
tasi(bavul,ag('bp',V,Fa,M,U,(UST,KEN,BAN)))
# --- zarf ve baret (palet üstünde)
zg=kok();sc.collection.children.link(zg);ZX,ZY=0,-14.;koy(zg,PAL[0],ZX,ZY,0);zt=.145+KAT*.0102+.0008
im=resim('zarf.png');n=N('zarf');t=n('TexImage',{0:n('UVMap',uv_map='u').outputs[0]},image=im,extension='EXTEND');tc=n('TexCoord').outputs['Object'];ZAR=n.bag(Base_Color=t.outputs[0],Roughness=.75,Normal=n.kab(n.gur(tc,90.,4),.25,.002))
o=yaprak('zarf',.24,.155,ZAR,lambda X,Y_:.012+.004*np.cos(X*13)*np.cos(Y_*20),30,20);konum(o,(ZX-.02,ZY-.24,zt),(3,0,-7));tasi(zg,o)
V,Fa,M,U=[],[],[],[]
for i in range(5):deste(V,Fa,M,U,ZX+.01+.012*i,ZY-.150+.012*i,zt+.0062+.0006*i,-.157+.09*(i-2),h=.0005,bant=False)
tasi(zg,ag('ucan',V,Fa,M,U,(UST,KEN,BAN)))
BR=duz('baret',(.85,.42,.01),.28);P_=[(.0,.150),(.03,.149),(.065,.140),(.095,.120),(.115,.088),(.124,.05),(.126,.02),(.150,.010),(.158,.004),(.156,.0),(.12,.004),(.118,.04),(.10,.09),(.06,.125),(0,.135)]
o=torna(P_,BR,96);o.modifiers.clear();o.scale=(1,1.18,1);konum(o,(ZX+.05,ZY+.13,zt+.002),(0,0,20));tasi(zg,o)
def sirt(x0,b):   # barete yapışık kabarık şerit: profil önden arkaya
    q=np.array([(-r_,z) for r_,z in P_[6::-1]]+[(r_,z) for r_,z in P_[1:7]]);V=[]
    tt=np.linspace(0,len(q)-1,61);q=np.stack([np.interp(tt,range(len(q)),q[:,i]) for i in(0,1)],1);T=np.gradient(q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
    for (y,z),(ty_,tz) in zip(q,T):
        for x,h in((-b,-.004),(-b*.8,.007),(b*.8,.007),(b,-.004)):V.append((x0+x,y-tz*h,z+ty_*h))
    f=[(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4) for i in range(60) for j in range(3)];k=nes('sirt',V,f,BR);k.location,k.rotation_euler,k.scale=o.location,o.rotation_euler,o.scale;tasi(zg,k)
sirt(0,.017)
for i in range(-3,4):
    for j in range(1,5):
        for k in range(2):koy(zg,PAL[(i+j)%3],ZX+i*1.35,ZY+.9+j*1.0,k*(.145+KAT*.0102))
        
# --- kantar
kg=kok();sc.collection.children.link(kg);KX,KY=0,-32.
plat=kok()
for a,m,b in(((0,0,.09,3.9,3.1,.10),CEL,.012),((0,0,.02,4.1,3.3,.04),KOYU,.01)):tasi(kg,kutu(KX+a[0],KY+a[1],a[2],*a[3:],m,b))
for i in(-1,1):
    for j in(-1,1):tasi(kg,kutu(KX+i*1.80,KY+j*1.40,.145,.16,.16,.014,SARI,.004))
yk=bpy.data.objects.new('yuk',None);kg.objects.link(yk)
q=np.random.default_rng(4)
for i in range(3):
    for j in range(3):
        for k in range(3):o=koy(kg,PAL[q.integers(3)],(i-1)*1.225+q.normal(0,.008),(j-1)*.86+q.normal(0,.008),k*(.145+KAT*.0102),(pi if q.random()<.5 else 0)+q.normal(0,.008));o.parent=yk
for s in(-1,1):tasi(kg,kutu(KX+s*.62,KY-2.02,.52,.07,.07,1.04,KOYU,.008))
tasi(kg,kutu(KX,KY-2.05,1.32,1.78,.16,.66,KOYU,.03));tasi(kg,kutu(KX,KY-2.02,.03,1.6,.42,.04,CEL,.008))
EW,EH=960,300;EI=bpy.data.images.new('ek',EW,EH);n=N('led');LT=t=n('TexImage',{0:n('UVMap',uv_map='u').outputs[0]},image=EI,extension='EXTEND');n.bag(Base_Color=(.01,.008,.008),Roughness=.22,Emission_Color=t.outputs[0],Emission_Strength=5.)
o=nes('led',[(KX-.80,KY-2.134,1.07),(KX+.80,KY-2.134,1.07),(KX+.80,KY-2.134,1.57),(KX-.80,KY-2.134,1.57)],[(0,1,2,3)],n.m,False);uv(o,[(0,0),(1,0),(1,1),(0,1)]);tasi(kg,o)
from PIL import Image,ImageDraw,ImageFont
def led(s):
    im=Image.new('RGB',(EW,EH),(9,5,5));d=ImageDraw.Draw(im);f=ImageFont.truetype(f'{K}/../masa/font/Anton-Regular.ttf',205);g=ImageFont.truetype(f'{K}/../masa/font/BarlowCondensed-ExtraBold.ttf',120);d.text((640,148),s,(255,64,24),f,anchor='rm');d.text((672,158),'TON',(255,64,24),g,anchor='lm')
    a=np.asarray(im,np.float32)/255;yy,xx=np.mgrid[0:EH,0:EW];a=a*np.where(np.hypot(xx%8-3.5,yy%8-3.5)<3.7,1.,.12)[...,None];EI=bpy.data.images.new('ek',EW,EH);b=np.ones((EH,EW,4),np.float32);b[...,:3]=(a**2.2)[::-1];EI.pixels.foreach_set(b.ravel());EI.update();e=LT.image;LT.image=EI;bpy.data.images.remove(e)  # yeni görüntü: kalıcı veri eskisini tutar
for i in range(-4,5):
    for k in range(3):koy(kg,PAL[(i+k)%3],KX+i*1.3,KY+5.6,k*(.145+KAT*.0102))
# --- altın
ag_=kok();sc.collection.children.link(ag_);AX,AY=0,-50.
n=N('altin');tc=n('TexCoord').outputs['Object'];gu=n.gur(tc,26.,5);ALT=n.bag(Base_Color=n.mix(n.gur(tc,5.,4),(1.,.66,.20),(.95,.52,.12)),Metallic=1.,Roughness=n.ar(gu,.3,.7,.13,.30),Normal=n.kab(gu,.10,.004))
def kulce(ad):
    a,b,h=.125,.04,.036;V=[(x*a*s,y*b*s2,z) for z,s,s2 in((0,1,1),(h,.93,.80)) for x in(-1,1) for y in(-1,1)];o=nes(ad,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],ALT);yay(o,.004,3);c=bpy.data.collections.new(ad);tasi(c,o);return c
KU=kulce('kulce');q=np.random.default_rng(6)
apal=bpy.data.collections.new('apal')
for k in range(16):
    for i in range(4 if k%2==0 else 13):
        for j in range(9 if k%2==0 else 3):
            if k%2==0:x,y,a=(i-1.5)*.262,(j-4)*.086,0
            else:x,y,a=(i-6)*.081,(j-1)*.262,pi/2
            if k<15 and not(abs(x)>.36 or abs(y)>.24):continue
            koy(apal,KU,x+q.normal(0,.0012),y+q.normal(0,.0012),.145+k*.0364,a+q.normal(0,.006))
for o in tahta():tasi(apal,o)
for i in range(-4,5):
    for j in range(9):
        if j==0 and abs(i)<1:continue
        koy(ag_,apal,AX+i*1.42,AY+j*1.15,0,q.normal(0,.01))
        if j>1:koy(ag_,apal,AX+i*1.42,AY+j*1.15,.73,q.normal(0,.01))
for a,(x,y,z,t) in enumerate([(-.27,0,0,0),(0,0,0,0),(.27,0,0,0),(-.13,0,1,0),(.14,0,1,0),(0,0,2,.0)]):koy(ag_,KU,AX+x,AY-.15+y,.001+z*.0364,t+q.normal(0,.02))
for x,y,a in((-.42,-.42,.5),(.44,-.34,-.6)):koy(ag_,KU,AX+x,AY+y,.001,a)
al1=alan((AX-3,AY-2.5,2.6),(AX,AY+1,.4),(1.2,2.6),260,(1,.80,.5));al2=alan((AX+3.6,AY-1,3.),(AX,AY+2,.4),(1.,3.),240,(.72,.84,1));al3=alan((AX,AY+6,5),(AX,AY+3,0),(8,6),900,(1,.82,.58));al1b=alan((0,-14-2.2,3.4),(0,-14,1.),(1.6,1.2),75,(1,.88,.72));alan((-3.4,-14+.6,2.8),(0,-14,1.1),(1.2,2.),95,(.75,.86,1));alan((0,-14+4,5),(0,-14+3,0),(8,5),500,(1,.86,.68))
alan((0,-32-5,5.2),(0,-32,1.2),(5,3),420,(1,.88,.72));alan((-5,-32+1,4.6),(0,-32,1.2),(2,4),300,(.76,.86,1));alan((0,-32+5,6),(0,-32+4,0),(9,4),650,(1,.86,.68));alan((-1.6,-1.4,2.4),(0,.6,.1),(1.2,1.),34,(1,.9,.76));alan((2.2,.2,1.8),(0,.6,.1),(.8,1.2),20,(.75,.86,1))
# --- kamera
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_fit='VERTICAL';cd.clip_start=.02;cd.clip_end=300;cd.dof.use_dof=True
def bak(e,h,fv,od,f=4.):
    e,h=Vector(e),Vector(h);cam.location=e;cam.rotation_euler=(h-e).to_track_quat('-Z','Y').to_euler();cd.angle=math.radians(fv);cd.dof.focus_distance=od;cd.dof.aperture_fstop=f
at=Z.at;GR=dict(depo=depo,bavul=bavul,zarf=zg,kantar=kg,altin=ag_)
def gor(*L):
    for a,g in GR.items():g.hide_render=a not in L
def kare(t):
    s=next((a,b,s) for a,b,_,s in Z.ARALIK if a<=round(t*30)<b);u=(t*30-s[0])/(s[1]-s[0]);s=s[2]
    if s=='depo':
        gor('depo','bavul');b=ss(1.3,at(1,4)+.45,t);c=cl(t/3);e=np.array([.10-.10*c,-.62+.06*c,.72-.02*c])*(1-b)+np.array([0,-4.6,4.5])*b;h=np.array([0,.60,.10])*(1-b)+np.array([0,7.6,.3])*b
        if b>0:e[2]+=.0
        e=e+np.array([0,-.35,.12])*ss(at(1,3),s_son,t);bak(e,h,lerp(38,52,b),float(np.linalg.norm(np.array([0,.55,.1])-e)),lerp(5,11,b))
    elif s=='zarf':gor('zarf');bak((ZX+.20-.26*u,ZY-1.25+.14*u,zt+.72-.06*u),(ZX+.01,ZY-.05,zt+.03),33,1.33-.12*u,7)
    elif s=='kantar':
        gor('kantar');d=ss(at(7)+.1,at(8)+.55,t);k=cl((t-at(8)-.25)/(at(9,5)-at(8)-.25));led(f'{int(round(4667*(1-(1-k)**2.2))):,}'.replace(',','.'));yk.location=(KX,KY,.142+1.1*(1-d)**1.5+(.012*math.exp(-(t-at(8)-.55)*9)*math.sin((t-at(8)-.55)*40) if t>at(8)+.55 else 0))
        v=ss(0,1,u);bak((KX+1.5-1.3*v,KY-8.6+1.7*v,1.95-.3*v),(KX,KY-1.2,1.62-.14*v),43,6.5-1.7*v,8)
    elif s=='altin':gor('altin');v=ss(0,1,u);bak((AX-.75+.95*u,AY-1.75-.15*v,.62+.55*v),(AX,AY+.45+.5*v,.20+.14*v),40,1.75+.2*v,7);al1.location.x=AX-4+5.*u;al1.rotation_euler=(Vector((AX,AY+.6,.3))-al1.location).to_track_quat('-Z','Y').to_euler()
s_son=Z.ARALIK[0][1]/30
if __name__=='__main__':
    T_=Z.kareler('b')
    if '/' in KR:a,b=map(int,KR.split('/'));L=T_[a::b]
    else:L=[int(x) for x in KR.split(',')]
    os.makedirs(f'{K}/bl',exist_ok=True);R.image_settings.file_format='JPEG';R.image_settings.quality=97
    for i in L:q=time.time();kare(i/30);R.filepath=f'{K}/bl/{i:04d}.jpg';bpy.ops.render.render(write_still=True);print('kare',i,round(time.time()-q,1),'sn',flush=True)
