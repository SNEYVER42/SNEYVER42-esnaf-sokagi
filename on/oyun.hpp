#pragma once
// Duruş çözücü (karakter.js'ten), çekim listesi, kamera ve ışık
#include "stil.hpp"
inline V xform(M m,V o,V p){return o+m*p;}
struct P{V y{};float ry=0;M rot{};float s=1,yur=0,hiz=8.6f;int otur=0;float egik=.03f,don=0,yat=0,zip=0,cok=0,kx=0,ky=0,kz=0;
 optional<V>sol{},sag{},solD{},sagD{};const char*solEl=nullptr,*sagEl=nullptr;V solEk{0,1,0},sagEk{0,1,0};
 float kas=0,kiz=0;float gul=.25f,ag=0,agx=1,bx=0,by=0,goz=.2f;bool kapali=false;bool terlik=false,ciplak=false;int kf=0;optional<V>solN{},sagN{},solF{},sagF{};optional<V>bakD{};};
struct Kn{G B,K,el[2];};
Kn kisi(Stage&d,const Giyim&g,const P&o,float t){
 Poz q;q.var=true;q.s=o.s;q.ga=o.rot*ry(o.ry);q.gc=o.y;float f=t*o.hiz,yu=o.yur;int ot=o.otur;float bob=sinf(t*2.1f+o.kf*9)*.004f;
 V gp{0,yu*abs(sinf(f))*.03f-o.cok-(ot==1?.3f:ot==2?.56f:0)+o.zip,0};M gr=rx(o.egik+bob)*ry(sinf(f)*.07f*yu+o.don)*rz(sinf(f)*.025f*yu+o.yat);
 q.va=q.ga*gr;q.vc=q.gc+q.ga*(gp*o.s);
 float kx=o.kx,ky=o.ky;if(o.bakD){V kp=q.vc+q.va*V{0,1.76f,0}*1.f;kp=q.vc+q.va*(V{0,1.76f,0}*o.s);V u=norm(q.va.inv(*o.bakD-kp));float a=atan2f(u.x,u.z),b=asinf(clamp(u.y,-1.f,1.f));ky=clamp(a,-.85f,.85f);kx=clamp(-b,-.55f,.6f);q.bx=clamp((a-ky)*1.5f+a*.35f,-1.f,1.f);q.by=clamp(b*.8f,-1.f,1.f);}else{q.bx=o.bx;q.by=o.by;}
 M kr=rx(kx+sinf(f*2)*.02f*yu)*ry(ky)*rz(o.kz+sinf(f)*.025f*yu);q.ka=q.va*kr;V kO{0,1.46f,0};q.kc=q.vc+q.va*(kO*o.s);
 for(int i=0;i<2;i++){float S1=i?1:-1,p_=f+i*pi,zz=sinf(p_)*.27f*yu,k=max(0.f,cosf(p_))*.12f*yu;V A,B,C;q.ayV[i]=o.ciplak?0:o.terlik?2:1;
  if(ot==1){A={S1*.115f,.47f,.02f};B={S1*.15f,.49f,.45f};C={S1*.14f,.12f,.47f};q.ayP[i]={S1*.14f,0,.5f};q.ayR[i]={0,S1*.1f,0};}
  else if(ot==2){A={S1*.12f,.2f,.03f};B={S1*.43f,.14f,.3f};C={S1*.05f,.085f,i?.37f:.61f};q.ayP[i]={S1*.02f,.03f,i?.37f:.61f};q.ayR[i]={0,-S1*1.45f,0};if(i)q.ayV[i]=0;}
  else{A={S1*.115f,.74f-o.cok+o.zip,0};C={S1*.115f,.13f+k+o.zip*.75f,zz-.03f};B=mix(A,C,.5f);B.z+=.05f+.1f*yu*max(0.f,cosf(p_))+o.cok*.75f;q.ayP[i]={S1*.115f,k+o.zip*.75f,zz};q.ayR[i]={cosf(p_)*-.2f*yu+o.zip*.9f,S1*.12f,0};}
  q.bac[i][0]=A;q.bac[i][1]=B;q.bac[i][2]=C;}
 q.ot=ot;Kisi ks(d,g,q);M gi{V{gr.x.x,gr.y.x,gr.z.x},V{gr.x.y,gr.y.y,gr.z.y},V{gr.x.z,gr.y.z,gr.z.z}};
 auto ENG=[&](V p){float a=ks.govde(p)-.012f;if(g.etek&&!ot){float r=.262f+.168f*powf(max(0.f,sat((.84f-p.y)/.72f)),.85f);a=min(a,max({(sqrtf(p.x*p.x+sq(p.z/.86f))-r*1.04f)*.88f,p.y-.84f,.1f-p.y}));}else a=min(a,s_elp(p,{0,.8f,.01f},{.26f+g.gobek*.04f,.13f,.21f+g.gobek*.04f}));
  V k=kr.inv(p-kO);if(g.ortulu)a=min({a,s_elp(k,{0,.29f,-.03f},{.33f,.325f,.318f}),s_elp(k,{0,.02f,-.01f},{.225f,.19f,.21f})});else a=min({a,s_elp(k,{0,.3f,-.005f},g.tip==0?V{.24f,.3f,.24f}:V{.298f,.3f,.29f})});return a;};
 for(int i=0;i<2;i++){float S1=i?1:-1;auto&loc=i?o.sag:o.sol;auto&dun=i?o.sagD:o.solD;const char*el=i?o.sagEl:o.solEl;string dd=el?el:"";V e,F{},N{},hin{S1*.7f,-.65f,-.45f};bool Fv=false,Nv=false;V S{S1*.22f,1.262f,-.01f};
  if(dun){e=q.va.inv(*dun-q.vc)/o.s;if(dd=="")dd="tut";hin={S1*.12f,-1,-.4f};if(dd=="tut"){V a=norm(q.va.inv(i?o.sagEk:o.solEk));F=e-S;F.y-=.12f;F=norm(F-a*dot(F,a));N=cross(a,F)*(-S1);Fv=Nv=true;}}
  else if(!loc){float zz=-sinf(f+i*pi)*.24f*yu;e=ot==1?V{S1*.15f,.962f,.4f}:ot==2?V{S1*.3f,.84f,.3f}:V{S1*(.385f+(g.etek?.035f:0)),.7f+abs(zz)*.2f,.05f+zz};if(dd=="")dd="dog";if(ot){F={-S1*.1f,-.1f,.99f};N={0,-.99f,-.1f};Fv=Nv=true;}else hin={S1*.35f,-.2f,-.9f};}
  else{e=*loc;if(e.y>1.68f){if(dd=="")dd="acik";e.x=S1*max(abs(e.x),.40f);F={S1*.12f,1,.02f};N={-S1*.25f,0,1};hin={S1*1,-.25f,-.15f};Fv=Nv=true;}else if(e.y>1.2f&&e.z>.28f){if(dd=="")dd="acik";F={-S1*.35f,.9f,.25f};N={-S1*.95f,-.2f,0};hin={S1*.7f,-.7f,-.2f};Fv=Nv=true;}else if(dd=="")dd="dog";}
  if(auto&a=i?o.sagF:o.solF){F=*a;Fv=true;}if(auto&a=i?o.sagN:o.solN){N=*a;Nv=true;}
  if(!Fv)F=norm(e-S+V{0,0,.12f});if(!Nv)N={-S1,0,.15f};F=norm(F);N=norm(N-F*dot(N,F));V w=e-F*(dd=="tut"?.12f:.075f);if(dd=="tut")w+=N*-.052f;
  V D=w-S;float L=len(D);const float uz=.88f;if(L>uz){w=S+D*(uz/L);L=uz;D=w-S;}float b=max(.315f,L*.5025f);V nk=norm(D);hin=norm(hin-nk*dot(hin,nk));V di=S+D*.5f+hin*sqrtf(max(0.f,b*b-L*L/4));
  float ky_=s(1.15f,1.6f,w.y),on=ky_*s(.1f,.4f,w.z);S.y+=.035f*ky_-.03f*on;S.x-=S1*(.035f*ky_+.045f*on);S.z+=.05f*on;bool sbt=dd=="tut";
  auto it=[&](V p,float r,auto uy){float pen=r-ENG(p);if(pen<=0)return;const float h=.004f;V G1=norm(V{ENG(p+X*h)-ENG(p-X*h),ENG(p+Y*h)-ENG(p-Y*h),ENG(p+Z*h)-ENG(p-Z*h)});uy(G1*min(pen,.05f));};
  for(int n=0;n<16;n++){for(float u:{.1f,.35f,.6f,.9f})it(mix(di,w,u),mix(.076f,.06f,u),[&](V a){di+=a*(sbt?.9f:(1-u)*.8f);if(!sbt)w+=a*(u*.8f);});it(di,.078f,[&](V a){di+=a*.8f;});it(mix(S,di,.75f),.08f,[&](V a){di+=a*.7f;});if(!sbt)for(float u:{.05f,.11f,.17f})it(w+F*(u*1.24f),.034f,[&](V a){w+=a*.7f;});}
  q.kol[i]={S,di,w,cross(F,N)*(-S1),F,N,dd};}
 float kp=frac(t*.29f+o.kf*.37f+.31f),kr_=kp<.045f?sinf(kp/.045f*pi):0;if(o.kapali)kr_=1;q.goz=max(kr_,o.goz);q.kas=o.kas;q.kiz=o.kiz;q.gul=o.gul;q.ag=sat(o.ag);q.agx=o.agx;q.kr=kr_;
 ks.ciz();(void)gi;auto E=[&](int i){auto&c=q.kol[i];return G{d,ks.B.P(c.W),q.va*M{c.X,c.F,c.N},o.s};};return{ks.B,ks.K,{E(0),E(1)}};}
inline float konus(float t){return .10f+.42f*abs(sinf(t*11.f))*(.6f+.4f*sinf(t*4.7f));}
// ---- çekim
struct F;using Cek=function<void(F&)>;struct Cekim{int L,k;Cek f;};
struct F{Stage&d;float t=0,u=0,D=1,T=0;int no=0;G W;vector<pair<float,float>>kel;vector<int>sat;
 float kt(int L,int k)const{return kel[sat[L]+k].first;} // kelimenin başlangıcı
 float dan(int L,int k,float s0=0,float s1=.35f)const{return smooth((T-kt(L,k)-s0)/s1);} // kelimeyle başlayan 0->1
 bool once(int L,int k)const{return T<kt(L,k);}
 float odak_=0;
 void kam(V e,V h,float fov,V hero=V{1e9f},float ap=14,float roll=0){d.cam={e,orient(e-h)*rz(roll),.5f*d.rh/tanf(fov*pi/360)};if(hero.x>1e8f)hero=h;d.focus=d.cam.project(hero).z;d.aperture=(stil==KAGIT||stil==ROMAN||stil==MINYATUR?0:ap)*d.w/1024;d.keep=.35f+.12f*d.focus;float sp=len(e-h)*tanf(fov*pi/360)*2;ge=clamp(sp*1.3f,1.6f,60.f);or_=mix(h,e,.06f);}
 void kamU(V e,V h,float fov,V up={-1,0,0},float ap=14){kam(e,h,fov,h,ap);d.cam.axes=orient(e-h,up);d.focus=d.cam.project(h).z;}
 float ge=6;V or_{};V gun{-.62f,1.05f,.78f};
 void not_(const string&s,float x,float y,float b=1,float a=1,float r=0){string k="n"+s;for(auto&c:k)if(c==' ')c='_';YL.push_back({k,x,y,b,a,r});}
 V ekr(V p){V q=d.cam.project(p);float k=d.cam.focal/q.z;return{.5f+k*q.x/d.rw,.5f-k*q.y/d.rh,q.z};}
};
#define NOT(s) string(s)
inline float ucus(float a,float b,float t){return sat((t-a)/(b-a));}
inline float zipla(float x){return abs(sinf(x*pi));}
inline float sek(float t){return t<=0?0:t>=1?1:1-powf(2,-9*t)*cosf(t*13);} // yaylı 0->1
inline float tit(float t,float h=31){return sinf(t*h)*.6f+sinf(t*h*1.73f+1)*.4f;}
