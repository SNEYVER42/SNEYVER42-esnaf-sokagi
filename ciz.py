# python3 ciz.py <kare,kare..|parça/toplam> [ölçek%] [örnek] → bl/0000.png   Renkli Ezilme, gerçekçi (Blender Cycles)
import bpy,sys,os,math,numpy as np
from mathutils import Vector
from skimage.measure import marching_cubes
KR=sys.argv[1];OL=int(sys.argv[2]) if len(sys.argv)>2 else 50;OR=int(sys.argv[3]) if len(sys.argv)>3 else 48
FPS,SURE=30,16;pi=math.pi;r=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';R.resolution_x,R.resolution_y=1440,2560;R.resolution_percentage=OL
cy=sc.cycles;cy.device='CPU';cy.samples=OR;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=8;cy.diffuse_bounces=3;cy.glossy_bounces=4;cy.transmission_bounces=8;cy.adaptive_threshold=.025;cy.sample_clamp_indirect=4;cy.caustics_reflective=cy.caustics_refractive=False;cy.seed=3
R.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35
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
def celik(ad,koyu=1.,halka=True):
    n=N(ad);tc=n('TexCoord').outputs['Object'];xyz=n('SeparateXYZ',{0:tc});rr=n.mt('SQRT',n.mt('ADD',n.mt('POWER',xyz.outputs[0],2.),n.mt('POWER',xyz.outputs[1],2.)))
    # torna izi (halka) ya da dikey taşlama izi + rastgele çizik + parmak/yağ lekesi
    iz=n('TexNoise',{'Vector':n('CombineXYZ',{0:rr,1:0.,2:0.}).outputs[0],'Scale':46.,'Detail':5.}).outputs[0] if halka else n.gur(n.esne(tc,(60,60,.6)),1.,4)
    cz=lambda a,k,e:n.ar(n.gur(n('Mapping',{'Vector':tc,'Rotation':(0.,a*.6,a),'Scale':(k,.55,k)}).outputs[0],1.,2.,.4),e,e+.035)  # düz, ince çizikler
    ciz=n.mt('MAXIMUM',n.mt('MAXIMUM',cz(.5,42.,.7),cz(-1.1,55.,.71)),cz(2.2,34.,.72)) if halka else 0.
    lek=n.gur(tc,1.6,6,.62,.4);kir=n.mt('MULTIPLY',n.ar(n.gur(tc,2.3,10,.74),.54,.8),.55)
    renk=n.mix(kir,(.43*koyu,.44*koyu,.45*koyu),(.16*koyu,.14*koyu,.12*koyu))
    return n.bag(Base_Color=renk,Metallic=n.ar(kir,0,1,1.,.72),Roughness=n.mt('ADD',n.ar(lek,.3,.7,.24,.36),n.mt('MULTIPLY',kir,.18)),Normal=n.kab(n.mt('SUBTRACT',n.mt('MULTIPLY',iz,.5),n.mt('MULTIPLY',ciz,.26)),.24,.014))
def boya(ad,c,c2):
    n=N(ad);tc=n('TexCoord').outputs['Object'];be=n('Bevel',{'Radius':.09},samples=4).outputs[0];ge=n('NewGeometry').outputs['Normal']
    ken=n.mt('SUBTRACT',1.,n('VectorMath',{0:be,1:ge},operation='DOT_PRODUCT').outputs['Value']);as_=n.mt('ADD',n.mt('MULTIPLY',ken,3.5),n.ar(n.gur(tc,2.2,9,.72),.56,.75,0,.75));s=n.ar(n.mt('ADD',as_,n.mt('MULTIPLY',n.gur(tc,14.,5),.35)),.62,.68)
    toz=n.gur(tc,.9,6,.6);b=n.mix(toz,c,c2);k=n.kab(n.mt('SUBTRACT',n.mt('MULTIPLY',n.gur(tc,32.,2),.25),s),.35,.02)
    return n.bag(Base_Color=n.mix(s,b,(.2,.17,.15)),Metallic=n.mt('MULTIPLY',s,.85),Roughness=n.ar(toz,.3,.7,.38,.6),Normal=k)
def duz(ad,c,ro=.5,me=0.,em=None,g=1.):
    n=N(ad);n.bag(Base_Color=c,Roughness=ro,Metallic=me)
    if em:n.bag(Emission_Color=em,Emission_Strength=g)
    return n.m
def hamur(ad,c):
    n=N(ad);tc=n('TexCoord').outputs['Object'];u=n('Attribute',attribute_name='q').outputs['Vector'];v=n.gur(u,2.2,6,.6)
    pz=n('TexVoronoi',{'Vector':u,'Scale':34.},feature='SMOOTH_F1').outputs[0];ca=n.ar(n('TexNoise',{'Vector':n.esne(u,(1.,1.,.35)),'Scale':7.,'Detail':7.,'Roughness':.62},noise_type='RIDGED_MULTIFRACTAL').outputs[0],.25,1.3)
    h=n.mt('ADD',n.mt('ADD',n.mt('MULTIPLY',v,.8),n.mt('MULTIPLY',pz,.1)),n.mt('MULTIPLY',ca,-.32));ko=tuple(x*.62 for x in c)
    return n.bag(Base_Color=n.mix(n.ar(v,.32,.7),c,ko),Roughness=n.ar(v,.3,.7,.5,.72),Specular_IOR_Level=.38,Subsurface_Weight=.22,Subsurface_Radius=(.16,.08,.05),Subsurface_Scale=.5,Normal=n.kab(h,.42,.05))
CEL,CELK,MIL=celik('plaka'),celik('ustplaka',.82),celik('mil',1.35,False);YES=boya('yesil',(.018,.085,.075),(.03,.12,.1));KRO=duz('krom',(.8,.8,.82),.09,1.);SIY=duz('siyah',(.012,.012,.013),.42);CIV=duz('civata',(.16,.15,.14),.34,1.)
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
# --- tezgâh ve pres
torna([(0,-.42),(2.12,-.42),(2.12,0),(0,0)],CEL)
kutu(0,.1,-1.32,6.4,4.4,1.8,YES,.1);kutu(0,.1,-2.9,6.0,4.0,1.5,YES,.1)
for s in(-1,1):
    torna([(0,0),(.24,0),(.24,9),(0,9)],MIL,64,merkez=(s*2.42,1.2,-.4));torna([(0,0),(.46,0),(.46,.26),(.27,.26),(.27,.4),(0,.4)],CIV,6,merkez=(s*2.42,1.2,-.42))
    for x,y in((2.75,-1.75),(1.7,-1.9)):torna([(0,0),(.15,0),(.15,.12),(0,.12)],CIV,6,merkez=(s*x,y,-.42))
kutu(0,.9,8,6.6,3,2.4,YES,.12)
ram=bpy.data.objects.new('ram',None);sc.collection.objects.link(ram)
RP=[torna([(0,0),(1.98,0),(1.98,.46),(1.2,.46),(1.2,.62),(0,.62)],CELK),torna([(0,.6),(.66,.6),(.66,9),(0,9)],MIL,96),torna([(0,.6),(.95,.6),(.95,.95),(.68,.95),(.68,1.0),(0,1.0)],SIY)]
for i in range(8):a=i*pi/4+.2;RP.append(torna([(0,0),(.12,0),(.12,.1),(0,.1)],CIV,6,merkez=(1.55*math.cos(a),1.55*math.sin(a),.46)))
for o in RP:o.parent=ram
# gösterge
def disk(rd,y,z,m,k=64):
    a=np.arange(k)/k*2*pi;return nes('disk',np.stack([rd*np.cos(a),np.full(k,y),z+rd*np.sin(a)],1),[tuple(range(k))],m)
GY,GZ=-2.14,-1.35
h=torna([(0,0),(.66,0),(.72,.05),(.72,.24),(.62,.24),(.62,.17),(0,.17)],KRO,96);h.rotation_euler=(pi/2,0,0);h.location=(0,GY+.02,GZ);disk(.62,GY-.16,GZ,duz('kadran',(.86,.84,.78),.55))
for i in range(41):
    a=math.radians(225-i*6.75);b=i%5==0;u=.13 if b else .07;c=Vector((math.cos(a),0,math.sin(a)));o=kutu(0,0,0,u,.004,.022 if b else .011,duz('k',(.6,.02,.015) if i>31 else (.02,.02,.02),.6) if i in(0,32) else bpy.data.materials['k' if i<32 else 'k.001'],0);o.location=Vector((0,GY-.165,GZ))+c*(.56-u/2);o.rotation_euler=(0,-a,0)
ibre=bpy.data.objects.new('ibre',None);sc.collection.objects.link(ibre);ibre.location=(0,GY-.185,GZ);o=kutu(.2,0,0,.56,.012,.026,duz('ib',(.02,.02,.02),.4),0);o.parent=ibre;o=torna([(0,0),(.05,0),(.05,.04),(0,.04)],KRO,32);o.rotation_euler=(pi/2,0,0);o.location=(0,GY-.17,GZ)
n=N('cam');gl=n('BsdfGlass',{'Roughness':0.,'IOR':1.45}).outputs[0];tr=n('BsdfTransparent').outputs[0];n.gir(n.o.inputs[0],n('MixShader',{0:n('LightPath').outputs['Is Shadow Ray'],1:gl,2:tr}).outputs[0]);disk(.62,GY-.215,GZ,n.m)
# --- arka plan: odak dışı atölye
n=N('duvar');tc=n('TexCoord').outputs['Object'];g=n.gur(tc,.35,8,.6);kutu(0,15,4,50,.3,30,n.bag(Base_Color=n.mix(g,(.09,.105,.12),(.2,.21,.21)),Roughness=.85),0)
RKL=[(.45,.05,.03),(.03,.12,.3),(.55,.3,.03),(.12,.13,.14),(.3,.28,.25),(.05,.2,.1),(.4,.12,.02)]
for z in(1.2,4.4,7.6):
    kutu(0,13.6,z,30,2,.18,duz('raf',(.13,.08,.045),.7),0);x=-9.
    while x<9:
        a,c=r.uniform(.5,1.5),r.uniform(.7,2.3);i=r.integers(len(RKL));(kutu(x+a/2,13.2,z+.09+c/2,a,1,c,duz('e',RKL[i],.5),.05) if r.random()<.65 else torna([(0,0),(a*.45,0),(a*.45,c),(0,c)],duz('e',RKL[i],.35,.3),24,merkez=(x+a/2,13.2,z+.09)));x+=a+r.uniform(.1,.7)
for x,z in((-5.2,10.4),(4.6,11.2),(-1.2,12.2)):torna([(0,0),(.42,0),(.42,.5),(0,.5)],duz('amp',(1,.7,.35),.5,0,(1.,.55,.2),22.),24,merkez=(x,11,z-3.2))
kutu(0,8,-6,60,60,.2,duz('zemin',(.07,.07,.075),.5),0)
# --- ışık
def alan(k,h_,b,g,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=b;l.energy=g;l.color=c;o=bpy.data.objects.new('a',l);o.location=k;o.rotation_euler=(Vector(h_)-Vector(k)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
alan((-6.5,-6.5,8.5),(0,0,.8),(4.5,4.5),1250,(1,.95,.88));alan((7.5,-2.5,4.5),(0,0,1),(1.6,6),520,(.78,.88,1));alan((2.5,7,7),(0,0,1),(5,2),620,(1,.86,.7));alan((0,-12,1.6),(0,0,.5),(8,3.4),620,(1,1,1));alan((0,7,9),(0,14,4),(12,2),900,(1,.82,.6))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.06,.075,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
# --- kamera: sabit tripod
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_fit='VERTICAL';cd.angle=math.radians(27);HE=Vector((0,0,.62));EL,D=.3,15.2;cam.location=HE+Vector((math.sin(-.09)*math.cos(EL)*D,-math.cos(.09)*math.cos(EL)*D,math.sin(EL)*D));cam.rotation_euler=(HE-cam.location).to_track_quat('-Z','Y').to_euler();cd.dof.use_dof=True;cd.dof.focus_distance=D-.9;cd.dof.aperture_fstop=cd.lens/1000/(2*.13)
# === ezilen nesneler: her karede yeniden kurulur ===
sil=[]
def ekle(o):sil.append(o);return o
# 1 jöle
n=N('jole');n.bag(Base_Color=(1.,.52,.5),Roughness=n.ar(n.gur(n('TexCoord').outputs['Object'],3.,4),.3,.7,.03,.1),IOR=1.37,Transmission_Weight=1.,Normal=n.kab(n.gur(n('Attribute',attribute_name='q').outputs['Vector'],2.6,3),.12,.05))
pb=n.b.outputs[0];gol=n('BsdfTransparent',{0:(1.,.3,.27)}).outputs[0];n.gir(n.o.inputs[0],n('MixShader',{0:n('LightPath').outputs['Is Shadow Ray'],1:pb,2:gol}).outputs[0]);n.gir(n.o.inputs[1],n('VolumeAbsorption',{'Color':(1.,.045,.05),'Density':.62}).outputs[0]);JOL=n.m
JB=1.6
def kup(m=44,rk=.2):
    a=np.linspace(-1,1,m+1);V,F=[],[]
    for ek in range(3):
        for s in(-1,1):
            u,v=np.meshgrid(a,a,indexing='ij');p=np.empty((m+1,m+1,3));p[...,ek]=s;p[...,(ek+1)%3]=u;p[...,(ek+2)%3]=v;b=sum(len(x) for x in V);V.append(p.reshape(-1,3));i,j=np.meshgrid(range(m),range(m),indexing='ij');q=(b+i*(m+1)+j).ravel();f=np.stack([q,q+m+1,q+m+2,q+1],1);F.append(f if s>0 else f[:,::-1])
    V=np.concatenate(V)*JB/2;F=np.concatenate(F);_,ix,iv=np.unique(V.round(5),axis=0,return_index=True,return_inverse=True);V=V[ix];F=iv.ravel()[F];ic=np.clip(V,-JB/2+rk,JB/2-rk);d=V-ic;return ic+d/np.linalg.norm(d,axis=1)[:,None]*rk+(0,0,JB/2),F
JV,JF=kup()
def jole(h,sal,dal,t):
    c=1-h/JB;v=JV[:,2]/JB;b=.5*cl(c,-.4);k=.17*cl(c);s=math.sqrt(JB/h)*(1+b*(1-(2*v-1)**2-.667)+dal*np.sin(v*7-t*20));x,y=JV[:,0],JV[:,1];q=JB/2;X=x*s*(1+k*(1-(y/q)**2))+sal*v*v;Y=y*s*(1+k*(1-(x/q)**2));a=.5;co,si=math.cos(a),math.sin(a);o=ekle(nes('jole',np.stack([X*co-Y*si,X*si+Y*co,v*h+.004],1),JF,JOL));oznit(o,'q',JV)
# 2 oyun hamuru kulesi
HK=[hamur('h%d'%i,c) for i,c in enumerate([(.2,.06,.42),(.015,.14,.55),(.02,.32,.09),(.82,.5,.02),(.85,.2,.015),(.68,.022,.05)])]
KN,PN=320,56;KA=np.arange(KN)/KN*2*pi;KI=np.arange(PN+1)/PN*pi;KFz=np.array([(j*KN+i,j*KN+(i+1)%KN,(j+1)*KN+(i+1)%KN,(j+1)*KN+i) for j in range(PN) for i in range(KN)]);OX=[(.04,.02),(-.07,.05),(.05,-.05),(-.04,.03),(.08,-.04),(-.01,.02)]
def per(a,f0,k,s):  # çevresel gürültü
    g=np.random.default_rng(s);o=0
    for i in range(k):o=o+np.sin(a*(f0+i*g.integers(1,4)*2)+g.uniform(0,6.28))*g.uniform(.4,1)/(1+i*.55)
    return o/2
def kat(i,z0,h,R_,c):
    e=lerp(2.05,3.1,c);cz=-np.cos(KI);v=np.sign(cz)*np.abs(cz)**(2/e);rr=np.sin(KI)**(2/e);lob=.045*per(KA,2,4,i)+.02*per(KA,9,6,i+20);yar=np.clip(per(KA,23,9,i+40)-.15,0,1)*.075;orta=(1-np.abs(v)**2)[:,None]
    rad=R_*rr[:,None]*(1+c*(lob*rr[:,None]-yar*orta*(rr[:,None]**4)));x=rad*np.cos(KA)+OX[i][0]*(1-.6*c);y=rad*np.sin(KA)+OX[i][1]*(1-.6*c);z=np.repeat((z0+(v+1)/2*h)[:,None],KN,1)+.018*c*orta*per(KA,5,5,i+60)
    o=ekle(nes('kat',np.stack([x,y,z],-1).reshape(-1,3),KFz,HK[i]));q=np.stack([rr[:,None]*np.cos(KA),rr[:,None]*np.sin(KA),np.repeat(v[:,None],KN,1)],-1);oznit(o,'q',q.reshape(-1,3)+i*3.7)
# 3 delikli kauçuk top + macun
n=N('kaucuk');tc=n('TexCoord').outputs['Object'];TOPM=n.bag(Base_Color=(.012,.09,.5),Roughness=n.ar(n.gur(tc,3.,6),.3,.7,.3,.5),Specular_IOR_Level=.5,Subsurface_Weight=.08,Subsurface_Radius=(.05,.08,.2),Normal=n.kab(n.gur(tc,60.,3),.1,.01));MAC=hamur('macun',(.86,.52,.02));TR=1.
def kure(nu=128,nv=72):
    a=np.arange(nu)/nu*2*pi;b=np.arange(nv+1)/nv*pi;v=np.stack([np.sin(b)[:,None]*np.cos(a),np.sin(b)[:,None]*np.sin(a),np.repeat(-np.cos(b)[:,None],nu,1)],-1).reshape(-1,3);return v,np.array([(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)])
TV,TF=kure();ga=pi*(3-math.sqrt(5));TEL=[]
for i in range(230):
    y=1-2*(i+.5)/230
    if abs(y)<.86:q=math.sqrt(1-y*y);TEL.append((np.array([math.cos(i*ga)*q,math.sin(i*ga)*q,y]),r.uniform(.65,1.15),r.uniform(-.6,.6),r.uniform(0,1),r.uniform(0,6.28)))
def yuzey(d,h,R_):
    e=lerp(2,3.2,cl(1-h/(2*TR)));L=(np.hypot(d[:,0],d[:,1])**e+np.abs(d[:,2])**e)**(1/e);return np.stack([d[:,0]/L*R_,d[:,1]/L*R_,(d[:,2]/L+1)/2*h],1)
def top(h,R_,c):
    ekle(nes('top',yuzey(TV,h,R_)+(0,0,.004),TF,TOPM));m=10;V,F,Q=[],[],[];a=np.arange(m)/m*2*pi
    for d,k,bk,q,fz in TEL:
        p0=yuzey(d[None],h,R_)[0];no=np.array([p0[0]/R_**2,p0[1]/R_**2,(p0[2]-h/2)/(h*h/4)]);no/=np.linalg.norm(no);yn=np.array([-no[1],no[0],0]);yn/=np.linalg.norm(yn)+1e-9;U=.075+1.02*k*ss(.05+.12*q,1,c);s=np.linspace(0,U,17);ra=.05*(1+.08*math.sin(fz*3))
        P=p0+no*(s-.05)[:,None]+yn*(bk*.55*s*s+.045*np.sin(s*8+fz)*np.minimum(1,s*2))[:,None];P[:,2]-=.75*s*s;qq=np.hypot(P[:,0],P[:,1]);yn2=np.where(qq>1.62,(1.62+.42*np.tanh((qq-1.62)/.42))/qq,1);P[:,0]*=yn2;P[:,1]*=yn2;P[:,2]=np.clip(P[:,2],ra*.9+.05*q,max(h-ra,ra))
        T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;A=np.cross(T,[.02,.03,1.]);A/=np.linalg.norm(A,axis=1)[:,None]+1e-9;B=np.cross(T,A);rl=ra*np.concatenate([np.ones(15),[.86,.45]]);b=sum(len(x) for x in V)
        V.append((P[:,None]+(A[:,None]*np.cos(a)[None,:,None]+B[:,None]*np.sin(a)[None,:,None])*rl[:,None,None]).reshape(-1,3));V.append(P[-1:]+T[-1:]*ra*.25);L=len(s);F+=[(b+i*m+j,b+(i+1)*m+j,b+(i+1)*m+(j+1)%m,b+i*m+(j+1)%m) for i in range(L-1) for j in range(m)];F+=[(b+(L-1)*m+j,b+L*m,b+L*m,b+(L-1)*m+(j+1)%m) for j in range(m)];Q.append(np.stack([np.tile(np.cos(a)*.1,L)+fz,np.tile(np.sin(a)*.1,L)+q*9,np.repeat(s,m)*.8],1));Q.append([[fz,q*9,U]])
    f=np.array(F);dort=f[f[:,1]!=f[:,2]];uc=f[f[:,1]==f[:,2]][:,[0,1,3]];f3=np.concatenate([dort[:,[0,1,2]],dort[:,[0,2,3]],uc]);o=ekle(nes('macun',np.concatenate(V)+(0,0,.004),f3,MAC));oznit(o,'q',np.concatenate(Q))
# 4 final: üç mermer desenli hamur top, tek kütleye kaynar
BR=.72;BM=np.array([(-.74,-.36),(.74,-.36),(0,.86)])*1.02
n=N('mermer');w3=n('Attribute',attribute_name='w').outputs['Vector'];rk=[];PAL=[((.75,.03,.16),(.9,.72,.68),(.4,.012,.12)),((.01,.3,.36),(.75,.88,.85),(.008,.1,.2)),((.85,.5,.02),(.92,.84,.62),(.8,.2,.015))]
for i,(a,b,c) in enumerate(PAL):
    q=n('Attribute',attribute_name=f'q{i}').outputs['Vector'];wv=n.ar(n.mt('SINE',n.mt('MULTIPLY',n.gur(q,.62,2.5,.45,1.1),30.)),-1.,1.);rk.append(n.mix(n.ar(wv,.84,.9),n.mix(n.ar(wv,.2,.27),c,a),b))
q0=n('Attribute',attribute_name='q0').outputs['Vector'];ti=n.mt('MULTIPLY',n.mt('SUBTRACT',n.gur(q0,1.7,5),.5),.42);sp=n('SeparateXYZ',{0:w3});d0,d1,d2=[sp.outputs[i] for i in range(3)];k01=n.ar(n.mt('ADD',n.mt('SUBTRACT',d1,d0),ti),-.006,.006);m01=n.mt('MINIMUM',d0,d1);k2=n.ar(n.mt('ADD',n.mt('SUBTRACT',d2,m01),ti),-.006,.006);rn=n.mix(k2,rk[2],n.mix(k01,rk[1],rk[0]));vv=n.gur(q0,5.,6,.6);MER=n.bag(Base_Color=rn,Roughness=n.ar(vv,.3,.7,.42,.62),Specular_IOR_Level=.42,Subsurface_Weight=.2,Subsurface_Radius=(.16,.09,.06),Subsurface_Scale=.5,Normal=n.kab(vv,.3,.05))
def final(h,c):
    ad=.036;x=np.arange(-2.12,2.13,ad);z=np.arange(-.08,1.6,ad*.8);X,Y,Z=np.meshgrid(x,x,z,indexing='ij');Rr=BR*math.sqrt(2*BR/h)*lerp(1,.9,c);e=lerp(2,3.4,c);tas=1+.3*ss(0,.3,c);kk=lerp(.015,.09,ss(.1,.6,c));yy=(np.abs(Z-h/2)/(h/2*tas))**e;DD=[];s=0
    for i in range(3):
        an=np.arctan2(Y-BM[i,1],X-BM[i,0]);rh=np.hypot(X-BM[i,0],Y-BM[i,1])/(Rr*(1+c*.03*per(an,2,4,i+70)));DD.append(rh*Rr);s=s+np.exp(np.clip((1-(rh**e+yy)**(1/e))*min(Rr,.8)/kk,-60,60))
    a=kk*np.log(s);yk=lerp(.004,.035,ss(0,.3,c));m=np.minimum(np.minimum(a,h-Z),Z+.004);F=m-yk*np.log(np.exp(-(a-m)/yk)+np.exp(-(h-Z-m)/yk)+np.exp(-(Z+.004-m)/yk));v,f,_,_=marching_cubes(F,0,spacing=(ad,ad,ad*.8));v+=(x[0],x[0],z[0]);o=ekle(nes('final',v,f,MER))
    from scipy.ndimage import map_coordinates as mc;ix=((v-(x[0],x[0],z[0]))/(ad,ad,ad*.8)).T;oznit(o,'w',np.stack([mc(d,ix,order=1) for d in DD],1))
    for i in range(3):oznit(o,f'q{i}',np.stack([(v[:,0]-BM[i,0])/Rr,(v[:,1]-BM[i,1])/Rr,(v[:,2]/h-.5)*2],1)+i*5.3+(0,0,.4*i))
# --- akış: hidrolik gibi sabit hızla iner, yumuşak durur
def in_(u,a,b,y0,y1,k=.16):
    x=cl((u-a)/(b-a));f=lambda q:q*q/(2*k) if q<k else(q-k/2 if q<1-k else 1-k-(1-q)**2/(2*k));return lerp(y0,y1,f(x)/(1-k))
# duran son saniyeler tek kare çizilir, birleştirirken kopyalanır
def ayni(i):
    for a,b in((100,119),(229,239),(349,359)):
        if a<=i<=b:return a
    return i
def kare(t):
    for o in sil:m=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(m)
    sil.clear();t%=16;s=0 if t<4 else 1 if t<8 else 2 if t<12 else 3 if t<15 else 0;u=(t if t<4 else t-16) if s==0 else t-(4,8,12)[s-1]
    if s==0:
        y=in_(u,-1.6,1.7,3.3,.62) if u<1.95 else in_(u,1.95,3.2,.62,3.6);z=u-1.97;hs=JB*(1-.6125*math.exp(-3.4*z)*math.cos(13*z)) if z>0 else JB;h=min(hs,y);jole(h,.1*math.exp(-2.4*z)*math.sin(12*z) if z>0 else 0,.018*math.exp(-3*z)*min(1,z*8) if z>0 else 0,max(z,0));b=cl((JB-y)/.98);bi=1.95
    elif s==1:
        HB=3.3;y=in_(u,-.35,2.05,3.75,.62) if u<2.35 else in_(u,2.35,3.6,.62,4.);H=min(HB,y) if u<2.35 else .62+.02*ss(2.35,2.7,u);c=1-(H-.62)/(HB-.62);g=[1-c*(.8+.06*math.sin(c*pi)*(1 if i>2 else -1)) for i in range(6)];T=sum(g);z=0
        for i in range(6):h=g[i]/T*H;kat(i,z-(h*.05 if i else 0),h*(1.1 if 0<i<5 else 1.05),.56*math.sqrt(HB/6/h)*(1+c*(.02,.05,0,.06,.015,.04)[i]),c);z+=h
        b=c;bi=2.35
    elif s==2:
        y=in_(u,-.35,2.05,2.4,.62) if u<2.35 else in_(u,2.35,3.6,.62,3.6);H=min(2*TR,y) if u<2.35 else min(y,.62+.12*ss(2.35,2.9,u));c=cl(1-(H-.62)/(2*TR-.62)) if u<2.35 else 1.;top(H,TR*(2*TR/H)**.42,c);b=c;bi=2.35
    else:
        y=in_(u,-.3,1.55,1.75,.44) if u<1.75 else in_(u,1.75,2.7,.44,3.4);H=min(2*BR,y) if u<1.75 else .44;c=cl(1-(H-.44)/(2*BR-.44));final(H,c);b=c;bi=1.75
    ram.location.z=y+.004;b=b**1.5*.86;b=b*(1-ss(bi,bi+.3,u));ibre.rotation_euler=(0,-math.radians(225-270*b),0);return s
if __name__=='__main__':
    if '/' in KR:a,b=map(int,KR.split('/'));L=[i for i in range(a,480,b) if ayni(i)==i]
    else:L=[int(x) for x in KR.split(',')]
    os.makedirs('bl',exist_ok=True);R.image_settings.file_format='PNG'
    import time
    for i in L:q=time.time();kare(i/FPS);R.filepath=os.path.abspath(f'bl/{i:04d}.png');bpy.ops.render.render(write_still=True);print('kare',i,round(time.time()-q,1),'sn',flush=True)
