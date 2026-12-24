# python3 ciz.py <kare,kare..|parça/toplam> [ölçek%] [örnek] → bl/0000.jpg   Gerçekçi masa (Blender Cycles). 1 birim = 1 cm
import bpy,sys,os,math,time,numpy as np
from mathutils import Vector,Euler
from akis import *
KR=sys.argv[1];OL=int(sys.argv[2]) if len(sys.argv)>2 else 50;OR=int(sys.argv[3]) if len(sys.argv)>3 else 48
D=os.path.dirname(os.path.abspath(__file__));pi=math.pi;r=np.random.default_rng(7);TOP=int(SURE*FPS)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';R.resolution_x,R.resolution_y=1440,2560;R.resolution_percentage=OL
cy=sc.cycles;cy.device='CPU';cy.samples=OR;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=8;cy.diffuse_bounces=3;cy.glossy_bounces=4;cy.transmission_bounces=8;cy.adaptive_threshold=.03;cy.sample_clamp_indirect=4;cy.caustics_reflective=cy.caustics_refractive=False;cy.seed=3
R.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.2
cl=lambda x,a=0.,b=1.:min(b,max(a,x))
def ss(a,b,x):x=cl((x-a)/(b-a));return x*x*(3-2*x)
lerp=lambda a,b,u:a+(b-a)*u
# --- malzeme yardımcıları
class N:
    def __init__(s,ad):s.m=bpy.data.materials.new(ad);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=next(x for x in s.t.nodes if x.type=='BSDF_PRINCIPLED');s.o=next(x for x in s.t.nodes if x.type=='OUTPUT_MATERIAL')
    def __call__(s,tip,g={},**o):
        n=s.t.nodes.new('ShaderNode'+tip)
        for k,v in o.items():setattr(n,k,v)
        for k,v in g.items():s.gir(n.inputs[k],v)
        return n
    def gir(s,i,v):
        if hasattr(v,'is_output'):s.t.links.new(v,i)
        else:i.default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 and len(getattr(i,'default_value',[0]*4))==4 else v
    def bag(s,**k):
        for a,v in k.items():s.gir(s.b.inputs[a.replace('_',' ')],v)
        return s.m
    def mt(s,op,a,b=0.):return s('Math',{0:a,1:b},operation=op).outputs[0]
    def ar(s,f,a,b,c=0.,d=1.):return s('MapRange',{0:f,1:a,2:b,3:c,4:d}).outputs[0]
    def mix(s,f,a,b):
        n=s('Mix',data_type='RGBA')
        for i,v in((0,f),(6,a),(7,b)):s.gir(n.inputs[i],v)
        return n.outputs[2]
    def gur(s,v,sc_,d=4.,ro=.55,dis=0.):return s('TexNoise',{'Vector':v,'Scale':sc_,'Detail':d,'Roughness':ro,'Distortion':dis}).outputs[0]
    def esne(s,v,k):return s('Mapping',{'Vector':v,'Scale':k}).outputs[0]
    def kab(s,h,g=.3,d=.02,**k):return s('Bump',{'Height':h,'Strength':g,'Distance':d,**k}).outputs[0]
def duz(ad,c,ro=.5,me=0.,em=None,g=1.):
    n=N(ad);n.bag(Base_Color=c,Roughness=ro,Metallic=me)
    if em:n.bag(Emission_Color=em,Emission_Strength=g)
    return n.m
# --- geometri yardımcıları
def nes(ad,v,f,m,yum=True):
    me=bpy.data.meshes.new(ad);v=np.asarray(v,np.float32);f=np.asarray(f,np.int32);k=f.shape[1];me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.full(len(f),yum));me.update(calc_edges=True);me.validate();o=bpy.data.objects.new(ad,me);sc.collection.objects.link(o);me.materials.append(m);return o
def oznit(o,ad,v):
    a=o.data.attributes.get(ad) or o.data.attributes.new(ad,'FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(v,np.float32).ravel())
def yay(o,g,s=3):
    b=o.modifiers.new('b','BEVEL');b.width=g;b.segments=s;b.limit_method='ANGLE';b.angle_limit=.6;o.modifiers.new('w','WEIGHTED_NORMAL');return o
def kutu(x,y,z,a,b,c,m,g=.08):
    v=[(x+i*a/2,y+j*b/2,z+k*c/2) for i in(-1,1) for j in(-1,1) for k in(-1,1)];o=nes('kutu',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m);return yay(o,g) if g else o
def torna(P,m,n=128,y=0,merkez=(0,0,0)):
    P=np.array(P,float);a=np.arange(n)/n*2*pi;v=np.stack([P[:,None,0]*np.cos(a),P[:,None,0]*np.sin(a),np.repeat(P[:,None,1],n,1)],-1).reshape(-1,3)+merkez;L=len(P);f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(L-1) for j in range(n)];o=nes('torna',v,f,m);return yay(o,.025,3)
def konum(o,k,a=(0,0,0)):o.location=k;o.rotation_euler=[math.radians(x) for x in a];return o
def resim(ad):return bpy.data.images.load(f'{D}/doku/{ad}')
def uv(o,U):l=o.data.uv_layers.get('u') or o.data.uv_layers.new(name='u');l.data.foreach_set('uv',np.asarray(U,np.float32).ravel())
SIN=None
def kagitm(ad,im,saydam=.0,ro=.8,kab=.25,bas=False):
    global SIN
    n=N(ad);u=n('UVMap',uv_map='u').outputs[0];t=n('TexImage',{0:u},image=im,extension='EXTEND',interpolation='Cubic');tc=n('TexCoord').outputs['Object'];nor=n.kab(n.mt('ADD',n.gur(tc,18.,4),n.mt('MULTIPLY',n.gur(tc,.35,3),3.)),kab,.02)
    rnk=t.outputs[0]
    if bas:  # henüz basılmamış satırlar boş kâğıt görünür
        SIN=n('Value');rnk=n.mix(n.mt('GREATER_THAN',n.mt('MULTIPLY',n.mt('SUBTRACT',1.,n('SeparateXYZ',{0:u}).outputs[1]),BOY),SIN.outputs[0]),rnk,(.80,.765,.685))
    n.bag(Base_Color=rnk,Roughness=ro,Specular_IOR_Level=.25,Normal=nor)
    if saydam:n.gir(n.o.inputs[0],n('MixShader',{0:saydam,1:n.b.outputs[0],2:n('BsdfTranslucent',{0:rnk,1:nor}).outputs[0]}).outputs[0])
    return n.m
def yaprak(ad,a,b,m,z,nx=40,ny=40):   # düz kâğıt: z(x,y) ile kıvrım
    x=np.linspace(-a/2,a/2,nx+1);y=np.linspace(-b/2,b/2,ny+1);X,Y_=np.meshgrid(x,y,indexing='ij');V=np.stack([X,Y_,z(X,Y_)],-1).reshape(-1,3);i,j=np.meshgrid(range(nx),range(ny),indexing='ij');q=(i*(ny+1)+j).ravel();f=np.stack([q,q+ny+1,q+ny+2,q+1],1);o=nes(ad,V,f,m);uv(o,(V[f.ravel(),:2]+(a/2,b/2))/(a,b));return o
# --- masa: ceviz
n=N('ahsap');tc=n('TexCoord').outputs['Object'];kb=n.gur(n.esne(tc,(.035,.35,.35)),1.,5,.55,1.4);da=n.mt('ADD',n.mt('MULTIPLY',n.mt('SINE',n.mt('MULTIPLY',kb,46.)),.5),.5);ln=n.gur(n.esne(tc,(.5,14.,14.)),1.,4,.6);gz=n.ar(n.gur(n.esne(tc,(.9,24.,24.)),1.,2),.62,.72)
rk=n.mix(n.mt('ADD',n.mt('MULTIPLY',da,.5),n.mt('MULTIPLY',ln,.5)),(.13,.055,.024),(.34,.17,.078));rk=n.mix(n.mt('MULTIPLY',gz,.6),rk,(.05,.02,.01));lk=n.gur(tc,.12,6,.6,.4)
AHS=n.bag(Base_Color=rk,Roughness=n.mt('ADD',n.ar(lk,.3,.7,.3,.48),n.mt('MULTIPLY',gz,.2)),Specular_IOR_Level=.45,Normal=n.kab(n.mt('SUBTRACT',n.mt('MULTIPLY',ln,.35),gz),.22,.03))
MASA_Y=41.;kutu(0,-9,-1.6,150,100,3.2,AHS,.35)
for s in(-1,1):kutu(s*68,-9,-36,6,90,66,AHS,.3)
# --- hesap makinesi
def plastik(ad,c,ro=.42):
    n=N(ad);tc=n('TexCoord').outputs['Object'];return n.bag(Base_Color=n.mix(n.gur(tc,.5,6,.65),c,tuple(x*.82 for x in c)),Roughness=n.ar(n.gur(tc,.9,5),.3,.7,ro-.07,ro+.12),Normal=n.kab(n.gur(tc,42.,2),.12,.008))
GOV,KOY,TB,TG,TK=plastik('govde',(.62,.57,.46)),plastik('koyu',(.035,.037,.042),.36),plastik('tusb',(.78,.74,.64)),plastik('tusg',(.2,.21,.22)),plastik('tusk',(.62,.1,.05))
hm=bpy.data.objects.new('hm',None);sc.collection.objects.link(hm)
def ekle(o):o.parent=hm;return o
HW=10.4   # yarım genişlik
def prizma(P,x0,x1,m,g):   # yan kesit (y,z) → x boyunca
    k=len(P);v=[(x,y,z) for x in(x0,x1) for y,z in P];me=bpy.data.meshes.new('p');me.from_pydata(v,[],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]);me.validate();o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);me.materials.append(m);import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return yay(o,g,4)
ekle(prizma([(-14,.5),(-14,2.2),(1.6,4.2),(2.6,6.1),(9.4,6.9),(14.5,6.3),(14.5,.5)],-HW,HW,GOV,.45));ekle(prizma([(-13.4,0),(-13.4,.7),(13.9,.7),(13.9,0)],-HW+.7,HW-.7,KOY,.1))
EG=math.atan2(2.,15.6);yz=lambda y:2.2+(y+14)*math.tan(EG)
ta=resim('tus.png')
def etiket(c,ad):
    n=N(ad);t=n('TexImage',{0:n('UVMap',uv_map='u').outputs[0]},image=ta,extension='CLIP').outputs[0];n.bag(Base_Color=c,Roughness=.5);n.gir(n.o.inputs[0],n('MixShader',{0:t,1:n('BsdfTransparent').outputs[0],2:n.b.outputs[0]}).outputs[0]);return n.m
ES,EB=etiket((.03,.03,.035),'ets'),etiket((.85,.84,.8),'etb')
for j in range(5):
    for i in range(5):
        x=-7.4+i*3.7;y=-1.1-j*2.62;b=i>=3 or j==0;m=TK if (j==4 and i==4) or (j==0 and i==1) else TG if b else TB
        o=ekle(kutu(0,0,0,2.9,1.95,1.,m,.22));konum(o,(x,y,yz(y)+.38),(math.degrees(EG),0,0))
        q=ekle(nes('et',[(-.95,-.95,0),(.95,-.95,0),(.95,.95,0),(-.95,.95,0)],[(0,1,2,3)],EB if b else ES,False));uv(q,[(i/5,1-(j+1)/5),((i+1)/5,1-(j+1)/5),((i+1)/5,1-j/5),(i/5,1-j/5)]);konum(q,(x,y-.503*math.sin(EG),yz(y)+.38+.503*math.cos(EG)+.004),(math.degrees(EG),0,0))
# ekran: eğik ön yüz (1.6,4.2)-(2.6,6.1)
EK=[resim(f'ekran{i}.png') for i in range(9)];n=N('ekran');ET=n('TexImage',{0:n('UVMap',uv_map='u').outputs[0]},image=EK[0],extension='CLIP');n.bag(Base_Color=(.005,.008,.008),Roughness=.12,Emission_Color=ET.outputs[0],Emission_Strength=1.7)
o=ekle(nes('ek',[(-7.2,2.0,4.62),(7.2,2.0,4.62),(7.2,2.52,5.62),(-7.2,2.52,5.62)],[(0,1,2,3)],n.m,False));uv(o,[(0,0),(1,0),(1,1),(0,1)]);o.location=(0,-.16,.04)
# yazıcı: yarık, kesme dişi, rulo yuvası
ekle(prizma([(5.6,6.3),(5.6,7.25),(7.55,7.5),(7.75,6.5)],-4.2,4.2,KOY,.16));ekle(prizma([(8.15,6.5),(8.05,7.9),(8.35,7.95),(8.75,6.5)],-4.2,4.2,KOY,.08));CEL=duz('cel',(.62,.62,.63),.24,1.)
ekle(kutu(0,7.7,7.56,6.6,.06,.24,CEL,0))
for i in range(44):ekle(nes('dis',[(-3.3+i*.15,7.67,7.66),(-3.15+i*.15,7.67,7.66),(-3.225+i*.15,7.67,7.8)],[(0,1,2)],CEL,False))
RUL=duz('rulo',(.8,.78,.72),.8);o=ekle(torna([(.7,-2.85),(2.1,-2.85),(2.1,2.85),(.7,2.85),(.7,-2.85)],RUL,64));konum(o,(0,11.3,7.6),(0,90,0));o=ekle(torna([(0,-3.6),(.62,-3.6),(.62,3.6),(0,3.6)],KOY,32));konum(o,(0,11.3,7.6),(0,90,0))
for s in(-1,1):ekle(kutu(s*3.6,11.3,7.2,.35,2.2,2.6,GOV,.12))
# --- şerit: sabit yol üstünde kayan kâğıt
AC=math.radians(62);P0=np.array([7.95,7.35]);dr=np.array([math.cos(AC),math.sin(AC)])
def bez(a,b,c,d,k):u=np.linspace(0,1,k)[:,None];return (1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u*u*c+u**3*d
def yol(t):
    P1=P0+dr*10.6;ap=P1+np.array([4.6,2.0]);ye=np.array([24.2,.12]);dal=.28+1.5*cl((t-OFF-AKT-.6)/3.2);A=[np.linspace(P0,P1,60,endpoint=False),bez(P1,P1+dr*2.6,ap+(-2.0,.55),ap,40)[:-1],bez(ap,ap+(3.4,-1.0),ye+(-3.2,5.2),ye,60)[:-1]]
    x=np.linspace(ye[0],MASA_Y-.2,150);w=cl_(np.minimum((x-ye[0])/3,(MASA_Y-1.0-x)/3));z=.12+dal*w*(.5-.5*np.cos((x-ye[0])*1.12+.25*np.sin(x)))
    A+=[np.stack([x,z],1)[:-1],bez(np.array([MASA_Y-.2,.12]),np.array([MASA_Y+.9,.12]),np.array([MASA_Y+1.,-1.]),np.array([MASA_Y+1.,-2.]),16)[:-1],np.stack([np.full(50,MASA_Y+1.)+np.linspace(0,1.4,50)**2*.4,np.linspace(-2,-50,50)],1)];return np.concatenate(A)
cl_=lambda x:np.clip(x,0,1)
def XC(y):q=cl_((y-21.5)/(MASA_Y+1-21.5));return 25*q**1.35*(1-.12*q)+1.1*np.sin(q*9)*q*(1-q)*2
SI=resim('serit.png');SM=kagitm('serit',SI,.22,.72,.12,True);KN=12;S_=None
def serit(t):
    global S_
    P=yol(t);xc=XC(P[:,0]);Q3=np.column_stack([xc,P]);s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q3,axis=0),axis=1))]);tx=np.gradient(Q3,axis=0);yat=np.stack([tx[:,1],-tx[:,0]],1)*np.clip((P[:,0]-22)/3,0,1)[:,None]+np.array([1e-3,0]);yat=np.where((P[:,0]>22)[:,None],yat,[1.,0.]);yat/=np.linalg.norm(yat,axis=1)[:,None];k=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];Nn=np.stack([-T[:,1],T[:,0]],1);u=np.linspace(-1,1,KN+1)
    boy=np.exp(-((s-5)/9.)**2)*.10+.03;tit=.05*math.sin(t*23)*np.exp(-((s-14)/8)**2)*besh(t)
    V=np.zeros((k,KN+1,3));V[...,0]=xc[:,None]+u*2.85*yat[:,None,0];of=(-boy[:,None]*(1-u**2)+tit[:,None]);V[...,1]=P[:,None,0]+u*2.85*yat[:,None,1]+Nn[:,None,0]*of;V[...,2]=P[:,None,1]+Nn[:,None,1]*of
    L=besle(t);v=1-(L-s)/BOY
    if S_ is None:
        i,j=np.meshgrid(range(k-1),range(KN),indexing='ij');q=(i*(KN+1)+j).ravel();S_=nes('serit',V.reshape(-1,3),np.stack([q,q+1,q+KN+2,q+KN+1],1),SM)
    S_.data.vertices.foreach_set('co',V.reshape(-1,3).astype(np.float32).ravel());vi=np.zeros(len(S_.data.loops),np.int32);S_.data.loops.foreach_get('vertex_index',vi);uv(S_,np.stack([(vi%(KN+1))/KN,v[vi//(KN+1)]],1));S_.data.update()
besh=lambda t:cl((besle(t+.03)-besle(t-.03))*3)
# --- masadaki kâğıtlar
def kivrim(a,b,c,s):g=np.random.default_rng(s);f=g.uniform(0,6.28,4);return lambda X,Y_:.05+a*(.5+.5*np.sin(X*.21+Y_*.13+f[0])*np.sin(Y_*.17-X*.06+f[1]))+b*np.clip((np.abs(X)/c)**4*(np.sin(Y_*.2+f[2])>-2),0,1)*.6
g_=kagitm('gazete',resim('gazete.jpg'),.0,.88,.5);gz=yaprak('gz',29,40,g_,lambda X,Y_:.06+.28*np.exp(-(Y_/1.1)**2)+.16*(.5+.5*np.sin(X*.3+Y_*.11)),40,80);konum(gz,(30.5,1.5,0),(0,0,-7))
bo=yaprak('bo',21,14.8,kagitm('bordro',resim('bordro.jpg'),.0,.62,.3),lambda X,Y_:.08+.55*np.clip((X+Y_-12)/6,0,1)**2+.05*np.sin(X*.4),42,30);konum(bo,(-27,-3,0),(0,0,6))
no=yaprak('no',7.6,7.6,kagitm('not',resim('not.jpg'),.0,.7,.3),lambda X,Y_:.03+.75*np.clip((3.4-Y_)/7.2,0,1)**2.2,20,20);konum(no,(-21.5,8.6,.16),(0,0,-5))
# çay bardağı, tabak, kaşık
n=N('cam');gl=n('BsdfGlass',{'Roughness':0.,'IOR':1.45}).outputs[0];n.gir(n.o.inputs[0],n('MixShader',{0:n('LightPath').outputs['Is Shadow Ray'],1:gl,2:n('BsdfTransparent').outputs[0]}).outputs[0]);CAM=n.m
n=N('cay');gl=n('BsdfGlass',{0:(.80,.33,.07),'Roughness':0.,'IOR':1.34}).outputs[0];n.gir(n.o.inputs[0],n('MixShader',{0:n('LightPath').outputs['Is Shadow Ray'],1:gl,2:n('BsdfTransparent',{0:(.95,.62,.34)}).outputs[0]}).outputs[0]);n.gir(n.o.inputs[1],n('VolumeAbsorption',{'Color':(.9,.42,.08),'Density':.16}).outputs[0]);CAY=n.m
dis=[(1.75,.0),(2.25,.25),(2.45,1.1),(2.25,2.3),(1.75,3.5),(1.65,4.4),(1.95,5.8),(2.4,7.6)];q=np.array(dis);zz=np.linspace(0,7.6,40);rr=np.interp(zz,q[:,1],q[:,0]);rr=np.convolve(np.pad(rr,3,mode='edge'),np.ones(7)/7,'valid');ic=rr-.17
CX,CY=-39.5,13.
torna([(0,0)]+list(zip(rr,zz))+[(ic[-1],7.6)]+list(zip(ic[::-1],zz[::-1]))[1:35]+[(ic[5],.7),(0,.7)],CAM,96,merkez=(CX,CY,.75));k=zz<=6.3;torna([(0,.74)]+[(a-.01,max(b,.74)) for a,b in zip(ic[k][4:],zz[k][4:])]+[(0,zz[k][-1])],CAY,96,merkez=(CX,CY,.75))
POR=duz('por',(.82,.8,.76),.14);torna([(0,.12),(2.6,.12),(3.2,.05),(4.2,.35),(5.6,1.05),(5.75,1.1),(5.6,1.2),(4.1,.55),(3.1,.4),(2.7,.62),(0,.62)],POR,96,merkez=(CX,CY,0));KIR=duz('kir',(.55,.02,.03),.2);torna([(5.05,.83),(5.3,.96),(5.28,.99),(5.03,.86)],KIR,96,merkez=(CX,CY,.035))
KAS=duz('kas',(.75,.75,.76),.13,1.);o=kutu(0,0,0,7.2,.42,.09,KAS,.04);konum(o,(CX+1.2,CY-4.4,1.42),(0,-9,-14))
# kırmızı tükenmez
PK=duz('pk',(.55,.015,.02),.18);
def kalem(k,a):
    e=bpy.data.objects.new('kl',None);sc.collection.objects.link(e);konum(e,k,a)
    for P,m in(([(0,0),(.05,0),(.1,.25),(.38,1.5),(.38,1.6),(0,1.6)],CEL),([(0,1.6),(.4,1.6),(.42,4),(.4,10.4),(0,10.4)],PK),([(0,10.4),(.42,10.4),(.42,10.7),(.36,12.6),(0,12.7)],CEL),([(0,12.6),(.17,12.6),(.17,13.4),(0,13.45)],CEL)):o=torna(P,m,40);o.parent=e
    o=kutu(0,.48,10.6,.28,.07,3.8,CEL,.02);o.parent=e
kalem((-14.2,-12.6,.5),(0,-90,18))
# bozuk paralar
n=N('para');tc=n('TexCoord').outputs['Object'];PAR=n.bag(Base_Color=n.mix(n.gur(tc,3.,6,.7),(.62,.48,.25),(.3,.2,.1)),Metallic=1.,Roughness=n.ar(n.gur(tc,2.,6),.3,.7,.24,.5),Normal=n.kab(n.gur(tc,5.,3),.3,.02))
for x,y,z,a in((-17.5,-17.2,0,20),(-15.6,-18.2,0,70),(-16.7,-17.6,.19,10),(-19.8,-18.7,0,50)):o=torna([(0,.02),(1.05,.02),(1.08,0),(1.3,0),(1.3,.19),(1.08,.19),(1.05,.16),(0,.16)],PAR,72);konum(o,(x,y,z+.01),(0,0 if not z else 2,a))
# --- oda: odak dışı
n=N('duvar');tc=n('TexCoord').outputs['Object'];kutu(0,190,60,600,2,400,n.bag(Base_Color=n.mix(n.gur(tc,.02,5),(.32,.29,.25),(.42,.385,.33)),Roughness=.9),0);kutu(0,60,-71,600,600,2,duz('zemin',(.16,.1,.06),.5),0)
RKL=[(.34,.07,.04),(.05,.12,.2),(.45,.3,.1),(.1,.13,.1),(.4,.36,.3),(.09,.09,.1)]
for z in(22,58):
    kutu(28,176,z,96,22,2.4,duz('raf',(.2,.12,.07),.6),0);x=-16.
    while x<70:a=r.uniform(3,7);c=r.uniform(18,28);kutu(x+a/2,174,z+1.2+c/2,a,15,c,duz('e',RKL[r.integers(6)],.6),.2);x+=a+(r.uniform(6,16) if r.random()<.2 else .3)
torna([(0,0),(9,0),(11,16),(0,16)],duz('saksi',(.42,.2,.12),.7),32,merkez=(-52,150,-14));YAP=duz('yap',(.05,.13,.035),.5)
for i in range(26):
    a=r.uniform(0,6.28);b=r.uniform(.3,1.2);h=r.uniform(14,34);o=torna([(0,-1),(.12,-.8),(.2,0),(.12,.8),(0,1)],YAP,10);o.scale=(26,5,h/2);konum(o,(-52+math.cos(a)*b*16,150+math.sin(a)*8,2+h*.55),(0,math.cos(a)*b*38,math.degrees(a)))
kutu(-52,150,-44,44,34,60,duz('dolap',(.24,.15,.09),.6),.4)
# --- ışık: soldan pencere güneşi (çıta gölgeli) + yumuşak gök + sıcak dolgu
def alan(k,h_,b,g,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=b;l.energy=g;l.color=c;o=bpy.data.objects.new('a',l);o.location=k;o.rotation_euler=(Vector(h_)-Vector(k)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
gd=Vector((.74,.40,-.62)).normalized();l=bpy.data.lights.new('g','SUN');l.energy=5.2;l.angle=math.radians(1.6);l.color=(1,.83,.62);o=bpy.data.objects.new('g',l);o.rotation_euler=gd.to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
mrk=Vector((0,3,4))-gd*120;CIT=duz('cita',(.5,.5,.5),.8);yg=gd.cross(Vector((0,0,1))).normalized();yk=yg.cross(gd).normalized();PM=np.array([yg,yk,-gd]).T
def cita(u,v,a,b):o=kutu(0,0,0,a,b,1,CIT,0);from mathutils import Matrix;o.matrix_world=Matrix.Translation(mrk+yg*u+yk*v)@Matrix(PM.tolist()).to_4x4();o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False
for u in(-46,-14,18,50):cita(u,0,3.4,150)
for v in(-34,8,50):cita(0,v,150,3.)
for u in(-88,92):cita(u,0,80,300)
alan((-95,30,70),(0,0,0),(90,80),90000,(.80,.89,1));alan((60,-70,60),(0,0,5),(60,40),26000,(1,.9,.78));alan((-60,110,120),(0,190,30),(110,70),260000,(1,.88,.72))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.72,1);w.node_tree.nodes['Background'].inputs[1].default_value=.22
# --- kamera: çekimler (konuşma anı → bakış noktası, yön açısı, yükseklik açısı, uzaklık), içeride yumuşak kayma
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_fit='VERTICAL';cd.clip_end=2000;cd.dof.use_dof=True
nk=lambda s,x=0:(x,P0[0]+dr[0]*s,P0[1]+dr[1]*s)   # şeritte yarıktan s cm yukarısı
CEK=[ # t0, t1, (bakış,az,el,uz,fov) baş, son, alan derinliği payı
(-9,2.16,((30.8,8.6,0),-5,66,88,36),((31.3,9.4,0),-7,64,82,36),1.),
(2.16,6.72,((-27.2,1.6,0),5,60,76,36),((-27.0,2.4,0),3,58,67,36),.9),
(6.72,14.3,(nk(4.3),2,26,33,24),(nk(4.7),-2,27,29.5,24),.75),
(14.3,18.9,(nk(4.7),-2,27,29.5,24),(nk(4.7),-8,25,28,24),.75),
(18.9,20.6,(nk(4.7),-8,25,28,24),(nk(2.8),0,28,24,24),.6),
(20.6,24.38,((-22.9,-4.4,0),9,60,47,36),((-22.9,-4.8,0),7,58,43.5,36),.7),
(24.38,28.55,(nk(4.7),5,26,30,24),(nk(4.3),1,27,27,24),.75),
(28.55,30.98,((38.6,-3.6,0),-9,64,37,36),((38.7,-4.4,0),-7,62,33,36),.7),
(30.98,34.2,(nk(3.6),-3,27,26,24),(nk(3.4),0,27,24,24),.6),
(34.2,99,(nk(3.4),0,27,24,24),((8.5,20,3),-15,56,100,36),1.1)]
def kamera(t):
    v=t-OFF;c=next(c for c in CEK if v<c[1]);son=c is CEK[-1];u=cl((v-max(c[0],-OFF))/(min(c[1],SURE-OFF-(.55 if son else 0))-max(c[0],-OFF)));u=ss(0,1,u) if son or c[0] in(14.3,18.9) else u*.86+.14*ss(0,1,u)
    A,B=c[2],c[3];b=[lerp(p,q,u) for p,q in zip(A[0],B[0])];az,el,fv=[lerp(A[i],B[i],u) for i in(1,2,4)];uz=A[3]*(B[3]/A[3])**u;b=[lerp(p,q,(uz-A[3])/(B[3]-A[3])) for p,q in zip(A[0],B[0])] if son else b;az,el=math.radians(az),math.radians(el)
    b=Vector(b);cam.location=b+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*uz;cam.rotation_euler=(b-cam.location).to_track_quat('-Z','Y').to_euler();cd.angle=math.radians(fv);cd.dof.focus_distance=uz;cd.dof.aperture_fstop=cd.lens/1000/(2*c[4]*.35)
EKT=[(6.95,1),(9.75,2),(11.4,3),(14.95,4),(19.15,5),(24.6,6),(25.5,7),(31.35,8)]
def kare(t):serit(t);SIN.outputs[0].default_value=basili(t);ET.image=EK[max([0]+[i for a,i in EKT if t-OFF>=a-.1])];kamera(t)
if __name__=='__main__':
    if '/' in KR:a,b=map(int,KR.split('/'));L=range(a,TOP,b)
    else:L=[int(x) for x in KR.split(',')]
    os.makedirs('bl',exist_ok=True);R.image_settings.file_format='JPEG';R.image_settings.quality=97
    for i in L:q=time.time();kare(i/FPS);R.filepath=os.path.abspath(f'bl/{i:04d}.jpg');bpy.ops.render.render(write_still=True);print('kare',i,round(time.time()-q,1),'sn',flush=True)
