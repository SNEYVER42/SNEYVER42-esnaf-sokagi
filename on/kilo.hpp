#pragma once
// 826 milyar lira kaç kilo, kaç tır, kaç ev: C++ sahneleri (gerçekçi sahneler kilo/ciz.py, baskı sahneleri kilo/baski.py)
#include "fon.hpp"
namespace kilo{
using fon::ALT;using fon::LAC;using fon::KIR;using fon::KR;using fon::para;
const V MOR=R_(9a72c0),MORA=R_(c4a4de),MORK=R_(6a4490),BANT=R_(f0962a);
void bos(F&f){stil=KIL;f.kam({0,1,4},{0,1,0},40);}   // bu aralık başka çizerden gelir
// para balyası: mor kâğıt, turuncu bant
void balya(const G&g,V o,V h,int nx,int k=0){rk(g,MATTE,o,h,.02f,mix(MOR,MORA,.35f+.3f*rnd(k)));for(int i=0;i<nx;i++){float x=o.x-h.x+2*h.x*(i+.5f)/nx;g.d.box(MATTE,g.P({x,o.y,o.z}),V{h.x/nx*.20f,h.y+.006f,h.z+.006f}*g.k,BANT,g.a);if(i)g.d.box(MATTE,g.P({o.x-h.x+2*h.x*i/nx,o.y,o.z}),V{.006f,h.y+.004f,h.z+.004f}*g.k,MORK,g.a);}int m=max(2,int(h.y*9));for(int j=1;j<m;j++)g.d.box(MATTE,g.P({o.x,o.y-h.y+2*h.y*j/m,o.z}),V{h.x+.004f,.004f,h.z+.004f}*g.k,MORK*1.15f,g.a);}
void kulce(const G&g,V o,float s,V c=R_(ffbe2a)){g.d.grid(METAL,1,1,[&](float u,float v){return Vertex{g.P(o+V{(u-.5f)*s*1.6f,s*.5f,(v-.5f)*s*.6f}),c,{}};});for(int e=0;e<4;e++){M m=ry(e*pi/2);float a=e%2?.5f:1.f,b=e%2?1.f:.5f;g.d.grid(METAL,1,1,[&](float u,float v){float k=1-.2f*v;return Vertex{g.P(o+m*V{(2*u-1)*s*a*k*.98f,s*.5f*v,s*b*k}),c*(.9f+.1f*v),{}};});}}
// tır: +x yönüne gider, boy ~3.9
void tir(F&f,const G&g,V c,float don,bool altin=false,int k=0){V kr=R_(e8ecf4),ko=R_(2a2a38);
 rk(g,GLAZE,{-.55f,.38f,0},{1.42f,.05f,.40f},.03f,ko);rk(g,GLAZE,{-.55f,.47f,0},{1.45f,.045f,.44f},.03f,c*.9f);
 if(altin){for(int j=0;j<4;j++)for(int i=0;i<9-j;i++)for(int q=0;q<3;q++)kulce(g,{-1.78f+.155f*j+.31f*i,.515f+.115f*j,-.27f+.27f*q},.115f);}
 else for(int i=0;i<3;i++)balya(g,{-1.50f+.95f*i,.92f,0},{.455f,.40f,.40f},4,k*3+i);
 G b=g.alt({1.32f,0,0});rk(b,GLAZE,{0,.40f,0},{.46f,.09f,.42f},.04f,ko);rk(b,GLAZE,{.02f,.92f,0},{.40f,.48f,.43f},.12f,c);rk(b,GLAZE,{.12f,1.08f,0},{.312f,.20f,.436f},.05f,R_(26405e));rk(b,GLAZE,{.405f,1.08f,0},{.03f,.20f,.36f},.03f,R_(3a6a92));rk(b,GLAZE,{-.12f,1.46f,0},{.24f,.10f,.38f},.07f,c*.92f);
 rk(b,METAL,{.43f,.62f,0},{.02f,.13f,.26f},.015f,kr);for(int j=-1;j<2;j++)rk(b,GLAZE,{.445f,.62f+.075f*j,0},{.015f,.014f,.25f},.01f,ko);for(int q:{-1,1}){b.egg(ISIK,{.435f,.48f,q*.31f},{.03f,.055f,.075f},{300,285,215});rk(b,METAL,{-.44f,1.02f,q*.36f},{.035f,.62f,.035f},.03f,kr);rk(b,GLAZE,{.30f,1.06f,q*.50f},{.03f,.12f,.04f},.02f,ko);}
 for(float x:{-1.62f,-1.27f,-.92f,.92f,1.62f})for(int q:{-1,1}){V o{x,.215f,q*.36f};g.d.solid(DUZ,g.P(o-Z*.075f),g.P(o+Z*.075f),.215f*g.k,R_(22222c),-1,28);g.d.solid(METAL,g.P(o+Z*(q*.076f)),g.P(o+Z*(q*.088f)),.115f*g.k,kr,-1,18);for(int i=0;i<5;i++){M m=rz(-don+tau*i/5);g.d.ell(METAL,g.P(o+m*V{.066f,0,0}+Z*(q*.09f)),gray(.017f*g.k),ko,{},6);}}
}
const V TR[]={R_(e0402e),R_(2a6ad8),R_(f0a01e),R_(1f9a6a),R_(f4f0e6),R_(7a3ab0)};
void uzakTir(F&f,V o,float a,float s_,int i){G g{f.d,o,ry(a),s_};auto k=[&](V p,V h,V c){f.d.box(MATTE,g.P(p),h*s_,c,g.a);};k({-.55f,.44f,0},{1.42f,.09f,.42f},R_(2a2a38));k({-.55f,.94f,0},{1.38f,.42f,.40f},MOR);for(int j=0;j<4;j++)k({-1.55f+.67f*j,.94f,0},{.09f,.43f,.41f},BANT);k({1.32f,.86f,0},{.42f,.58f,.42f},TR[i%6]);k({1.56f,1.08f,0},{.2f,.18f,.43f},R_(26405e));for(float x:{-1.4f,-.9f,.95f,1.6f})k({x,.18f,0},{.2f,.18f,.42f},R_(1c1c26));}
float tepe(float x,float z){return .8f*sinf(x*.11f+1)*cosf(z*.09f)+.5f*sinf(x*.23f+z*.17f);}
void ova(F&f,float w,function<float(float,float)>yolu){f.d.grid(MATTE,170,170,[&](float u,float v){float x=(u-.5f)*w,z=(v-.5f)*w;float y=yolu(x,z);float t=noise(V{x*.16f,z*.16f,3})+.5f*noise(V{x*.5f,z*.5f,1});int a=floorf(x/6.3f+.25f*sinf(z*.3f)),b=floorf(z/5.1f);V c=mix(R_(86b850),(const V[]){R_(a8c858),R_(6aa448),R_(e2c45a),R_(8cbc50),R_(c8b050)}[int(rnd(a*37+b*113+900)*4.99f)],.75f);return Vertex{{x,y,z},c*(1+.10f*t),{x,z,0}};});}
// ---- 10: konvoy, yandan
void konvoy(F&f){stil=KIL;gunduz(f);f.gun=norm(V{-.55f,.75f,.8f});GK={R_(3a9ade),R_(d4eef0),R_(ffffff),.9f,0};sisB=16;sisK=.55f;
 ova(f,90,[&](float x,float z){return -.03f+ (z<-3?s(3,14,-z)*(1.6f+1.6f*sinf(x*.13f+2)+.7f*sinf(x*.31f)):0);});
 f.d.grid(YOL,60,6,[&](float u,float v){return Vertex{{-30+60*u,.0f,-2.4f+4.4f*v},R_(565a6a),{60*u,4*v,0}};});float yol=f.t*2.6f;for(int i=0;i<40;i++){float x=-24+1.6f*i-fmodf(yol,1.6f)*0;f.d.box(DUZ,{x,.008f,-1.05f},{.42f,.004f,.045f},R_(fff4d8));}for(float z:{-2.28f,1.88f})f.d.box(DUZ,{0,.008f,z},{30,.004f,.04f},R_(fff4d8));
 for(int i=0;i<34;i++){float x=-26+1.6f*i;f.W.rkutu(METAL,{x,.26f,-2.9f},{.035f,.26f,.035f},.01f,R_(c8ccd4),{},3);}f.d.box(METAL,{0,.44f,-2.86f},{30,.07f,.02f},R_(dfe4ea));
 for(int i=0;i<44;i++){float x=-22+44*rnd(i+3),z=-4.6f-11*rnd(i+77);agacC(f,{x,.0f+s(3,14,-z)*(1.6f+1.6f*sinf(x*.13f+2)+.7f*sinf(x*.31f)),z},.62f+.35f*rnd(i+9),i%3?R_(4fa84a):R_(7ab83a),i);}
 for(int i=0;i<6;i++){float x=3.6f-4.75f*i+yol;float h=.012f*sinf(f.T*17+i*2);tir(f,{f.d,{x,h,.45f},{},1},TR[i%6],yol/.215f+i,false,i);}
 f.kam({2.6f-.9f*f.u,2.5f,10.2f-.4f*f.u},{-.15f,1.95f,0},47,{0,1,.5f},7);f.ge=9;f.or_={0,1,0};
 f.not_(NOT("1 tır = 25 ton"),.5f,.112f,1.f,1-f.dan(10,6,-.1f,.15f));if(!f.once(10,6))f.not_(NOT("$@187 TIR"),.5f,.150f,1.22f*f.dan(10,6,-.05f,.25f));}
// ---- 11: üç kilometre kuyruk, havadan
void kuyruk(F&f){stil=KIL;gunduz(f);f.gun=norm(V{-.7f,.62f,.45f});IS.key=IS.key*1.05f;GK={R_(4aa4de),R_(ffe6c0),R_(ffffff),.8f,0};sisB=70;sisK=.75f;SIS=R_(ffe9cc);
 auto yl=[](float q){return V{9.5f*sinf(q*.075f)*(1-.25f*sat(q/110)),0,18-q*.92f};};   // q: yol boyu
 ova(f,150,[&](float x,float z){float q=(18-z)/.92f;float d=abs(x-yl(q).x);return -.05f+s(2.5f,11,d)*(1.1f+1.5f*tepe(x,z))+s(60,75,-z)*8*(.6f+.4f*sinf(x*.12f));});
 f.d.grid(YOL,260,5,[&](float u,float v){float q=-6+118*u;V a=yl(q),b=yl(q+.1f);V n=norm(cross(b-a,Y));return Vertex{a+n*((v-.5f)*2.7f)+Y*.03f,R_(5a5e6e),{q,v*3,0}};});for(int i=0;i<190;i++){float q=-6+.62f*i;V a=yl(q),b=yl(q+.28f);f.d.bar(DUZ,a+Y*.05f,b+Y*.05f,.035f,R_(fff4d8),4);}
 for(int i=0;i<420;i++){float x=60*bipolar(i*3),z=20-85*rnd(i*3+1);float q=(18-z)/.92f,d=abs(x-yl(q).x);if(d<3.4f)continue;float y=-.05f+s(2.5f,11,d)*(1.1f+1.5f*tepe(x,z))+s(60,75,-z)*8*(.6f+.4f*sinf(x*.12f)),h=.8f+.7f*rnd(i);f.d.solid(YAPRAK,{x,y,z},{x,y+h*1.5f,z},h*.42f,mix(R_(3a8a44),R_(7ab04a),rnd(i+5)),.02f,8);}
 float kk=.34f;int n=0;for(int i=0;i<187;i++){float q=-4.5f+i*1.30f+1.1f*f.t;if(q<-5||q>111)continue;n++;V a=yl(q),b=yl(q+.05f),t=norm(a-b),y=norm(cross(t,Y));uzakTir(f,a+y*-.50f+Y*.04f,atan2f(-t.z,t.x),kk,i);}
 float u=smooth(f.u);f.kam(V{3.4f-2.8f*u,4.6f+7.5f*u,24.5f+1.5f*u},{1.4f-1.2f*u,.6f-1.6f*u,2-9*u},50,{2,0,6},4);f.ge=40;f.or_={0,0,-6};
 f.not_(NOT("$@3 KİLOMETRE"),.5f,.140f,1.f*f.dan(11,3,-.05f,.25f));f.not_(NOT("tır kuyruğu"),.5f,.222f,1.1f,f.dan(11,5));}
// ---- 12: sayan adam, sakal uzar
void say(F&f){stil=KIL;icmekan(f,.98f);f.gun=norm(V{-.7f,.85f,.75f});odaCiz(f,R_(2f7f86),R_(3a929a),R_(9a6238),3.2f,3.3f,-1.9f);
 float bs=f.kt(13,3)-(f.T-f.t),sn=f.kt(13,7)-(f.T-f.t)+.25f,yas=smooth((f.t-bs)/(sn-bs));
 // pencere: gece gündüz akar
 {float w=.5f+.5f*sinf((f.t<bs?1.2f:1.2f+(f.t-bs)*9.f));V c=mix(R_(16245a),R_(8ad0f0),w);pencere(f,{-1.25f,2.15f,-1.86f},.50f,.62f,c,R_(e8a83a));if(w<.4f)f.d.ell(ISIK,{-1.12f,2.4f,-1.83f},gray(.10f),{270,262,215},{},16);else f.d.ell(ISIK,{-1.40f,2.42f,-1.83f},gray(.12f),{300,250,130},{},16);}
 // saat
 {V o{1.15f,2.35f,-1.82f};f.d.solid(WOOD,o,o+Z*.06f,.40f,R_(7a3a1e),-1,40);f.d.solid(DUZ,o+Z*.06f,o+Z*.07f,.34f,R_(fff6e0),-1,40);for(int i=0;i<12;i++){M m=rz(tau*i/12);f.d.box(DUZ,o+m*V{0,.28f,.075f},{.012f,.035f,.004f},R_(2a1a24),m);}float a=-f.t*(1.2f+14*s(bs,bs+.6f,f.t));for(auto[q,l,w]:{array<float,3>{a,.27f,.012f},{a/12,.18f,.018f}}){M m=rz(q);f.d.box(DUZ,o+m*V{0,l*.45f,.085f},{w,l*.55f,.004f},R_(2a1a24),m);}}
 f.W.rkutu(WOOD,{0,.92f,.52f},{1.75f,.05f,.52f},.03f,R_(8a4a26));for(int q:{-1,1})f.W.rkutu(WOOD,{q*1.5f,.45f,.6f},{.07f,.45f,.07f},.02f,R_(6a3418));
 G z{f.d,{},{},1};float art=.25f+.75f*yas;for(int q:{-1,1})for(int i=0;i<3;i++){float h=(.10f+.42f*rnd(i*3+q+5))*art;balya(z,{q*(.86f+.42f*(i%2)+.05f*i),.975f+h,.30f+.24f*i-(i==2?.25f:0)},{.17f,h,.095f},1,i+q*4);}
 for(int j=0;j<3;j++)for(int i=0;i<4;i++){float h=(.5f+.7f*rnd(i+j*7+2))*art;balya(z,{(i<2?-1:1)*(1.15f+.55f*(i%2)+.2f*j),h,-1.25f+.42f*j},{.22f,h,.14f},1,i+j*5);}
 int fi=1+int(5.99f*yas);for(int i=0;i<fi;i++){V o{-.62f+.17f*(i%3)+.03f*(i/3),.97f+.0f,.86f-.13f*(i/3)};f.W.torna(GLAZE,o,{{0,0},{.05f,0},{.065f,.11f},{.056f,.11f},{.045f,.02f},{0,.02f}},i%2?R_(e8e0d0):KIR,20);f.d.solid(DUZ,o+Y*.07f,o+Y*.075f,.052f,R_(3a1c10),-1,16);}
 Giyim a=fon::USTA;a.kasket=0;a.sac=mix(R_(2a1610),R_(f4f0ea),yas);a.biyik=1;a.kas=mix(a.kas,R_(d8d0c8),yas);a.ust=R_(e8d8b8);a.yelek=1;a.yel=R_(7a2a3a);
 float r=f.T*9;V el{.14f+.16f*(.5f+.5f*sinf(r)),1.10f+.09f*max(0.f,cosf(r)),.56f};
 auto k=kisi(f.d,a,{.y={-.02f,0,-.12f},.egik=.10f+.05f*yas,.kx=.12f,.sol=V{-.16f,1.12f,.58f},.sag=el,.solEl="tut",.sagEl="tut",.kas=-.1f-.25f*yas,.kiz=.25f*yas,.gul=.15f-.55f*yas,.ag=.10f+.10f*abs(sinf(f.T*8)),.by=-.55f,.goz=.12f+.40f*yas},f.T);
 // sakal: çeneden masaya uzanır
 if(yas>.02f){V c=mix(R_(6a5040),R_(faf6f0),s(0,.6f,yas));for(int i=0;i<15;i++){float q=(i-7)/7.f,L=(.10f+.62f*yas)*(1-.38f*q*q);k.K.loft(HAIR,18,[&](float u){return V{q*(.165f+.02f*u)*(1-.35f*u*yas)+.012f*sinf(u*9+i*2+f.T*3),.075f+.05f*q*q-L*u,.205f-.075f*q*q+.10f*sinf(min(1.f,u*1.3f)*pi*.5f)+.012f*(i%2)};},[&](float u){return gray(.036f*powf(max(.02f,1-u*u*.93f),.6f));},c*(i%2?1.f:.95f),9);}}
 for(int i=0;i<2;i++){V o=k.el[i].P({0,.06f,.02f});G b{f.d,o,ry(.2f*i)*rx(.5f),1};b.rkutu(MATTE,{0,.02f,.03f},{.12f,.008f,.055f},.004f,MORA);b.rkutu(MATTE,{.05f,.03f,.03f},{.028f,.003f,.030f},.002f,MORK);}
 for(int i=0;i<2;i++){float h=frac(f.T*1.5f+i*.5f);f.W.rkutu(MATTE,{.20f+.35f*h,1.12f+.22f*sinf(h*pi),.60f},{.12f,.003f,.055f},.002f,MORA,rz(-h*2.4f),3);}
 // örümcek ağı
 if(yas>.45f){float q=s(.45f,.9f,yas);V o{1.62f,3.02f,-1.80f};for(int i=0;i<6;i++){float b=pi+.1f+i*.27f;f.d.bar(ISIK,o,o+V{cosf(b),sinf(b),0}*(.75f*q),.0045f,R_(e8eef0),4);for(int j=1;j<5&&i<5;j++){float l=.16f*j*q,b2=b+.27f;f.d.bar(ISIK,o+V{cosf(b),sinf(b),0}*l,o+V{cosf(b2),sinf(b2),0}*l,.0035f,R_(d8e0e4),4);}}}
 isik(f,{.1f,2.7f,1.2f},{.7f,.52f,.3f},1.5f);f.kam({.22f-.1f*f.u,1.75f,3.75f-.2f*f.u},{.0f,1.62f,0},50,{0,1.5f,.1f},12);f.ge=5;f.or_={0,1.3f,0};
 const string Y_[]={NOT("@1. YIL"),NOT("@10. YIL"),NOT("@25. YIL"),NOT("@50. YIL"),NOT("@75. YIL"),NOT("@100. YIL"),NOT("$@131 YIL")};const float e[]={0,.08f,.2f,.38f,.58f,.78f,.965f};if(f.t<bs-.25f)f.not_(NOT("saniyede 1 banknot"),.5f,.112f,1.f,f.dan(12,1));else{int i=0;while(i<6&&yas>=e[i+1])i++;f.not_(Y_[i],.5f,.132f,(i==6?1.12f:.95f)+.10f*expf(-(yas-e[i])*22));if(i==6)f.not_(NOT("hiç uyumadan"),.5f,.218f,1.f,1);}}
// ---- 14: Ay yolu
void ay(F&f){stil=KIL;gece(f);gece_=false;f.gun=norm(V{-.9f,.45f,.75f});IS={{1.25f,1.18f,1.05f},{.9f,1.f,1.5f},R_(3a4a90),R_(1a2050),.24f,.10f};GK={R_(050818),R_(0e1638),{},0,0};sisK=0;f.d.aoStrength=.5f;
 for(int i=0;i<620;i++){V p{9*bipolar(i*3),-3+14*rnd(i*3+1),-7};float r=.010f+.028f*pow4(rnd(i+7));f.d.ell(ISIK,p,gray(r),V{255,246,225}*(.55f+.6f*rnd(i+3))*(.8f+.2f*sinf(f.T*3+i)),{},5);}
 V E{-.95f,.85f,0},A{1.12f,4.55f,-.6f};float RE=1.12f,RA=.42f;M dn=ry(-.9f+f.T*.10f)*rx(.35f);
 f.d.grid(GLAZE,150,90,[&](float u,float v){float a=u*tau,b=(v-.5f)*pi;V n{cosf(b)*cosf(a),sinf(b),cosf(b)*sinf(a)};float q=noise(n*1.7f+V{4,1,2})+.5f*noise(n*3.9f+V{1,7,3})+.25f*noise(n*9.f);float k=s(.02f,.07f,q);V c=mix(mix(R_(1c5cc0),R_(2a86d8),s(-.4f,.0f,q)),mix(R_(5aa84a),R_(d8b86a),s(.2f,.5f,q+.2f*noise(n*5.f))),k);c=mix(c,R_(f6faff),s(.80f,.88f,abs(n.y)+.08f*q));V m=dn*n;return Vertex{E+m*(RE*(1+.022f*k)),c,{u,v,0},m};});
 for(int i=0;i<34;i++){float b=1.1f*bipolar(i+60),a=tau*rnd(i+90)+f.T*.05f;for(int j=0;j<5;j++){float a2=a+.10f*j;V n{cosf(b)*cosf(a2),sinf(b)+.02f*sinf(j*2.f),cosf(b)*sinf(a2)};f.d.ell(DUZ,E+norm(n)*(RE*1.055f),V{.11f,.085f,.022f}*(.8f+.5f*rnd(i+j)),R_(ffffff),orient(norm(n)),8);}}
 f.d.grid(MATTE,90,60,[&](float u,float v){float a=u*tau,b=(v-.5f)*pi;V n{cosf(b)*cosf(a),sinf(b),cosf(b)*sinf(a)};float h=0;for(int i=0;i<26;i++){V c=norm(V{bipolar(i*3+400),bipolar(i*3+401),bipolar(i*3+402)});float r=.10f+.26f*sq(rnd(i+30)),d=len(n-c)/r;if(d<1.3f)h+=(d<1?-.045f*(1-d*d*d*d):0)+.022f*bell((d-1)*5);}return Vertex{A+n*(RA*(1+h)),mix(R_(b8b8c0),R_(f0ece0),s(-.03f,.02f,h)+.25f*noise(n*3.f)),{u,v,0}};});
 // banknot şeridi: Dünya → Ay → geri (%72)
 V e0=E+norm(V{.25f,1,.55f})*RE,a0=A+norm(V{-.8f,-.35f,.5f})*RA,a1=A+norm(V{.6f,-.7f,.4f})*RA,e1=E+norm(V{1,.35f,.5f})*RE;auto yol=[&](float q){return q<1?bez(e0,e0+V{-.55f,1.7f,.7f},a0+V{-1.5f,-.1f,.5f},a0,q):q<1.12f?bez(a0,A+V{-.5f,.55f,.35f},A+V{.62f,.42f,.3f},a1,(q-1)/.12f):bez(a1,a1+V{.55f,-1.0f,.5f},e1+V{1.0f,1.0f,.5f},e1,(q-1.12f)/1.0f);};
 float b0=f.kt(15,0),v1=f.kt(16,1),v2=f.kt(16,6)+.15f;float q=f.T<v1?1.0f*powf(sat((f.T-b0+.75f)/(v1-b0+.75f)),1.25f):1+.84f*smooth((f.T-v1)/(v2-v1));   // 1.12+.72=1.84
 int n=300;for(int i=0;i<n;i++){float w=2.12f*(i+.5f)/n,w2=w+.004f;if(w>q){if(w>1.12f&&q>=1.05f&&i%4<2){V p=yol(w);f.d.ell(ISIK,p,gray(.012f),R_(6a7ab8),{},6);}continue;}V p=yol(w),t=norm(yol(w2)-p),y=norm(cross(t,V{.2f,.1f,1}));V z=cross(t,y);float L=len(yol(w+2.12f/n)-p)*.46f;M m{t,y,z};f.d.box(MATTE,p,{L,.062f,.006f},i%2?MOR*1.15f:MORA,m);f.d.box(MATTE,p+z*.004f,{L*.25f,.030f,.006f},MORK,m);}
 {V p=yol(min(q,2.1f));f.d.ell(ISIK,p,gray(.05f),{330,290,170},{},10);isik(f,p+V{0,0,.2f},{.9f,.7f,.3f},.5f);}
 float u=smooth(f.u);f.kam({.35f-.3f*u,2.6f+.25f*u,9.6f-.5f*u},{.06f,2.72f,0},47,{0,2.5f,0},4,.02f);f.ge=7;f.or_={0,2.4f,0};
 if(f.T<v1){f.not_(NOT("$@660.800 KM"),.5f,.130f,1.02f*f.dan(15,0,-.05f,.25f));f.not_(NOT("uç uca banknot"),.5f,.212f,1.f,f.dan(15,3));}else{f.not_(NOT("@AY'A VARDI"),.5f,.120f,.92f*f.dan(16,0,-.05f,.25f),1-f.dan(16,2,-.1f,.15f));if(!f.once(16,2))f.not_(NOT("$@DÖNÜŞTE"),.5f,.120f,.92f*f.dan(16,2,-.05f,.25f));if(!f.once(16,5))f.not_(NOT("yolun %72'si de tamam"),.5f,.200f,1.05f,f.dan(16,5));}}
// ---- 19: altı tır altın
void alti(F&f){stil=KIL;aksam(f);f.gun=norm(V{-.5f,.6f,.9f});IS={{1.35f,1.02f,.70f},{1.3f,.8f,.5f},R_(9aa0dc),R_(d89a78),.46f,.17f};GK={R_(3a5ab8),R_(ffc890),R_(ffe0b8),.7f,0};sisB=30;sisK=.5f;yer(f,R_(8a8494),YOL,70);
 for(int i=0;i<18;i++){float x=-17+2*i,h=1.6f+2.4f*rnd(i+3);f.W.rkutu(SIVA,{x,h,-15},{.95f,h,.8f},.03f,mix(R_(8a6aa8),R_(d08a90),rnd(i)));for(int j=0;j<int(h*2);j++)for(int q:{-1,1})f.d.box(ISIK,{x+q*.4f,.7f+.9f*j,-14.18f},{.16f,.24f,.01f},rnd(i*9+j*2+q)>.4f?V{300,220,120}:V(R_(5a4a80)));}
 for(int i=0;i<6;i++){float g=sek((f.t-.10f-.13f*i)/.45f);if(f.t<.02f+.13f*i)continue;float x=(i%2?1.18f:-1.18f)*1.0f,z=1.3f-2.9f*(i/2);G k{f.d,{x*(1),0,z-5*(1-min(1.f,g))},ry(-pi/2+.0f),.92f};tir(f,k,TR[(i*5+2)%6],0,true,i);}
 isik(f,{0,2.6f,1.5f},{1.f,.72f,.3f},3.f);f.kam({3.9f-.4f*f.u,4.9f,7.4f-.3f*f.u},{.05f,1.15f,-1.5f},52,{0,1,1},7);f.ge=9;f.or_={0,.8f,-1};
 f.not_(NOT("$@6 TIR"),.5f,.140f,1.25f*f.dan(19,2,-.05f,.25f));f.not_(NOT("aynı para, altın olarak"),.5f,.232f,.95f,s(.1f,.3f,f.t));}
// ---- ev
const V EVD[]={R_(fff2d8),R_(f8d09a),R_(f4b8a0),R_(cfe4dc),R_(f6e6b0),R_(e8c8d8)},EVC[]={R_(d8502e),R_(c84028),R_(b84a34),R_(e0683a)};
void evB(const G&g,F&f,int k,float is=0){V d=EVD[k%6];rk(g,SIVA,{0,.95f,0},{1.15f,.95f,.95f},.03f,d);rk(g,MATTE,{0,.08f,0},{1.22f,.08f,1.02f},.03f,R_(b0a090));
 for(int q:{-1,1})g.d.grid(KIREMIT,30,14,[&](float u,float v){float z=mix(1.22f,0.f,v);return Vertex{g.P({-1.4f+2.8f*u,1.82f+.95f*v+.02f*abs(sinf(u*30)),q*z}),EVC[k%4],{u*9,v*4,0}};});for(int q:{-1,1})g.d.grid(SIVA,1,12,[&](float u,float v){float w=.95f*(1-v);return Vertex{g.P({q*1.14f,1.88f+.86f*v,(2*u-1)*w}),d,{}};});
 rk(g,SIVA,{.62f,2.72f,-.25f},{.15f,.32f,.15f},.02f,R_(b8563a));rk(g,WOOD,{0,.62f,.96f},{.24f,.46f,.03f},.02f,R_(2a6a8a));g.egg(METAL,{.15f,.60f,1.0f},gray(.028f),ALT);rk(g,WOOD,{0,.62f,.945f},{.30f,.53f,.025f},.02f,R_(fff8ec));rk(g,MATTE,{0,.07f,1.22f},{.42f,.07f,.22f},.02f,R_(c8b8a8));
 for(int q:{-1,1}){rk(g,WOOD,{q*.70f,1.02f,.95f},{.27f,.33f,.03f},.02f,R_(fff8ec));V c=is>0?V{330,240,120}:V(R_(7ab4d8));g.d.box(is>0?ISIK:GLAZE,g.P({q*.70f,1.02f,.975f}),V{.22f,.28f,.012f}*g.k,c,g.a);rk(g,WOOD,{q*.70f,1.02f,.985f},{.014f,.28f,.012f},.006f,R_(fff8ec));rk(g,WOOD,{q*.70f,1.02f,.985f},{.22f,.014f,.012f},.006f,R_(fff8ec));rk(g,WOOD,{q*.70f,.64f,1.05f},{.30f,.05f,.09f},.02f,R_(a8582e));for(int i=0;i<8;i++)g.egg(YAPRAK,{q*.70f-.24f+.068f*i,.74f+.02f*(i%2),1.06f},gray(.055f),i%2?R_(e83a5a):R_(4a9a4a),{},9);}}
void tekEv(F&f){stil=KIL;gunduz(f);f.gun=norm(V{-.6f,.85f,.8f});sisB=26;sisK=.6f;
 arazi(f,MATTE,R_(7ab84e),{0,0,-6},60,40,[](float x,float z){return s(4,16,-z)*(1.6f+1.4f*sinf(x*.22f+1))+.02f*sinf(x*3)*sinf(z*3);});cim(f,{0,0,1.6f},420,3.6f,R_(5aa040));f.d.grid(MATTE,4,14,[&](float u,float v){return Vertex{{(u-.5f)*.75f+.10f*sinf(v*4),.028f,1.3f+5*v},R_(d8c4a0),{}};});
 float a=sek(f.t/.55f);evB({f.d,{0,.0f,0},ry(-.30f),max(.02f,a)},f,0);agacC(f,{-2.25f,0,-.9f},1.0f,R_(4fa84a),2);agacC(f,{2.5f,0,-1.5f},.85f,R_(8aba3a),5);for(int i=-5;i<=5;i++)if(abs(i)>0)for(int q=0;q<1;q++){f.W.rkutu(WOOD,{i*.44f+(i>0?.12f:-.12f),.26f,2.35f},{.06f,.26f,.03f},.02f,R_(fff8ec));}for(int q:{-1,1})f.W.rkutu(WOOD,{q*1.55f,.30f,2.32f},{1.1f,.03f,.02f},.01f,R_(fff8ec));
 bulutC(f,{-1.8f+.1f*f.t,4.6f,-5},.9f);bulutC(f,{2.2f+.1f*f.t,5.2f,-6},.8f);
 // anahtar
 {float h=sek((f.t-1.1f)/.6f);if(f.t>1.1f){G k{f.d,{1.15f,3.15f,1.25f},rz(-.6f+.12f*sinf(f.T*3)),.95f*h+.01f};k.d.ring(METAL,k.P({0,.30f,0}),k.a,.20f*k.k,.055f*k.k,ALT,30,12);rk(k,METAL,{0,-.22f,0},{.045f,.32f,.035f},.02f,ALT);rk(k,METAL,{.11f,-.48f,0},{.08f,.04f,.03f},.015f,ALT);rk(k,METAL,{.09f,-.33f,0},{.06f,.035f,.03f},.015f,ALT);}}
 f.kam({.7f-.7f*f.u,2.3f,10.4f-.8f*f.u},{.05f,2.05f,0},44,{0,1.2f,.8f},8);f.ge=8;f.or_={0,1.4f,0};
 f.not_(NOT("ortalama bir ev"),.5f,.112f,1.f,f.dan(26,0));f.not_(NOT("$@5,5 MİLYON TL"),.5f,.196f,.92f*f.dan(26,3,-.05f,.25f));}
// mahalle: binlerce ev. yan(i): pencere ışığı 0..1
template<class H>void mah(F&f,int N,float ar,H yan,float gc=0){yer(f,mix(R_(86b456),R_(1c2a44),gc),MATTE,150);
 for(int j=-N;j<=N;j+=3)f.d.box(MATTE,{0,.0f,(j-.5f)*ar},{N*ar*1.05f,.012f,.42f},mix(R_(8a8c98),R_(2a3050),gc));for(int j=-N;j<=N;j+=4)f.d.box(MATTE,{(j-.5f)*ar,.001f,0},{.42f,.012f,N*ar*1.05f},mix(R_(8a8c98),R_(2a3050),gc));
 for(int j=-N;j<=N;j++)for(int i=-N;i<=N;i++){int k=(i+500)*1009+(j+500)*917;V o{(i+.0f)*ar+.12f*bipolar(k),0,j*ar+.10f*bipolar(k+1)};int ei=abs(i)%4,ej=abs(j)%3;(void)ei;(void)ej;
  float w=.40f+.10f*rnd(k+2),h=.36f+.22f*sq(rnd(k+3)),dd=.36f+.06f*rnd(k+4);if(rnd(k+9)<.05f){for(int e=0;e<3;e++)f.d.ell(YAPRAK,o+V{.3f*bipolar(k+e),.30f,.3f*bipolar(k+e+5)},{.24f,.32f,.24f},mix(mix(R_(3a8a40),R_(8aba48),rnd(k+e)),R_(12283a),gc*.8f),{},8);continue;}
  V d=mix(EVD[int(rnd(k+5)*5.99f)],R_(2c3a78),gc*.80f),c=mix(EVC[int(rnd(k+6)*3.99f)]*(.9f+.2f*rnd(k+8)),R_(20285c),gc*.80f);f.d.box(SIVA,o+Y*h,{w,h,dd},d);for(int q:{-1,1})f.d.grid(MATTE,1,1,[&](float u,float v){return Vertex{o+V{(2*u-1)*(w+.06f),2*h+.34f*v-.02f,q*(dd+.07f)*(1-v)},c,{}};});for(int q:{-1,1})f.d.grid(SIVA,1,1,[&](float u,float v){return Vertex{o+V{q*w,2*h+.32f*v,(2*u-1)*dd*(1-v)},d,{}};});
  float y=yan(i,j,k);V pc=mix(gc>.5f?V(R_(1c2450)):V(R_(6a9ab8)),V{360,265,120},y);for(int q:{-1,1})f.d.box(y>.04f?ISIK:GLAZE,o+V{q*w*.48f,h*1.05f,dd+.006f},{w*.24f,h*.36f,.008f},pc);if(gc>.5f&&y>.05f){f.d.box(ISIK,o+V{0,.016f,dd+.30f},{w*.8f,.002f,.20f},V{150,96,40}*y);}}}
void mahalle(F&f){stil=MAKET;gunduz(f);f.gun=norm(V{-.7f,.75f,.4f});sisB=60;sisK=.6f;GK={R_(3aa0dc),R_(e0f0e8),R_(ffffff),.7f,0};odakY=.50f;
 bool iki=!f.once(28,0);float t0=f.kt(27,0)-(f.T-f.t),u=smooth(f.t/f.D);mah(f,26,1.45f,[&](int,int,int){return 0.f;});(void)t0;
 float h=mix(3.2f,17.f,powf(u,.8f)),z=mix(6.5f,21.f,powf(u,.8f));f.kam({mix(1.2f,-2.f,u),h,z},{0,mix(.6f,-1.5f,u),mix(-2.f,-3.f,u)},48,V{1e9f},10);f.ge=30;f.or_={0,0,0};
 if(!iki){f.not_(NOT("$@150.000 EV"),.5f,.135f,1.05f*f.dan(27,1,-.05f,.25f));}else{f.not_(NOT("her evde 3 kişi"),.5f,.112f,1.f,f.dan(28,2));if(!f.once(28,5))f.not_(NOT("$@450.000 KİŞİ"),.5f,.198f,1.f*f.dan(28,5,-.05f,.25f));}}
void aksamS(F&f){stil=KIL;aksam(f);f.gun=norm(V{-.9f,.42f,.5f});IS={{1.45f,.90f,.55f},{1.3f,.7f,.5f},R_(9a8adc),R_(d0807a),.44f,.16f};GK={R_(5a4aa8),R_(ffb46a),R_(ffc0a0),.8f,0,norm(V{-.25f,.10f,-1}),.05f};sisB=40;sisK=.7f;SIS=R_(ffb080);
 mah(f,24,1.45f,[&](int,int,int k){return rnd(k+12)<.25f+.3f*f.u?.75f:0.f;},.18f);float u=f.u;f.kam({-3+3.4f*u,5.2f+.5f*u,15.5f-1.5f*u},{0,1.7f,-4},50,{0,0,2},5);f.ge=26;f.or_={0,0,0};
 f.not_(NOT("bu sayı tanıdık mı?"),.5f,.112f,1.05f,(1-f.dan(30,0,-.1f,.15f))*f.dan(29,2));if(!f.once(30,2))f.not_(NOT("$@455.000 KİŞİ"),.5f,.135f,1.f*f.dan(30,2,-.05f,.25f));f.not_(NOT("bu fonlarda parası olanlar"),.5f,.217f,.98f,f.dan(30,6));}
void kumbara(const G&g,V c=R_(f59ab0)){g.egg(GLAZE,{},{.15f,.12f,.115f},c);g.egg(GLAZE,{.135f,.005f,0},{.045f,.045f,.05f},c*.92f);for(int q:{-1,1}){g.egg(DUZ,{.178f,.008f,q*.018f},{.006f,.012f,.009f},R_(9a3a52),{},8);g.egg(GLAZE,{.105f,.055f,q*.055f},gray(.013f),R_(2a1420),{},8);g.egg(GLAZE,{.055f,.125f,q*.06f},{.022f,.036f,.02f},c*.9f,rz(-.3f),10);for(int e:{-1,1})rk(g,GLAZE,{e*.08f,-.115f,q*.055f},{.024f,.035f,.024f},.012f,c*.92f);}g.d.box(DUZ,g.P({-.01f,.12f,0}),V{.04f,.004f,.007f}*g.k,R_(6a2a3a),g.a);}
void halk(F&f){stil=KIL;aksam(f);f.gun=norm(V{-.6f,.62f,.85f});IS={{1.35f,1.0f,.72f},{1.2f,.7f,.5f},R_(9a90dc),R_(d88a78),.46f,.18f};GK={R_(5a4aa8),R_(ffb46a),R_(ffc0a0),.8f,0};sisB=18;sisK=.55f;SIS=R_(ffb080);yer(f,R_(b89a90),MATTE,50);
 for(int i=0;i<5;i++)evB({f.d,{-6.4f+3.2f*i,0,-5.2f-.5f*(i%2)},ry(.10f*(2-i)),1.05f},f,i+1,1);for(int i=0;i<6;i++)agacC(f,{-6.5f+2.6f*i,0,-3.3f-.4f*(i%2)},.62f,R_(5a9a4a),i);
 const Giyim*L[]={&fon::KASIYER,&fon::ISCI,&fon::USTA,&fon::FIRIN};float X_[]={-.80f,.0f,.80f,-.42f,.42f};for(int i=0;i<4;i++){float x=i<3?-.80f+.80f*i:1.55f,z=i<3?(i==1?.45f:.2f):-.9f;float b=.02f*sinf(f.T*2+i);auto k=kisi(f.d,*L[i],{.y={x,0,z},.ry=-.16f*x,.egik=.04f,.kz=.05f*sinf(f.T*1.3f+i),.sol=V{-.17f,1.14f+b,.44f},.sag=V{.17f,1.14f+b,.44f},.solEl="tut",.sagEl="tut",.kas=.55f,.kiz=0,.gul=-.10f,.by=.0f,.kf=i},f.T);kumbara(k.B.alt({0,1.19f+b,.50f},ry(-.5f),1.05f),i%2?R_(8ac0e8):R_(f59ab0));}
 for(int i=0;i<5;i++){int e=i+4;float x=-2.7f+1.15f*i,z=-1.55f-.35f*(i%2);if(abs(x-1.62f)<.35f)x+=.5f;kisi(f.d,*L[(i*3+1)%4],{.y={x,0,z},.kas=.4f,.gul=0,.kf=e},f.T);}(void)X_;
 f.kam({.3f-.4f*f.u,1.75f,5.9f-.35f*f.u},{.05f,1.74f,0},47,{0,1.4f,.3f},12);f.ge=6;f.or_={0,1.2f,-.5f};f.not_(NOT("BİR ŞEHİR DOLUSU"),.5f,.108f,1.05f,f.dan(31,1));f.not_(NOT("$insanın birikimi"),.5f,.166f,1.3f,f.dan(31,4));}
void geceS(F&f){stil=KIL;gece(f);gece_=false;f.gun=norm(V{.55f,.75f,.45f});IS={{.50f,.60f,1.05f},{.6f,.7f,1.3f},R_(4a5ac0),R_(2a2a6a),.36f,.12f};GK={R_(0a1040),R_(2c3a8a),{},0,0};sisB=46;sisK=.6f;SIS=R_(26327a);
 const int N=20;float od=f.dan(32,4,-.1f,1.5f)*.242f;   // 200/826: evlerin %24'ü yanar, ön soldan yayılır
 float so=f.dan(33,0,0,.5f);mah(f,N,1.45f,[&](int i,int j,int k){float r=rnd(k*7+20);return s(0,.012f,od-r)*(.85f+.15f*sinf(f.T*5+k));},1.f);
 f.kam({.0f+.8f*f.u,20.5f-1.2f*f.u,25.5f-1.0f*f.u},{0,-1.f,.8f},52,V{1e9f},3);f.ge=32;f.or_={0,0,0};
 if(f.T<f.kt(33,0)-.05f){if(f.once(32,4))f.not_(NOT("kasım sonuna kadar"),.5f,.130f,1.1f,f.dan(32,0));else f.not_(NOT("$@200 MİLYAR TL"),.5f,.130f,1.f*f.dan(32,4,-.05f,.25f));f.not_(NOT("yaklaşık, ödendi"),.5f,.212f,1.05f,f.dan(32,7));}else{f.not_(NOT("@GERİ KALANI?"),.5f,.150f,(1.05f+.03f*sinf(f.T*5))*so);f.not_(NOT("yaklaşık 626 milyar TL"),.5f,.236f,1.f,f.dan(33,2));}}
void kur(){FILM["kilo"]={KIL,{{0,0,bos},{10,0,konvoy},{11,0,kuyruk},{12,0,say},{14,0,ay},{17,0,bos},{19,0,alti},{20,0,bos},{25,0,tekEv},{27,0,mahalle},{29,0,aksamS},{31,0,halk},{32,0,geceS}}};}
}
