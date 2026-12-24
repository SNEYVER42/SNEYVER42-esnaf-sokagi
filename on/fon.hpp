#pragma once
// Fon vurgunu parası asgari ücretlilere bölünse: her sahne ayrı görünüm (546, 107, 526, harita, 32, grafik, 613, 532, 38)
#include "tr.hpp"
namespace fon{
const V ALT=R_(ffc42e),LAC=R_(16306e),KIR=R_(d8322c),KR=R_(fff3dc);
const Giyim ISCI{0,R_(f0a070),R_(4a3a8a),R_(5a4aa0),DUZ,R_(33406a),{},DUZ,0,R_(5a1f22),{},{},DUZ,0,1,0,0,1,0,1,R_(d8322c),R_(4a1418),R_(3a2a24),.42f,1.35f},
 FIRIN{0,R_(e89a68),R_(fff6ea),R_(ffffff),DUZ,R_(fff0dc),{},DUZ,0,R_(3a2418),{},{},DUZ,0,0,0,0,1,0,0,{},R_(3a2014),R_(5a4a3a),.45f,1.1f},
 KASIYER{1,R_(ffc49a),R_(2a9a8a),R_(35b0a0),DUZ,R_(2a4a7a),R_(35b0a0),DUZ,1,R_(4a2418),R_(d8322c),R_(ffd86a),CICEK,1,0,0,0,0,0,0,{},R_(4a2018),R_(5a3a2a),.15f,.95f},
 USTA{0,R_(d88a5a),R_(ff9a2a),R_(ffc83a),DUZ,R_(2a4a8a),{},DUZ,0,R_(2a1a14),{},{},DUZ,0,1,0,0,0,0,0,R_(2a4a8a),R_(2a1610),R_(6a4a2a),.2f,1.05f},
 KUKLA{0,R_(d8b498),R_(3a2a36),R_(4a3644),CIZGI,R_(2a1e2a),{},DUZ,0,R_(2a1a1e),{},{},DUZ,0,1,0,0,1,0,0,R_(1f5a44),R_(1e1216),R_(1a1014),0,1.5f};
inline void para(Stage&d,V o,M a,float r,V c=ALT,int n=20){d.solid(GLAZE,o-a.z*(r*.09f),o+a.z*(r*.09f),r,c,-1,n,a.y);}
inline void paraD(Stage&d,V o,M a,float r,V c=ALT){para(d,o,a,r,c,40);for(int q:{-1,1}){d.ring(GLAZE,o+a.z*(q*r*.09f),a,r*.86f,r*.05f,c*1.08f,40,6);d.ring(GLAZE,o+a.z*(q*r*.09f),a,r*.42f,r*.07f,c*1.08f,30,6);}}
// ---- 1: 546 karikatür
void s1(F&f){stil=KIL;icmekan(f,1.05f);f.gun=norm(V{-.75f,.8f,.75f});GK={R_(1ba0a8),R_(1ba0a8),{},0,0};
 f.d.grid(MATTE,60,60,[&](float u,float v){float x=-3+6*u,y=-.5f+5*v;float k=s(.10f,-.10f,x*.75f-y+2.0f);return Vertex{{x,y,-1.5f},mix(R_(12808e),R_(3cc4c6),k),{}};});
 f.W.rkutu(MATTE,{0,.66f,.52f},{2.2f,.09f,.52f},.04f,R_(0e6a76));float a=sek((f.t-.25f)/.8f),b=s(1.2f,2.f,f.t);
 auto k=kisi(f.d,ISCI,{.y={-.10f,0,-.35f},.ry=.10f,.egik=.08f,.ky=.05f,.kz=.05f*b,.sol=V{-.25f,.99f,.47f},.sag=V{.27f,.99f,.47f},.solEl="tut",.sagEl="tut",.kas=1.2f*a,.kiz=0,.gul=.12f*b,.ag=.62f*a*(1-.35f*b),.agx=.62f,.bx=.12f,.by=-.35f,.goz=0},f.T);
 {G z{f.d,{-.08f,.96f,.36f},rx(-.42f),1};z.rkutu(MATTE,{0,0,0},{.30f,.19f,.012f},.01f,R_(fff3dc));z.rkutu(MATTE,{0,0,.016f},{.30f,.19f,.004f},.004f,R_(f6e2bc));for(int q:{-1,1})z.tup(DUZ,2,[&](float u){return V{q*.29f*(1-u),-.18f+.19f*u,.022f};},R_(d8b47a),.005f);for(int i=0;i<4;i++)z.rkutu(DUZ,{-.12f+.08f*i,.19f+.10f*a+.02f*(i%2),-.004f+.004f*i},{.12f,.12f,.002f},.002f,i%2?R_(7ac08a):R_(5aa874),rz(.12f-.08f*i),4);z.egg(GLAZE,{0,-.005f,.026f},{.034f,.034f,.012f},KIR);}
 for(int i=0;i<9;i++){float t=f.t-.35f-.07f*i,h=max(0.f,t);V v{bipolar(i+3)*1.1f,2.6f+.7f*rnd(i+8),.35f};V p=V{-.08f,1.2f,.35f}+v*h+Y*(-2.3f*h*h);if(t>0&&p.y>.8f)paraD(f.d,p,ry(h*6+i)*rx(h*5+i*2),.075f);}
 isik(f,{.9f,1.6f,1.2f},{.9f,.7f,.35f},.8f);(void)k;f.kam({.05f,1.52f,3.15f-.25f*f.u},{-.06f,1.42f,-.2f},38,{-.1f,1.6f,-.1f},16);}
// ---- 2: 107 altın dalga
void s2(F&f){stil=KIL;aksam(f);f.gun=norm(V{.25f,.55f,-.75f});IS={{1.35f,1.0f,.62f},{1.5f,1.0f,.5f},R_(9ac4e0),R_(d88a48),.52f,.22f};GK={R_(1f5ac0),R_(ffc890),R_(fff0d8),0,0,norm(V{-.16f,.20f,-1}),.035f};sisK=.22f;sisB=12;SIS=R_(ffcf94);
 float t=f.T,R=2.35f;V c0{.15f,1.75f,0};
 auto yuz=[&](float q,float z){ // q 0: su tabanı sağ, 1: düşen dudak
  float a=-.62f*pi+q*1.62f*pi;float r=R*(1+.10f*sinf(z*.5f+1))*(1-.10f*q)*(1+.05f*noise(V{q*9-t*1.2f,z*1.1f,0}));float k=1-.010f*sq(z*.6f);return c0+V{-cosf(a+pi*.5f)*r*1.02f,-sinf(a+pi*.5f)*0,0}*0+V{r*sinf(-a),-r*cosf(a),-z}*k*V{1,1,1/k};};
 f.d.grid(METAL,150,70,[&](float u,float v){float z=-1.5f+13*v;V p=yuz(u,z);float w=noise(V{u*30-t*3,z*1.4f,2});return Vertex{p,mix(R_(b86a10),R_(ffb82a),.5f+.5f*w),{u,z,0}};});
 for(int i=0;i<2600;i++){float q=frac(rnd(i*7+1)+t*.10f),z=-1.2f+12.6f*powf(rnd(i*7+2),1.35f);V p=yuz(q,z),p2=yuz(q+.01f,z);V T=norm(p2-p),n=norm(cross(T,Z));if(dot(n,c0-p)<0)n=-n;M a=orient(n+V{bipolar(i*3),bipolar(i*3+1),bipolar(i*3+2)}*.75f);float r=.075f+.05f*rnd(i+5);para(f.d,p+n*(.03f+.12f*sq(rnd(i+9))),a,r,mix(R_(ffb01e),R_(ffe07a),rnd(i+77)),14);}
 for(int i=0;i<170;i++){float h=frac(rnd(i+500)+t*.42f),z=.6f+8*rnd(i+600);V p=yuz(1,z)+V{.35f*bipolar(i)+.5f*h,.4f*h-3.4f*h*h,.3f*bipolar(i+4)};paraD(f.d,p,ry(t*5+i)*rx(t*4+i*2),.07f+.05f*rnd(i));}
 f.d.grid(CAM,30,30,[&](float u,float v){return Vertex{{-16+32*u,-.62f,-9-26*v},R_(c88a3a),{u*32,v*26,0}};});
 {G g{f.d,{.35f,-.45f,-14.f},{},2.3f};for(int i=0;i<9;i++)tasC(f,g.P({-1.5f+.38f*i,-.05f,.2f*bipolar(i)}),.42f,R_(6a4a3a),i);for(int i=0;i<13;i++){float x=-1.45f+.24f*i,h=.35f+.75f*rnd(i+31);rk(g,MATTE,{x,.2f+h*.5f,-.1f+.25f*bipolar(i)},{.105f,h*.5f+.1f,.10f},.012f,(const V[]){R_(f4d8b0),R_(d8785a),R_(5a8ab0),R_(f0b04a)}[i%4]);for(int j=0;j<int(h*7);j++)for(int q:{-1,1})f.d.box(ISIK,g.P({x+q*.042f,.28f+.13f*j,.17f+.25f*bipolar(i)*.0f}),V{.020f,.030f,.004f}*1.25f,R_(ffe08a));}
  for(int i=0;i<5;i++)g.d.solid(MATTE,g.P({.35f,.3f+.33f*i,.45f}),g.P({.35f,.63f+.33f*i,.45f}),(.17f-.016f*i)*1.25f,i%2?KR:KIR,(.154f-.016f*i)*1.25f,24);g.egg(ISIK,{.35f,2.06f,.45f},gray(.11f),{320,270,150});g.torna(MATTE,{.35f,2.12f,.45f},{{.16f,0},{0,.17f}},KIR,20);}
 isik(f,{.2f,1.4f,-6},{1.3f,.9f,.4f},4);f.kam({.35f,1.05f,1.2f-.5f*f.u},{.22f,1.55f,-6},88,{0,1,-5},5,-.05f);f.ge=17;f.or_={0,1.5f,-5};f.d.exposure=1.06f;
 f.not_(NOT("$@826 MİLYAR TL"),.5f,.175f,.84f*sek((f.T-f.kt(1,1))/.6f));if(f.T>f.kt(2,0))f.not_(NOT("tasfiyedeki fonların büyüklüğü"),.5f,.262f,1.f,f.dan(2,0));}
// ---- 3: 526 teknik çizim
void s3(F&f){stil=CGI;gunduz(f);V b=R_(0f48a4),w=R_(f4faff),w2=R_(8fbcf0);GK={b,b,{},0,0};f.d.aoStrength=0;f.d.vignette=.45f;f.d.grain=3;f.d.bloom=.03f;f.d.softness=0;
 auto cz=[&](V p,V q,float r=.010f,V c=V{-1,0,0}){f.d.bar(ISIK,p,q,r,c.x<0?w:c,6);};auto hl=[&](V o,float r,float k=.010f,V c=V{-1,0,0}){f.d.ring(ISIK,o,{},r,k,c.x<0?w:c,72,6);};
 for(int i=-14;i<=14;i++){V c=mix(b,w2,i%5?.13f:.26f);cz({i*.2f,-3,-.3f},{i*.2f,5,-.3f},.0035f,c);}for(int i=-14;i<=26;i++){V c=mix(b,w2,i%5?.13f:.26f);cz({-3,i*.2f,-.3f},{3,i*.2f,-.3f},.0035f,c);}
 float a=-f.T*2.1f;V o{-.42f,2.05f,0};for(auto[r,k]:{array<float,2>{.92f,.016f},{.86f,.008f},{.76f,.010f},{.24f,.012f},{.15f,.010f},{.07f,.010f}})hl(o,r,k);
 for(int i=0;i<6;i++){M m=rz(a+tau*i/6);for(int q:{-1,1})cz(o+m*V{.23f,q*.055f,0},o+m*V{.765f,q*.035f,0},.009f);hl(o+m*V{.81f,0,0},.026f,.006f);}
 for(int i=0;i<44;i++){M m=rz(a+tau*i/44);cz(o+m*V{.92f,0,0},o+m*V{.985f,0,0},.013f);}
 V kr=o+rz(a)*V{.5f,0,0},pis{.98f,o.y+.0f,0};pis.y=o.y+.5f*sinf(a)*.45f;pis.x=1.0f;V dd=norm(pis-kr),dn{-dd.y,dd.x,0};for(int q:{-1,1})cz(kr+dn*(q*.05f),pis+dn*(q*.035f),.010f);hl(kr,.085f,.012f);hl(pis,.06f,.012f);for(int q:{-1,1}){cz({1.0f+q*.12f,1.45f,0},{1.0f+q*.12f,2.65f,0},.009f);cz({1.0f-.17f,2.05f+q*.62f,0},{1.17f,2.05f+q*.62f,0},.014f);}
 // para girişi
 for(int q:{-1,1})cz({-.42f+q*.52f,3.62f,0},{-.42f+q*.12f,3.10f,0},.013f);
 auto pr=[&](V p,float r,float tt){V e{1,0,0};f.d.grid(ISIK,24,1,[&](float u,float v){return Vertex{p+V{r*v*cosf(tau*u),r*v*sinf(tau*u),0},R_(ffc83a),{}};});hl(p+Z*.01f,r*.72f,.006f,R_(c88410));(void)tt;};
 for(int i=0;i<10;i++){float h=frac(i/10.f+f.T*.55f);pr({-.42f+.26f*bipolar(i+3)*(1-h),3.60f-.55f*h,.05f},.075f,0);}
 // 12 kutu
 for(int i=0;i<12;i++){V k{-1.05f+.42f*(i%6),.62f-.62f*(i/6),0};float hh=.24f,ww=.17f;cz(k+V{-ww,-hh,0},k+V{ww,-hh,0});for(int q:{-1,1})cz(k+V{q*ww,-hh,0},k+V{q*ww,hh,0});float d_=sat((f.u-.06f-.045f*i)/.36f);int n=int(d_*5+.01f);for(int j=0;j<n;j++)f.d.box(ISIK,k+V{0,-hh+.045f+.075f*j,.03f},{ww*.78f,.028f,.002f},j%2?R_(ffd84a):R_(ffbe20));if(d_>0&&d_<1)pr(k+V{0,.55f-.55f*d_,.05f},.06f,0);}
 cz({-1.22f,1.02f,0},{1.22f,1.02f,0},.010f);for(int i=0;i<6;i++)cz({-1.05f+.42f*i,1.02f,0},{-1.05f+.42f*i,.90f,0},.008f);cz({-.42f,1.14f,0},{-.42f,1.02f,0},.012f);
 // ölçü çizgileri
 for(int q:{-1,1}){cz({q*1.26f,-.32f,0},{q*1.26f,-.55f,0},.006f,w2);f.d.bar(ISIK,{q*1.26f,-.47f,0},{q*1.17f,-.47f,0},.0f,w,8,.026f);}cz({-1.26f,-.47f,0},{1.26f,-.47f,0},.006f,w2);cz({-1.46f,1.13f,0},{-1.46f,2.97f,0},.006f,w2);for(float y:{1.13f,2.97f})cz({-1.54f,y,0},{-1.38f,y,0},.006f,w2);
 for(int i=0;i<16;i++)cz({-1.5f+.19f*i,2.05f,-.05f},{-1.5f+.19f*i+(i%2?.03f:.11f),2.05f,-.05f},.005f,w2);
 altY=.875f;f.kam({-.05f,1.80f,13-.4f*f.u},{-.05f,1.80f,0},31,V{1e9f},0);f.not_(NOT("$her aya yaklaşık 69 milyar TL"),.5f,.232f,1.f,s(.5f,.9f,f.t));
 f.not_(NOT("@826 ÷ 12 AY"),.5f,.150f,.86f*sek(f.t/.5f));}
// ---- 4: harita
void s4(F&f){stil=KIL;gece(f);gece_=false;f.gun=norm(V{-.5f,.8f,.5f});IS={{.62f,.74f,1.12f},{.7f,.8f,1.3f},R_(5a78d8),R_(2a3a7a),.40f,.15f};GK={R_(060b26),R_(16265e),{},0,0};sisK=0;
 float h=.16f;f.d.grid(GLAZE,30,40,[&](float u,float v){return Vertex{{-5+10*u,-.02f,-5+9*v},R_(0c1a48),{}};});for(int i=-12;i<=12;i++){f.d.box(ISIK,{i*.4f,-.012f,0},{.004f,.002f,5},R_(23408e));f.d.box(ISIK,{0,-.012f,i*.4f},{5,.002f,.004f},R_(23408e));}
 int b0=f.d.verts.size();for(auto&q:TRV)f.d.verts.push_back({{q[0],h,-q[1]},R_(d8453a),{q[0],q[1],0},Y});for(size_t i=0;i<size(TRT);i+=3)f.d.faces.push_back({b0+TRT[i],b0+TRT[i+1],b0+TRT[i+2],MATTE});
 for(auto&r:TRR){for(int i=0;i<r[1];i++){auto&p=TRV[r[0]+i],&q=TRV[r[0]+(i+1)%r[1]];V A{p[0],0,-p[1]},B{q[0],0,-q[1]};int k=f.d.verts.size();V n=norm(cross(B-A,Y));for(V z:{A,B,B+Y*h,A+Y*h})f.d.verts.push_back({z,R_(9a2a2a),{},n});f.d.faces.push_back({k,k+1,k+2,MATTE});f.d.faces.push_back({k,k+2,k+3,MATTE});f.d.bar(ISIK,A+Y*h,B+Y*h,.0085f,R_(ffd98a),5);}}
 int n=0;for(auto&q:TRS){int i=n++;float g=sek((f.t-.15f-.9f*rnd(i+4)-.25f*(q[0]+2.2f)/2)/.5f);if(g<=0)continue;V p{q[0],h,-q[1]};int m=2+int(3.99f*rnd(i+40));for(int j=0;j<m;j++)para(f.d,p+Y*(.014f+.021f*j)*g,rx(pi/2),.036f,j%2?R_(ffce48):R_(ffb21e),14);f.d.ell(ISIK,p+Y*(.021f*m+.045f)*g,gray(.012f*g),{330,270,150},{},8);if(i%5==0){float hh=.35f+.75f*rnd(i+8);f.d.bar(ISIK,p+Y*.15f,p+Y*(.15f+hh*g),.0035f,R_(d89a38),4,.0008f);}if(i%14==0)isik(f,p+Y*.18f,V{.95f,.68f,.28f}*g,.30f);}
 for(int i=0;i<14;i++){float z=frac(rnd(i)+f.T*.35f);auto&q=TRS[i*4];paraD(f.d,{q[0],h+3.4f*(1-z),-q[1]},ry(f.T*4+i)*rx(f.T*3+i),.05f);}
 f.kam({.30f-.5f*f.u,8.3f,4.6f},{.06f,.30f,-.05f},54,{0,.2f,0},8,-.10f);f.ge=7.5f;f.or_={0,.6f,0};
 f.not_(NOT("@÷ 6.856.151"),.5f,.150f,.92f*sek(f.t/.5f));f.not_(NOT("$asgari ücretli"),.5f,.232f,1.05f,s(.2f,.5f,f.t));}
// ---- 5: 32 mekanik sokak
void ev(const G&g,F&f,int k,float w){const V dv[]={R_(fff4de),R_(ffd9a0),R_(f6e8d0)};for(int j=0;j<3;j++){float y=.62f+1.2f*j;rk(g,SIVA,{0,y,0},{w,.60f,.42f},.02f,dv[(j+k)%3]*.98f);rk(g,MATTE,{0,y+.60f,.03f},{w+.04f,.035f,.46f},.02f,R_(2a5ac0));
   if(j==0){rk(g,GLAZE,{-.28f,.52f,.43f},{.19f,.47f,.02f},.015f,R_(1f56b8));rk(g,GLAZE,{.26f,.68f,.43f},{.24f,.28f,.02f},.015f,R_(1f56b8));g.d.box(ISIK,g.P({.26f,.68f,.455f}),V{.20f,.23f,.004f}*g.k,R_(ffdc8a),g.a);for(int i=0;i<7;i++)rk(g,DUZ,{-.51f+.17f*i,1.10f,.56f},{.085f,.02f,.17f},.012f,i%2?KR:(k?R_(d8322c):R_(1f9a6a)),rx(.45f));}
   else for(int q:{-1,1}){rk(g,GLAZE,{q*.27f,y,.43f},{.15f,.26f,.015f},.012f,R_(8ab8dc));for(int r:{-1,1})rk(g,WOOD,{q*.27f+r*.20f,y,.44f},{.055f,.27f,.018f},.012f,R_(1f56b8));rk(g,WOOD,{q*.27f,y-.33f,.52f},{.21f,.045f,.09f},.02f,R_(b0622f));for(int i=0;i<9;i++)g.egg(YAPRAK,{q*.27f-.18f+.045f*i,y-.26f+.03f*sinf(i*2.f),.55f+.03f*cosf(i*3.f)},gray(.045f),i%3?R_(f0307a):R_(3a9a4a),{},10);}}
 rk(g,KIREMIT,{0,3.82f,.02f},{w+.09f,.10f,.50f},.03f,R_(d8582e));rk(g,KIREMIT,{0,3.98f,-.05f},{w-.08f,.09f,.36f},.03f,R_(c84a26));}
void cark(F&f,V o,float r,float a,V c){f.d.solid(METAL,o-Z*.07f,o+Z*.07f,r,c,-1,40);for(int i=0;i<14;i++){M m=rz(a+tau*i/14);f.d.box(METAL,o+m*V{r*1.06f,0,0},{r*.11f,r*.10f,.07f},c,m);}f.d.solid(GLAZE,o+Z*.07f,o+Z*.085f,r*.70f,R_(ffc83a),-1,36);f.d.solid(GLAZE,o+Z*.085f,o+Z*.10f,r*.34f,KIR,-1,30);for(int i=0;i<10;i++){M m=rz(a+tau*i/10);f.d.ell(GLAZE,o+m*V{r*.53f,0,0}+Z*.09f,gray(r*.055f),LAC,{},8);}}
void s5(F&f){stil=KIL;gunduz(f);f.gun=norm(V{-.45f,.9f,.75f});GK={R_(2a9ae0),R_(c4ecf4),R_(ffffff),.9f,0};sisB=9;sisK=.5f;
 yer(f,R_(e8c890),SIVA,40);for(int i=0;i<70;i++){float x=-1.0f+2.0f*rnd(i),z=4-10*rnd(i+99);f.d.ell(MATTE,{x,.0f,z},{.13f,.018f,.10f},R_(d0ac78)*(.9f+.2f*rnd(i+7)),{},10);}
 for(int i=0;i<9;i++){float x=-3.6f+.9f*i;float h=1.6f+1.7f*rnd(i+3);f.W.rkutu(SIVA,{x,h*.5f,-6.2f+.4f*bipolar(i)},{.44f,h*.5f,.5f},.02f,(const V[]){R_(ffd9a0),R_(f0a878),R_(fff0d8),R_(e8c070)}[i%4]);for(int j=0;j<int(h*1.6f);j++)for(int q:{-1,1})f.W.rkutu(GLAZE,{x+q*.18f,.6f+.6f*j,-5.66f+.4f*bipolar(i)},{.07f,.13f,.02f},.01f,R_(3a6ab0));}
 float ac=mix(.05f,.30f,s(.0f,.75f,f.u))+.03f*sinf(f.T*6)*(1-f.u);for(int q:{-1,1}){V o{q*1.28f,.34f,-1.1f};M m=rz(-q*ac);G g{f.d,o+m*V{q*.30f,.08f,0},m*ry(-q*.42f),.94f};ev(g,f,q>0,.62f);cark(f,o+Z*.75f,.34f,q*-ac*2.4f,R_(1f4aa0));f.d.bar(WOOD,o+Z*.7f-Y*.3f,o+Z*.7f+m*V{q*.2f,2.6f,0},.045f,R_(1f4aa0),10);}
 float z=-2.2f+2.0f*f.u;kisi(f.d,FIRIN,{.y={-.62f,0,z-.25f},.yur=.9f,.hiz=7.5f,.sol=V{-.30f,1.02f,.36f},.sag=V{.30f,1.02f,.36f},.solEl="tut",.sagEl="tut",.kas=.4f,.gul=.30f,.ag=.08f,.kf=1},f.T);{G t{f.d,{-.62f,1.08f,z+.18f},{},1};rk(t,WOOD,{},{.34f,.02f,.17f},.015f,R_(b87a40));for(int i=0;i<5;i++)t.egg(MATTE,{-.24f+.12f*i,.055f,.0f},{.055f,.05f,.13f},R_(d8923a),{},14);}
 {auto k=kisi(f.d,KASIYER,{.y={0,0,z+.35f},.s=.98f,.yur=.9f,.hiz=7.5f,.sag=V{.34f,1.78f,.12f},.sagEl="acik",.kas=.5f,.gul=.40f,.ag=.10f,.kf=2},f.T);(void)k;}
 {auto k=kisi(f.d,USTA,{.y={.64f,0,z-.1f},.yur=.9f,.hiz=7.5f,.sag=V{.36f,.86f,.30f},.sagEl="tut",.kas=.3f,.gul=.22f,.kf=3},f.T);k.K.d.ell(GLAZE,k.K.P({0,.53f,-.01f}),{.29f,.17f,.29f},R_(ffc81e),k.K.a,30);k.K.d.solid(GLAZE,k.K.P({0,.525f,.03f}),k.K.P({0,.545f,.03f}),.345f,R_(ffc81e),-1,34);}
 for(int i=0;i<4;i++){V p{-1.4f+.9f*i+.3f*f.T,4.4f+.25f*sinf(i*2.f),-4};for(int q:{-1,1})f.d.bar(DUZ,p,p+V{q*.18f,.07f+.05f*sinf(f.T*9+i),0},.018f,KR,6,.004f);}
 f.kam({.0f,1.7f,7.3f-.4f*f.u},{0,2.25f,-1},53,{0,1.4f,.1f},8);f.ge=8.5f;f.or_={0,1.5f,-.8f};
 f.not_(NOT("2027 asgari ücreti"),.5f,.112f,.95f*sek(f.t/.4f));f.not_(NOT("@36.521 TL"),.5f,.190f,.95f*f.dan(5,6,0,.25f));}
// ---- 6: grafik
void s6(F&f){stil=KIL;gece(f);gece_=false;f.gun=norm(V{-.6f,.9f,.8f});IS={{1.0f,.95f,.95f},{.8f,.9f,1.5f},R_(5a78e0),R_(3a4a9a),.40f,.17f};GK={R_(0a1238),R_(1c2f78),{},0,0};sisK=.6f;sisB=9;SIS=R_(14225a);
 yer(f,R_(14235e),GLAZE,30);for(int i=0;i<=10;i++){float y=i*.5f;f.d.box(ISIK,{0,y+.004f,-1.6f},{3.2f,.0045f,.004f},i%2?R_(24387e):R_(3a56b0));}for(int i=-8;i<=8;i++)f.d.box(ISIK,{i*.4f,.004f,0},{.004f,.002f,6},R_(24387e));
 float a=s(0,.55f,f.t),k=.0001f,H=3.6521f,P1=1.004f;(void)k;f.W.rkutu(GLAZE,{-.0f,.06f,0},{.86f,.06f,.86f},.04f,R_(2a3f92));
 f.W.rkutu(GLAZE,{0,.12f+H*.5f*a,0},{.56f,H*.5f*a+.001f,.56f},.045f,R_(2f6ae8),{},10);for(int j=1;j<7;j++)if(j*.52f<H*a)for(int q=0;q<1;q++)f.d.box(ISIK,{0,.12f+j*.5217f,.562f},{.50f,.006f,.002f},R_(7ab0ff));
 int n=24;float t0=f.kt(6,1)-(f.T-f.t);for(int i=0;i<n;i++){float u=(f.t-t0+.35f-.045f*i)/.35f;if(u<=0)continue;float y=.12f+H+P1*(i+.5f)/n;float d_=(1-smooth(u))*1.8f;for(int q=0;q<4;q++){float x=(q%2?.27f:-.27f),z=(q/2?.27f:-.27f);f.d.solid(GLAZE,{x,y+d_-P1/n*.46f,z},{x,y+d_+P1/n*.46f,z},.262f,(i+q)%2?R_(ffc83a):R_(ffb020),-1,28);}}
 float g=s(t0+.6f,t0+1.3f,f.t);for(int i=0;i<0;i++){float z=frac(rnd(i)+f.T*.3f);paraD(f.d,{bipolar(i+9)*1.9f,5.6f*(1-z),-1.1f+.8f*bipolar(i+5)},ry(f.T*3+i)*rx(f.T*2+i),.07f);}
 isik(f,{0,5.2f,1.2f},V{1.3f,.9f,.3f}*(.3f+.7f*g),1.7f);isik(f,{-1.3f,1.2f,1.3f},{.3f,.5f,1.4f},1.2f);
 f.kam({2.1f-.7f*f.u,3.3f,9.2f},{.0f,3.05f,0},47,{0,2.6f,.5f},8);f.ge=8;f.or_={0,2.4f,0};
 auto q=f.ekr({0,.12f+H*.55f,.58f});f.not_(NOT("asgari ücret"),q.x,q.y-.046f,.66f,a);f.not_(NOT("@36.521"),q.x,q.y,.52f,a);auto p=f.ekr({0,.12f+H+P1*.5f,.56f});float pv=s(t0,t0+.3f,f.t);f.not_(NOT("+ fondan pay"),.192f,p.y-.030f,.70f,pv);f.not_(NOT("$@10.040"),.192f,p.y+.018f,.50f,pv);
 float tt=f.kt(6,8)-(f.T-f.t);const string sy[]={NOT("$@36.521 TL"),NOT("$@39.108 TL"),NOT("$@42.654 TL"),NOT("$@44.970 TL"),NOT("$@46.561 TL")};if(f.t>tt){int i=min(4,int((f.t-tt)/.09f));f.not_(sy[i],.5f,.150f,i<4?.95f:.95f+.06f*expf(-(f.t-tt-.36f)*7));f.not_(NOT("her ay eline geçerdi"),.5f,.230f,1.f,s(tt+.3f,tt+.6f,f.t));}}
// ---- 7: 613 saat
void s7(F&f){stil=KIL;gece(f);gece_=false;f.gun=norm(V{-.55f+.9f*f.u,.62f,.85f});IS={{1.15f,1.08f,1.0f},{1.0f,.9f,.8f},R_(7a90c8),R_(5a4a4a),.34f,.16f};GK={R_(060a16),R_(121c34),{},0,0};sisK=0;
 G g{f.d,{},rz(.10f)*rx(-.12f),1};V au=R_(f0b46a);
 for(int q:{-1,1})g.yama(MATTE,40,60,[&](float u,float v){float x=(u-.5f)*1.02f*(1-.12f*v),y=q*(1.05f+2.6f*v);float a=floorf(v*22),b=frac(v*22)-.5f,c=frac(u*7+.5f*(int(a)&1))-.5f;float d_=.02f*(1-4*b*b)*(1-3*c*c);return Vertex{{x,y,-.10f-.5f*v*v+d_+.05f*(1-sq(2*u-1))},R_(8a3c1c)*(.85f+.2f*(1-4*b*b)),{x,y,0}};});
 for(int q:{-1,1})for(int i=0;i<20;i++)for(int r:{-1,1})g.egg(DUZ,{r*.455f*(1-.05f*i/20.f),q*(1.2f+.11f*i),-.045f-.5f*sq(.0423f*i+.057f)},{.010f,.032f,.010f},R_(f0c890),{},8);
 for(int q:{-1,1})for(int r:{-1,1})g.loft(METAL,14,[&](float u){return bez(V{r*.72f,q*.75f,-.06f},V{r*.72f,q*1.12f,-.03f},V{r*.62f,q*1.34f,-.16f},u);},[&](float u){return V{.11f*(1-.35f*u),.09f,0};},au,20);
 M F0=rx(pi/2);g.torna(METAL,{},{{0,-.16f},{.98f,-.16f},{1.06f,-.08f},{1.08f,.02f},{1.05f,.09f},{1.0f,.13f},{.955f,.12f},{.93f,.075f},{.925f,.03f}},au,110,F0);
 g.torna(METAL,{1.12f,0,0},{{0,-.02f},{.10f,-.02f},{.12f,.0f},{.12f,.12f},{.10f,.15f},{0,.16f}},au,40,rz(-pi/2));for(int i=0;i<22;i++){float a=tau*i/22;g.rkutu(METAL,{1.19f,.122f*cosf(a),.122f*sinf(a)},{.055f,.010f,.010f},.006f,au*.9f,rx(a),3);}
 g.yama(GLAZE,220,90,[&](float u,float v){float a=u*tau,r=.70f*v;float w=sinf(r*120+6*sinf(a*12)),dw=cosf(r*120+6*sinf(a*12));V e{sinf(a),cosf(a),0};return Vertex{e*r+Z*.03f,mix(R_(0c3f86),R_(1c8ac8),.5f+.35f*w)*(.75f+.35f*(1-v)),{r,a,0},norm(Z+e*(dw*.30f))};},true);
 g.yama(GLAZE,120,4,[&](float u,float v){float a=u*tau,r=.70f+.235f*v;V e{sinf(a),cosf(a),0};return Vertex{e*r+Z*.032f,R_(0a1c4a),{},Z};},true);f.d.ring(METAL,g.P({0,0,.034f}),g.a,.70f,.008f,au,110,6);
 for(int i=0;i<60;i++){M m=rz(-tau*i/60);g.rkutu(METAL,m*V{0,.908f,.036f},{.0035f,i%5?.012f:.020f,.003f},.002f,au,m,3);}
 float ay=f.u*11.9f;for(int i=0;i<12;i++){M m=rz(-tau*i/12);bool on=ay>=i;g.rkutu(on?ISIK:METAL,m*V{0,.655f,.045f},{.020f,.045f,.012f},.008f,on?V{300,225,90}:au,m,4);}
 float ak=-tau*ay/12,yl=-tau*(ay*1.0f);for(auto[a,l,w,z]:{array<float,4>{ak,.46f,.030f,.062f},{yl,.68f,.020f,.076f}}){M m=rz(a);g.yama(METAL,4,20,[&](float u,float v){float h=w*(1-.85f*v)*(v<.12f?.5f:1),x=(u-.5f)*2;return Vertex{m*V{x*h,l*v-.08f,z+.012f*(1-abs(x))},R_(ffd9a0),{}};});}{M m=rz(-f.T*tau/6);g.tup(METAL,2,[&](float u){return m*V{0,-.18f+.98f*u,.090f};},KIR,.006f,.003f);}
 g.egg(METAL,{0,0,.085f},{.042f,.042f,.022f},au);
 // zemin ve paralar
 f.d.grid(MATTE,20,20,[&](float u,float v){return Vertex{{-5+10*u,-5+10*v,-.75f},R_(0e1830),{}};});for(int i=0;i<60;i++)paraD(f.d,{bipolar(i)*1.9f,-2.35f+1.0f*rnd(i+50)-.25f*abs(bipolar(i)),-.62f+.05f*(i%6)},rx(.3f*bipolar(i+3))*ry(.3f*bipolar(i+7)),.17f);
 f.d.softness=.06f;f.kam({.55f-.5f*f.u,-.25f,7.4f-.4f*f.u},{0,.25f,0},37,{0,0,.05f},14);f.ge=5.5f;f.or_={};
 f.not_(NOT("@HER AY"),.5f,.140f,.92f*sek(f.t/.45f));f.not_(NOT("2027 yılı boyunca"),.5f,.222f,.86f,f.dan(7,4));}
// ---- 8: 532 gotik kukla
void s8(F&f){stil=KIL;gece(f);gece_=false;f.gun=norm(V{-.8f,.75f,.35f});IS={{.50f,.62f,1.0f},{.8f,.55f,.35f},R_(6a5a9a),R_(8a3a2a),.36f,.12f};GK={R_(1a0c14),R_(1a0c14),{},0,0};sisK=0;f.d.softness=.13f;f.d.vignette=.7f;
 f.d.grid(MATTE,60,30,[&](float u,float v){float x=-3+6*u;return Vertex{{x,5.6f*v,-1.7f},(int(floorf(u*34))%2)?R_(5a1f2a):R_(48161f),{}};});
 {G p{f.d,{-1.15f,2.25f,-1.62f},rz(.07f),1};p.d.box(ISIK,p.c,{.55f,.95f,.02f},R_(4a8ae0),p.a);p.egg(ISIK,{.22f,.48f,.03f},{.15f,.15f,.01f},R_(e8f0ff));for(int i=-1;i<=2;i++)rk(p,WOOD,{-.18f+.36f*(i-.0f)-.18f,0,.05f},{.028f,.98f,.04f},.01f,R_(1e1218));for(int i=0;i<5;i++)rk(p,WOOD,{0,-.95f+.475f*i,.05f},{.58f,.028f,.04f},.01f,R_(1e1218));}
 for(int r=0;r<3;r++){float y=1.35f+.72f*r;f.W.rkutu(WOOD,{1.0f,y,-1.45f},{.95f,.04f,.22f},.015f,R_(5a2a18));for(int i=0;i<9;i++){float x=.18f+.20f*i,h=.16f+.16f*rnd(i+r*20);V c=(const V[]){R_(3a6a4a),R_(8a4a1f),R_(3a4a7a),R_(7a2a3a),R_(b88a3a)}[(i*3+r)%5];if(rnd(i+r*9)>.45f){f.W.torna(GLAZE,{x,y+.04f,-1.42f},{{0,0},{.065f,.0f},{.07f,h*.6f},{.028f,h*.85f},{.028f,h*1.15f},{0,h*1.15f}},c,18);}else f.W.rkutu(MATTE,{x,y+.04f+h*.8f,-1.42f},{.055f,h*.8f,.13f},.01f,c,rz(.06f*bipolar(i)));}}
 f.W.rkutu(WOOD,{0,.80f,.42f},{2.2f,.06f,.62f},.03f,R_(6a2a1a));for(int i=-5;i<=5;i++)f.W.rkutu(WOOD,{i*.36f,.34f,.94f},{.17f,.40f,.03f},.02f,R_(54202a));for(int i=0;i<3;i++)f.W.rkutu(MATTE,{-1.02f+.03f*i,.90f+.085f*i,.55f},{.24f,.040f,.17f},.015f,(const V[]){R_(8a2a2a),R_(2a5a4a),R_(8a6a2a)}[i],ry(.2f-.15f*i));
 // mum
 {V o{.86f,.86f,.16f};f.W.torna(METAL,o,{{0,0},{.15f,0},{.16f,.02f},{.05f,.05f},{.035f,.16f},{.09f,.20f},{.09f,.22f},{0,.22f}},R_(d8a040),36);f.W.torna(MATTE,o,{{.055f,.21f},{.058f,.40f},{.052f,.52f},{0,.51f}},R_(f4e0b8),24);float tt=.012f*tit(f.T,17);f.d.loft(ISIK,14,12,[&](float u){float r=.030f*sinf(pi*powf(u,.62f))+.0005f;return Vertex{o+V{tt*u,.52f+.16f*u,0},mix(V{420,330,160},V{330,150,30},u),{r,r,0}};});isik(f,o+V{0,.66f,.06f},{2.3f,1.25f,.42f},.85f);}
 // boş kutu
 float ac=sek((f.t-.35f)/.7f);G b{f.d,{.42f,.86f,.48f},ry(-.30f),1};V kk=R_(c02a24);for(int q:{-1,1}){rk(b,GLAZE,{q*.285f,.19f,0},{.022f,.19f,.22f},.01f,kk);rk(b,GLAZE,{0,.19f,q*.205f},{.30f,.19f,.018f},.01f,kk);}rk(b,DUZ,{0,.02f,0},{.28f,.02f,.20f},.01f,R_(2a0c12));for(int i=0;i<12;i++){float x=-.24f+.16f*(i%4),y=.07f+.12f*(i/4);rk(b,METAL,{x,y,.226f},{.022f,.022f,.006f},.004f,ALT,rz(pi/4));}for(int q:{-1,1})for(float y:{.02f,.37f})rk(b,METAL,{0,y,q*.222f},{.31f,.018f,.012f},.006f,ALT);
 {G l=b.alt({0,.385f,-.215f},rx(-1.95f*ac));rk(l,GLAZE,{0,.02f,.215f},{.31f,.025f,.225f},.012f,kk);rk(l,DUZ,{0,-.008f,.215f},{.26f,.006f,.175f},.004f,R_(4a1020));}
 {float w=.10f*sinf(f.T*5)*(1-.4f*f.u);int n=90;b.loft(METAL,n,[&](float u){float a=u*tau*6;return V{.055f*cosf(a)+w*u*u*2,.04f+.52f*ac*u,.055f*sinf(a)};},[&](float u){return gray(.010f);},R_(c8d0dc),8);rk(b,DUZ,{w*2,.62f*ac+.09f,0},{.15f,.085f,.008f},.006f,KR,rz(-w*2));}
 {float a=f.T*1.7f;V o=b.P({.10f+.16f*sinf(a),.98f+.10f*sinf(a*2.3f),.22f});for(int q:{-1,1})f.d.ell(DUZ,o+V{q*.045f,.01f+.03f*sinf(f.T*30),0},{.05f,.006f,.035f},R_(d8c8a8),rz(q*(.5f+.6f*sinf(f.T*30))),12);f.d.ell(TUY,o,{.010f,.010f,.035f},R_(8a7050),{},10);}
 auto k=kisi(f.d,KUKLA,{.y={-.52f,0,-.35f},.ry=.42f,.s=1.10f,.egik=.10f,.kx=.12f,.kz=-.10f,.sol=V{-.40f,1.72f,.28f},.sag=V{.42f,1.02f,.52f},.solEl="acik",.sagEl="acik",.kas=1.1f*ac,.gul=-.8f*ac,.ag=.55f*ac,.agx=.75f,.goz=0,.bakD=b.P({0,.45f,0})},f.T);
 k.K.torna(GLAZE,{0,.545f,-.01f},{{0,0},{.36f,.0f},{.365f,.02f},{.235f,.035f},{.215f,.20f},{.245f,.42f},{0,.425f}},R_(1e1620),44,rz(-.12f));k.K.torna(GLAZE,{0,.545f,-.01f},{{.236f,.03f},{.228f,.10f},{.215f,.10f}},KIR,44,rz(-.12f));k.K.d.ring(METAL,k.K.P({.088f,.375f,.235f}),k.K.a*ry(.14f),.082f*1.1f,.011f,ALT,36,8);k.K.tup(METAL,10,[&](float u){return bez(V{.165f,.36f,.21f},V{.26f,.20f,.24f},V{.20f,.02f,.20f},u);},ALT,.005f);
 {G p=k.B;for(int q:{-1,1})p.egg(GLAZE,{q*.055f,1.40f,.165f},{.055f,.040f,.025f},KIR,rz(q*.3f),14);p.egg(GLAZE,{0,1.40f,.18f},gray(.022f),KIR*.8f);}
 f.kam({.25f-.15f*f.u,1.75f,4.3f-.25f*f.u},{.02f,1.86f,-.1f},49,{-.1f,1.6f,.1f},16,.03f);f.ge=5;f.or_={0,1.4f,0};
 {auto q=f.ekr(b.P({.10f*sinf(f.T*5)*(1-.4f*f.u)*2,.62f*ac+.09f,.01f}));f.not_(NOT("#BOŞ"),q.x,q.y,.44f,s(.5f,.7f,f.t));}
 if(f.T<f.kt(8,6)-.05f){f.not_(NOT("DAĞITILACAK PARA"),.5f,.120f,.95f*sek(f.t/.45f));f.not_(NOT("#@DEĞİL"),.5f,.195f,.85f*sek((f.t-.35f)/.35f));}else{f.not_(NOT("$@455 BİN"),.5f,.140f,.88f*f.dan(8,6,-.05f,.2f));f.not_(NOT("yatırımcının birikimi"),.5f,.222f,.88f,f.dan(8,11));}}
// ---- 9: 38 demiryolu afişi
void vagon(const G&g,V c,bool lok,int no){rk(g,GLAZE,{0,.42f,0},{.40f,.10f,.95f},.05f,R_(2a2a3a));if(lok){rk(g,GLAZE,{0,.86f,.05f},{.42f,.44f,.92f},.16f,c);rk(g,GLAZE,{0,1.0f,-.78f},{.34f,.17f,.10f},.05f,R_(20304a));g.egg(ISIK,{0,.66f,.98f},gray(.07f),{300,250,150});}else{for(int q:{-1,1}){rk(g,GLAZE,{q*.40f,.74f,0},{.035f,.28f,.93f},.02f,c);rk(g,GLAZE,{0,.74f,q*.90f},{.40f,.28f,.035f},.02f,c);}for(int q:{-1,1})rk(g,GLAZE,{q*.44f,.78f,0},{.012f,.05f,.93f},.008f,KR);for(int i=0;i<150;i++){float x=bipolar(i+no*300)*.33f,z=bipolar(i+no*300+7000)*.80f;float y=.92f+.24f*(1-sq(x/.36f))*(1-pow4(z/.86f))*rnd(i+3)+.05f;para(g.d,g.P({x,y,z}),g.a*rx(pi/2+.8f*bipolar(i+1))*ry(.8f*bipolar(i+2)),.105f*g.k,i%2?R_(ffce48):R_(ffb21e),14);}}
 for(int q:{-1,1})for(float z:{-.6f,.6f})g.d.solid(METAL,g.P({q*.36f,.22f,z}),g.P({q*.44f,.22f,z}),.19f*g.k,R_(3a3a4a),-1,20);}
void s9(F&f){stil=KIL;gunduz(f);f.gun=norm(V{.15f,.85f,-.45f});IS={{1.35f,1.18f,.78f},{1.4f,1.1f,.7f},R_(8ac0c8),R_(8aa86a),.52f,.22f};GK={R_(ffe9a8),R_(ffe9a8),{},0,0};SIS=R_(fff0b8);sisB=10;sisK=.93f;f.d.aoStrength=.8f;
 float R=13;int v0=f.d.verts.size();
 f.d.grid(MATTE,150,110,[&](float u,float v){float x=(u-.5f)*tau*R*.98f,z=6-85*v;int a=floorf(x/3.1f+.3f*sinf(z*.3f)),b=floorf(z/4.2f);V c=(const V[]){R_(8cc05a),R_(5aa04a),R_(e8c24a),R_(f0a83a),R_(6ab04a),R_(b8d066)}[int(rnd(a*37+b*113+900)*5.99f)];if(abs(x)<2.4f)c=R_(7ab854);if(abs(x+11)<1.5f+.5f*sinf(z*.2f))c=R_(3a8ad0);return Vertex{{x,.10f*noise(V{x*.4f,z*.4f,0})*s(2,4,abs(x)),z},c*(1+.05f*sinf(x*9)),{x,z,0}};});
 for(int i=0;i<520;i++){float x=bipolar(i*3+5)*R*2.9f,z=4-60*powf(rnd(i*3+6),1.2f);if(abs(x)<2.2f||abs(x+11)<2.4f)continue;float h=.7f+.8f*rnd(i+8);V p{x,0,z};for(int j=0;j<2;j++)f.d.solid(YAPRAK,p+Y*(h*(.12f+.38f*j)),p+Y*(h*(.75f+.42f*j)),h*(.30f-.08f*j),mix(R_(1f5a3a),R_(3a8a4a),rnd(i)),.001f,9);}
 for(int i=0;i<120;i++){int k=i/8;float x=(k%2?1:-1)*(3.6f+6.5f*rnd(k+70))+1.5f*bipolar(i+90),z=-3-46*rnd(k+80)+1.8f*bipolar(i+95);if(abs(x)<2.7f)continue;f.W.rkutu(MATTE,{x,.42f,z},{.42f,.42f,.36f},.02f,i%3?R_(fff4dc):R_(ffe0b0));f.d.grid(MATTE,2,2,[&](float u,float v){float a=2*v-1;return Vertex{{x+(u-.5f)*1.0f,.84f+.38f*(1-abs(a)),z+a*.45f},R_(e0482e),{}};});for(int q:{-1,1})f.W.rkutu(GLAZE,{x+q*.18f,.42f,z+.37f},{.07f,.11f,.012f},.008f,R_(2a5a8a),{},3);}
 // ray
 for(int q:{-1,1}){float x=q*.92f;f.d.grid(MATTE,6,60,[&](float u,float v){return Vertex{{x+(u-.5f)*1.5f,.16f-.10f*sq(2*u-1),6-80*v},R_(b0a490),{}};});for(int i=0;i<90;i++)kutu(f,WOOD,{x,.18f,5.5f-i*.6f},{.52f,.035f,.11f},R_(7a4a2a));for(int r:{-1,1})f.d.grid(METAL,3,60,[&](float u,float v){return Vertex{{x+r*.36f+(u-.5f)*.09f,.27f-.04f*abs(2*u-1),6-80*v},R_(c8ccd8),{},Y};});}
 float zt=-3.0f-3.6f*f.t;for(int i=0;i<5;i++){G g{f.d,{.92f,.14f,zt-2.05f*i},ry(pi),1};vagon(g,i%2?R_(1f56b8):R_(d8322c),i==4,i);}
 for(size_t i=v0;i<f.d.verts.size();i++){auto&v=f.d.verts[i];float a=v.p.x/R,h=R-v.p.y;v.p={h*sinf(a),R-h*cosf(a),v.p.z};if(len2(v.n)>.1f)v.n=rz(a)*v.n;}
 {V o{0,R,-74};for(int i=0;i<12;i++){M m=rz(tau*i/12);f.d.bar(ISIK,o+m*V{1.2f,0,0},o+m*V{11,0,0},.13f,R_(d8b868),6);}for(float r:{1.2f,6.f,11.f})f.d.ring(ISIK,o,{},r,.22f,R_(d8b868),70,6);f.d.solid(ISIK,o-Z*1.f,o-Z*.9f,11.5f,V{300,270,170},-1,60);}
 // geride kalan aile
 kisi(f.d,USTA,{.y={-1.35f,.16f,.9f},.ry=2.75f,.sag=V{.36f,1.80f,.12f},.sagEl="acik",.kas=.8f,.gul=-.6f,.kf=3},f.T);
 f.kam({-.35f,2.35f,5.2f},{.25f,3.35f,-12},58,{0,1.5f,-4},7);f.ge=26;f.or_={0,3,-8};
 f.not_(NOT("BU PARA"),.5f,.120f,1.05f*sek(f.t/.4f));f.not_(NOT("$SAHİPLERİNE"),.5f,.182f,1.25f*f.dan(9,4,-.1f,.2f));f.not_(NOT("@DÖNER Mİ?"),.5f,.262f,.88f*f.dan(9,5,-.1f,.2f));}
void kur(){FILM["fon"]={KIL,{{0,0,s1},{1,0,s2},{3,0,s3},{4,0,s4},{5,0,s5},{6,0,s6},{7,0,s7},{8,0,s8},{9,0,s9}}};}
}
