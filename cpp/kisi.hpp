#pragma once
// Karakterler: iskelet ve mimik değerleri JS filminden (kare/*.txt) gelir, biçim burada çizilir.
#include <string>
#include "motor.hpp"
struct G{ // ölçekli yerel çerçeve
 Stage&d;V c;M a;float k=1;
 V P(V p)const{return c+a*(p*k);}
 V yerel(V p)const{return a.inv(p-c)/k;}
 G alt(V p,M b={},float s=1)const{return{d,P(p),a*b,k*s};}
 void egg(int m,V p,V r,V col,M rot={},int n=26)const{d.ell(m,P(p),r*k,col,a*rot,n);}
 template<class F,class H>void loft(int m,int seg,F yol,H kal,V col,int sides=14)const{d.loft(m,seg,sides,[&](float u){return Vertex{P(yol(u)),col,kal(u)*k};},a.z);}
 template<class F>void tup(int m,int seg,F yol,V col,float r,float e=-1,int sides=9)const{d.tube(m,seg,sides,[&](float u){return P(yol(u));},col,r*k,e<0?-1:e*k,a.z);}
 template<class F>void yama(int m,int nu,int nv,F f,bool wrap=false)const{d.grid(m,nu,nv,[&](float u,float v){Vertex q=f(u,v);return Vertex{P(q.p),q.col,q.uv,a*q.n};},wrap);}
 // yuvarlak köşeli kutu
 void rkutu(int m,V o,V h,float r,V col,M rot={},int n=7)const{
  for(int e=0;e<3;e++){M B=e==0?M{}:e==1?M{Y,Z,X}:M{Z,X,Y};for(int s:{-1,1})yama(m,n,n,[&](float u,float v){
   auto w=[&](float t){t=2*t-1;return copysignf(powf(abs(t),.45f),t);};V q=B*V{w(u),w(v),float(s)}*h,i{clamp(q.x,-h.x+r,h.x-r),clamp(q.y,-h.y+r,h.y-r),clamp(q.z,-h.z+r,h.z-r)},n=norm(q-i);
   return Vertex{o+rot*(i+n*r),col,q,rot*n};});}
 }
 // dönel profil: (yarıçap,y) listesi
 void torna(int m,V o,vector<array<float,2>> p,V col,int n=48,M rot={})const{int L=p.size();yama(m,n,(L-1)*3,[&](float u,float v){float f=v*(L-1);int i=min(L-2,int(f));float t=f-i;float r=mix(p[i][0],p[i+1][0],t),y=mix(p[i][1],p[i+1][1],t);
   float dr=p[i+1][0]-p[i][0],dy=p[i+1][1]-p[i][1];if(t<.17f&&i>0){dr+=p[i][0]-p[i-1][0];dy+=p[i][1]-p[i-1][1];}if(t>.83f&&i<L-2){dr+=p[i+2][0]-p[i+1][0];dy+=p[i+2][1]-p[i+1][1];}
   float s=sinf(tau*u),c=cosf(tau*u);return Vertex{o+rot*V{r*s,y,r*c},col,{u,y,0},rot*norm(V{dy*s,-dr,dy*c})};},true);}
};
inline float hyp(float a,float b,float c){return sqrtf(a*a+b*b+c*c);}
inline float s_elp(V p,V o,V r){p=p-o;float k0=hyp(p.x/r.x,p.y/r.y,p.z/r.z),k1=hyp(p.x/sq(r.x),p.y/sq(r.y),p.z/sq(r.z));return k1<1e-6f?-min({r.x,r.y,r.z}):k0*(k0-1)/k1;}
inline float s_kap(V p,V a,V b,float r0,float r1){V q=p-a,e=b-a;float h=sat(dot(q,e)/len2(e));return len(q-e*h)-mix(r0,r1,h);}
inline float s_bir(float a,float b,float k){float h=max(k-abs(a-b),0.f)/k;return min(a,b)-h*h*k*.25f;}

struct Giyim{int tip;V ten,ust,ust2;int ustM;V alt,alt2;int altM;bool etek;V sac;V ortu,ortu2;int ortuM;bool ortulu,yelek,gozluk,kel,biyik,orgu;int kasket;V yel,kas,ayak;float gobek,burun;};
struct Poz{bool var=false;V gc,vc,kc;M ga,va,ka;float s=1;struct Kol{V S,D,W,X,F,N;string el;}kol[2];V bac[2][3];V ayP[2],ayR[2];float ayV[2];float goz,kas,kiz,gul,ag,agx,bx,by,kr;int ot;bool bacaksiz=false;};
const V KOYU=rgb(0x2a1722),DUDAK=rgb(0xa83a3a),KREM=rgb(0xfff0d4);

struct Kisi{
 Stage&d;const Giyim&g;const Poz&o;G B,K,YR;
 float uvp(V c){d.pal[d.npal]=c;return float(d.npal++);}
 Kisi(Stage&d,const Giyim&g,const Poz&o):d(d),g(g),o(o),B{d,o.vc,o.va,o.s},K{d,o.kc,o.ka,o.s},YR{d,o.gc,o.ga,o.s}{}
 // ---- gövde ----
 float govde(V p)const{V q{abs(p.x),p.y,p.z};float gb=g.gobek;float e=s_elp(q,{0,1.02f,0},{.262f+gb*.03f,.36f,.205f+gb*.03f});
  e=s_bir(e,s_elp(q,{0,.86f,.02f+gb*.03f},{.262f+gb*.05f,.2f,.21f+gb*.05f}),.08f);e=s_bir(e,s_kap(q,{0,1.29f,-.01f},{.175f,1.265f,-.01f},.105f,.092f),.09f);return s_bir(e,s_elp(q,{0,1.37f,-.015f},{.125f,.07f,.115f}),.05f);}
 V yanal(float a,float y,float ek=0)const{V u{sinf(a),0,cosf(a)};float l=0,h=.5f;for(int i=0;i<13;i++){float m=(l+h)*.5f;(govde({u.x*m,y,u.z*m})<ek?l:h)=m;}return{u.x*l,y,u.z*l};}
 // kumaş, önünden geçen kolun altında kalır (omuz başı hariç)
 V kolAc(V p,V n,float pay)const{for(int t=0;t<34;t++){float e=0;for(auto&c:o.kol){V a=c.S;e=max(e,max(.088f+pay-s_kap(p,a,c.D,0,0),.072f+pay-s_kap(p,c.D,c.W,0,0)));}if(e<=0)break;p+=n*(-clamp(e*.6f,.003f,.014f));}return p;}
 void govdeCiz(){
  float p2=uvp(g.ust2),alt=g.etek?.76f:.79f;int m=g.ustM;
  B.yama(m,64,34,[&](float u,float v){float a=(u-.5f)*tau,y=v>.96f?1.432f:mix(alt,1.43f,v/.96f);V p=kolAc(yanal(a,y),{sinf(a),0,cosf(a)},-.012f);if(v>.96f)p=p*V{(1-v)*25,1,(1-v)*25};return Vertex{p,g.ust,{a*.24f,y,p2}};},true);
  if(g.yelek){ // öne açık V yaka; kol çukuru omuzun altında kalır
   float q2=uvp(g.yel*1.28f);auto ac=[&](V p){return p.z>0?s(-.012f,.012f,(p.y-1.2f)*.46f-abs(p.x)*.87f):0.f;};
   B.yama(ORGU,300,150,[&](float u,float v){float a=(u-.5f)*tau,y=mix(.765f,1.405f,v);V p=yanal(a,y,.02f+.006f*s(.05f,.0f,v));float k=ac(p);V n=norm(V{p.x,0,p.z});p+=n*(-.034f*k);p=kolAc(p,n,.012f);return Vertex{p,g.yel,{a*.24f,y,q2}};},true);
   for(int i=0;i<4;i++){float y=1.17f-i*.1f;V p=yanal(0,y,.022f);bool ort=false;for(auto&c:o.kol)ort|=min(s_kap(p,c.S,c.D,.09f,.08f),s_kap(p,c.D,c.W,.08f,.06f))<.03f;if(!ort)B.egg(GLAZE,p,{.018f,.018f,.01f},rgb(0x4a2418));}
   for(int s1:{-1,1})B.loft(DUZ,10,[&](float u){return bez(V{s1*.118f,1.425f,-.02f},V{s1*.125f,1.42f,.09f},V{s1*.03f,1.36f,.168f},u);},[&](float u){return V{.036f,.014f,0}*sqrtf(max(.02f,sinf(pi*(.12f+.86f*u))));},g.ust*1.02f);
  }else if(!g.ortulu){B.d.ring(g.ustM==ORGU?ORGU:DUZ,B.P({0,1.418f,-.012f}),B.a*rx(pi*.5f+.08f),.112f*B.k,.024f*B.k,g.tip==2?g.ust2:g.ust,34,9);}
  B.tup(SKIN,6,[&](float u){return mix(V{0,1.37f,-.02f},B.yerel(K.P({0,.08f,-.01f})),u);},g.ten*.93f,.083f,.08f,18);
 }
 void kolCiz(int i){
  auto&k=o.kol[i];int s1=i?1:-1;float p2=uvp(g.ust2);V a=mix(k.S,k.D,.62f),b=mix(k.D,k.W,.36f);auto yol=[&](float u){if(u<.36f)return mix(k.S,a,u/.36f);if(u>.64f)return mix(b,k.W,(u-.64f)/.36f);return bez(a,k.D,b,(u-.36f)/.28f);};
  const int L=30,S=18;vector<V>p(L+1);vector<M>e(L+1);vector<float>uz(L+1);float t=0;V n=Z;for(int j=0;j<=L;j++){p[j]=yol(float(j)/L);if(j)t+=len(p[j]-p[j-1]);uz[j]=t;}
  for(int j=0;j<=L;j++){V T=norm(p[min(L,j+1)]-p[max(0,j-1)]);if(abs(dot(T,n))>.97f)n=X;e[j]=orient(T,n);n=e[j].y;}
  B.yama(g.ustM,S,L,[&](float u,float v){int j=v*L+.5f;float w=tau*u,f=float(j)/L,r=mix(.09f,.06f,s(0,1,f))+.011f*bell((f-.86f)/.08f)-.006f*s(.93f,1,f);r+=.0035f*bell((f-.5f)/.13f)*sinf(uz[j]*150);return Vertex{p[j]+e[j]*V{cosf(w)*r,sinf(w)*r,0},g.ust,{(u-.5f)*.42f,uz[j],p2}};},true);
  B.egg(g.ustM==CICEK?CICEK:DUZ,k.S,{.094f,.092f,.09f},g.ust);
  V T=norm(k.W-k.D);d.ring(DUZ,B.P(k.W-T*.004f),B.a*orient(T),.05f*B.k,.0165f*B.k,g.tip==2?g.ust2:g.ust*1.06f,24,8);
  el(B.alt(k.W,M{k.X,k.F,k.N},1.24f),k.el,s1);
 }
 void el(G h,const string&t,int){
  float b1=t=="acik"?.06f:t=="dog"?.32f:t=="tut"?1.05f:.2f,b2=t=="acik"?.09f:t=="dog"?.38f:t=="tut"?1.25f:.22f,ac=t=="acik"?.16f:t=="dog"?.03f:0;bool y=t=="tut";
  V c=g.ten,uc=mix(g.ten,rgb(0xf0704e),.32f);h.egg(SKIN,{0,.05f,-.002f},{.054f,.062f,.03f},c,{},24);h.egg(SKIN,{0,.004f,0},{.036f,.05f,.033f},c,{},20);
  for(int i=0;i<4;i++){float u=i-1.5f,bo=(const float[]){.86f,1,1.04f,.9f}[i],a=0;V p{u*.0262f,.092f-abs(u)*.004f,0};vector<V>P{p-Y*.02f,p};float yy=ac*u;for(auto[l,q]:{pair{.036f,b1},pair{.03f,b2},pair{.02f,b2*.8f}}){a+=q;p+=V{sinf(yy)*l*bo*cosf(a),cosf(a)*l*bo*cosf(yy),sinf(a)*l*bo};P.push_back(p);}
   parmak(h,P,.0165f,c,uc);}
  parmak(h,y?vector<V>{{.02f,.02f,.0f},{.034f,.03f,.006f},{.052f,.066f,.036f},{.03f,.092f,.062f},{.006f,.1f,.072f}}:vector<V>{{.02f,.02f,.0f},{.034f,.03f,.006f},{.062f,.058f,.016f},{.078f,.086f,.022f},{.085f,.104f,.024f}},.0185f,c,uc);
 }
 void parmak(G h,vector<V>P,float r,V c,V uc){int L=P.size();h.d.loft(SKIN,26,12,[&](float u0){float u=u0<.66f?u0/.66f*.93f:.93f+.07f*sinf((u0-.66f)/.34f*pi*.5f);float f=min(u/.93f,1.f)*(L-1);int i=min(L-2,int(f));float t=f-i;V a=P[max(0,i-1)],b=P[i],q=P[i+1],e=P[min(L-1,i+2)];
   V p=(b*2+(q-a)*t+(a*2-b*5+q*4-e)*(t*t)+(b*3-a-q*3+e)*(t*t*t))*.5f;if(u>.93f)p+=norm(P[L-1]-P[L-2])*(r*(u-.93f)/.07f*.9f);float w=r*(u>.93f?sqrtf(max(.0004f,1-sq((u-.93f)/.07f))):1.f)*(1+.05f*sinf(f*pi*2));return Vertex{h.P(p),mix(c,uc,s(.72f,1,u)),gray(w*h.k)};},h.a.z);}
 void bacakCiz(){
  float p2=uvp(g.alt2);bool e=g.etek&&!o.ot;V c=e?rgb(0xf2dcc0):g.alt;int m=e||g.etek?DUZ:g.altM;
  if(!e)B.egg(m,{0,.77f,.01f},{.262f+g.gobek*.03f,.13f,.205f+g.gobek*.05f},c,{},36);
  if(!o.bacaksiz)for(int i:{0,1}){const V*q=o.bac[i];float r0=e?.072f:g.etek?.135f:.122f,r1=e?.06f:g.etek?.118f:.102f,r2=e?.05f:.088f;V a=mix(q[0],q[1],.7f),b=mix(q[1],q[2],.3f);
   YR.loft(m,26,[&](float u){if(u<.38f)return mix(q[0],a,u/.38f);if(u>.62f)return mix(b,q[2],(u-.62f)/.38f);return bez(a,q[1],b,(u-.38f)/.24f);},[&](float u){return gray(u<.5f?mix(r0,r1,u*2):mix(r1,r2,u*2-1));},c,20);
   if(!e){YR.egg(m,q[0],gray(r0),c);YR.egg(DUZ,q[2],gray(r2*.93f),rgb(0xf6e8cf));V T=norm(q[2]-q[1]);d.ring(m,YR.P(q[2]),YR.a*orient(T),(r2-.012f)*YR.k,.02f*YR.k,c*.92f,24,8);}
   if(o.ayV[i]<.5f){V T=norm(q[2]-q[1]);YR.egg(DUZ,q[2]+T*.03f,{.07f,.062f,.075f},rgb(0xf6e8cf));continue;}V r=o.ayR[i];G f=YR.alt(o.ayP[i],rx(r.x)*ry(r.y)*rz(r.z));
   f.tup(DUZ,6,[&](float u){return V{0,.05f+.11f*u,-.03f};},rgb(0xf6e8cf),.056f,.052f,14);f.egg(DUZ,{0,.055f,.06f},{.066f,.052f,.115f},rgb(0xf6e8cf));if(o.ayV[i]>1.5f){f.egg(DUZ,{0,.05f,.135f},{.058f,.045f,.05f},g.ayak);continue;}
   f.egg(MATTE,{0,.066f,.088f},{.088f,.068f,.116f},g.ayak,{},30);f.egg(MATTE,{0,.02f,.035f},{.09f,.024f,.17f},g.ayak*.45f,{},30);f.egg(GLAZE,{0,.128f,.105f},{.03f,.014f,.02f},g.ayak*1.35f);
  }
  if(e){float q2=uvp(g.alt2);B.yama(g.altM,110,26,[&](float u,float v){float a=(u-.5f)*tau,y=mix(.875f,.105f,v),r=mix(.268f,.44f,powf(v,.85f))*(1-.05f*s(.05f,0,v));r*=1+.06f*s(.2f,.9f,v)*sinf(a*11);if(v>.97f)r-=.012f;return Vertex{{r*sinf(a),y,r*.87f*cosf(a)},g.alt,{a*.36f,y,q2}};},true);
  }
 }
 // ---- kafa ----
 float cen=0; // çene açılması
 V kafa(V q)const{ // birim küre -> yüz yüzeyi
  if(g.tip==0){float a=atan2f(q.x,q.z),y=1.05f*q.y,r=powf(max(.00001f,sqrtf(max(0.f,1-q.y*q.y))),.52f);float w=.679f-.103f*y+.081f*bell((y+.64f)/.29f);
   float x=spow(sinf(a),.827f)*r*w,z=spow(cosf(a),.824f)*r*(.652f-.118f*y),puf=.05f+.10f*g.gobek,full=bell((y+.23f)/.371f)*(.058f+puf),cp=bell((abs(sinf(a))-.659f)/.436f)*s(.1f,.65f,cosf(a));
   x+=full*sinf(a)*(.72f+.28f*cp);z+=full*cp+.115f*s(.11f,.89f,cosf(a))*bell((y+.8f)/.242f);y-=cen*1.1f*s(.0f,-.75f,y);return V{x,y,z}*.283f+V{0,.302f,0};}
  float yn=bell((q.y+.27f)*4.2f),ba=(g.tip==2?.13f:.19f)*q.y+.05f*yn;V p{.292f*(1+ba)*q.x,.297f*q.y,.262f*q.z+.036f*q.y*q.y+.016f*yn*max(0.f,q.z)};p.y-=cen*.3f*s(.0f,-.8f,q.y);return p+V{0,.306f,0};}
 V yuzN;V yuzey(float x,float y){V q{0,0,1};for(int i=0;i<26;i++){V p=kafa(q);q.x+=(x-p.x)*2.4f;q.y+=(y-p.y)*2.4f;float l=sqrtf(q.x*q.x+q.y*q.y);if(l>.97f){q.x*=.97f/l;q.y*=.97f/l;}q.z=sqrtf(max(.0001f,1-q.x*q.x-q.y*q.y));}
  V p=kafa(q),t=norm(cross(q,Y)),b=cross(t,q);yuzN=norm(cross(kafa(norm(q+t*.03f))-p,kafa(norm(q+b*.03f))-p));if(yuzN.z<0)yuzN=-yuzN;return p;}
 void goz(V c,float w,float h,float dz,V bak,float kap_,float egim,V kir,float bb){ // cpp-3d-styles ballEye uyarlaması
  G e=K.alt(c,rz(egim));V radii{w,h,dz};M sight=orient(rz(-egim)*bak);auto y=[&](float x,float v){float q=sqrtf(max(0.f,1-x*x));return q*mix(mix((g.tip==0?-.86f:-.74f)+.16f*max(0.f,o.gul),.10f,kap_),mix(.93f,.095f,kap_),v);};auto gl=[&](float x,float b){return V{x,b,sqrtf(max(.00001f,1-x*x-b*b))};};
  if(kap_<.96f)e.yama(EYE,44,28,[&](float u,float v){float x=2*u-1;V n=gl(x,y(x,v)),q=sight.inv(n);q.x/=bb;q.y/=bb*w/h*.98f;return Vertex{radii*n,{u,v,0},q,norm(V{n.x/w,n.y/h,n.z/dz})};});
  V sk=mix(g.ten,g.tip==0?rgb(0xe8794c):rgb(0xe88a68),.35f);
  for(int k:{0,1}){e.yama(SKIN,44,14,[&](float u,float v){float x=2*u-1,b=mix(y(x,k),(k?1:-1)*sqrtf(max(0.f,1-x*x)),v);V n=gl(x,b),p=n*radii*(1.02f+.08f*sinf(pi*v));return Vertex{p,sk*(.95f+.05f*v),p};});
   e.loft(k?INK:SKIN,34,[&](float u){float x=sinf((u-.5f)*pi);return gl(x,y(x,k))*radii*1.03f;},[&](float u){return gray(w*(.012f+(k&&g.tip==1?.062f:.04f)*sinf(pi*u)));},k?kir:sk,8);}
 }
 void yuzCiz(){
  bool ad=g.tip==0,co=g.tip==2;cen=o.ag*.16f;V ten=g.ten,yan=ad?rgb(0xf0764a):rgb(0xf0785e),kirp=ad?KOYU*1.3f:KOYU;
  K.yama(SKIN,110,72,[&](float u,float v){float a=(u-.5f)*tau,b=(v-.5f)*pi;V q{cosf(b)*sinf(a),sinf(b),cosf(b)*cosf(a)};V p=kafa(q);float y=p.y-.302f,al=bell((y+.075f)/.068f)*s(.02f,.12f,abs(p.x))*s(-.02f,.1f,p.z);
    V c=mix(ten,yan,(ad?.7f:.62f)*al);if(ad)c=c*(1-.10f*s(-.05f,-.16f,y)*s(-.05f,.1f,p.z));return Vertex{p,c,p};},true);
  for(int k:{-1,1})if(!g.ortulu){float w=ad?.198f:.283f,y=ad?.302f:.29f;K.egg(SKIN,{k*w,y,-.02f},{ad?.05f:.036f,.068f,.04f},mix(ten,yan,.4f),rz(k*-.19f));K.egg(SKIN,{k*(w+(ad?.022f:.014f)),y+.003f,.008f},{.022f,.038f,.018f},yan*.86f);}
  // gözler
  float ex=ad?.072f:co?.094f:.09f,ey=ad?.372f:.322f,ew=ad?.066f:co?.079f:.074f,eh=ad?.066f:co?.09f:.083f;V gz=yuzey(ex,ey);float ez=gz.z-(ad?.032f:.040f);
  float by=clamp(o.by,-1.f,1.f)*.5f,bx=clamp(o.bx,-1.f,1.f)*.6f;float genis=1+.13f*sat(o.kas),kp=max(o.kr,s(.0f,1.15f,o.goz-.06f));
  for(int k:{-1,1}){V e=yuzey(k*ex,ey);V bak{sinf(bx)*cosf(by)-k*.05f,sinf(by),cosf(bx)*cosf(by)};
   goz({k*ex,ey,ez},ew,eh*genis,.052f,bak,kp,k*(.05f+.35f*o.kiz*-1*.8f),kirp,ad?.52f:.6f);
   if(g.tip==1)for(int j=0;j<3;j++){float a=.42f+.2f*j,q=(1-kp);V p{k*(ex+ew*cosf(a)*1.0f),ey+eh*genis*(sinf(a)*.93f*q+.03f),ez+.03f-.014f*(2-j)};K.loft(INK,8,[&](float u){return p+V{k*(.022f+.004f*j),.016f+.004f*j,-.004f}*u+V{0,.007f,0}*(u*u);},[&](float u){return gray(.0052f*(1-u)+.0006f);},kirp,7);}
   // kaş
   float ky=ey+eh*genis+(ad?.044f:.026f)+.026f*o.kas,kal=ad?.0165f:co?.0115f:.0088f;auto kas=[&](float u){float x=(ad?.027f:.028f)+(ad?.116f:.112f)*u;float y=ky+.017f*sinf(pi*u)-.012f*u*u+(.5f-u)*(.075f*o.kiz)-(ad?.010f*(1-u):0);V p=yuzey(k*x,min(y,ad?.53f:.555f));return p+yuzN*(kal*.55f+.002f);};
   if(!g.ortulu||true)K.loft(HAIR,20,kas,[&](float u){return V{kal*1.25f,kal*.8f,0}*(powf(max(.001f,1-u),.35f)*(.72f+.4f*sinf(pi*u)));},g.kas,12);}
  // burun
  float bn=g.burun;if(ad)K.loft(SKIN,30,[&](float u){V z=yuzey(0,.375f);float f=z.z-.147f;return bez(V{0,.376f,.140f+f},V{0,.318f,.232f+f},V{0,.274f,.276f+f},V{0,.250f,.256f+f},u);},[&](float u){float r=(.026f+.031f*u)*powf(max(.0001f,1-pow4(u)),.41f)*bn;return V{r,r*.78f,0};},mix(ten,yan,.62f),20);
  else{V z=yuzey(0,.262f);K.egg(SKIN,z+V{0,0,.012f},V{.033f,.027f,.034f}*bn,mix(ten,yan,.58f),{},24);if(g.tip==1)K.loft(SKIN,10,[&](float u){return bez(V{0,.33f,z.z-.03f},V{0,.30f,z.z+.004f},V{0,.27f,z.z+.02f},u);},[&](float u){return gray(.012f+.012f*u);},mix(ten,yan,.25f),12);}
  agiz(ad,ten);
  if(g.biyik)for(int k:{-1,1}){float ka=.018f*max(0.f,o.gul)-.02f*max(0.f,-o.gul)+.012f*o.ag;K.loft(HAIR,34,[&](float u){V z=yuzey(0,.235f);float f=z.z-.15f;return bez(V{-.006f*k,.236f,.196f+f},V{k*.078f,.262f,.214f+f},V{k*.142f,.166f+ka,.178f+f},V{k*.205f,.236f+ka*1.6f,.10f+f},u);},[&](float u){return V{.036f,.023f,0}*powf(max(.0001f,1-u),.55f)*(.74f+.34f*sinf(pi*min(1.f,u*1.6f)));},g.sac*1.03f,16);}
  if(co&&!g.etek)for(int k:{-1,1})for(int i=0;i<4;i++){V p=yuzey(k*(.075f+.03f*bipolar(i+9)+.02f),.232f+.018f*bipolar(i*7+3));K.egg(SKIN,p,gray(.0046f),rgb(0xc4603c),{},8);}
  if(g.gozluk){V c=rgb(0x35202a);for(int k:{-1,1}){V p{k*(ex+.004f),ey-.002f,gz.z+.028f};d.ring(GLAZE,K.P(p),K.a*ry(k*.16f),.088f*K.k,.0078f*K.k,c,44,10);K.tup(GLAZE,10,[&](float u){return bez(p+V{k*.084f,.02f,-.014f},V{k*.215f,ey+.03f,.12f},V{k*.21f,ey-.01f,-.03f},u);},c,.0085f);}K.tup(GLAZE,8,[&](float u){return V{.016f*(2*u-1)*1.0f,ey+.022f+.01f*sinf(pi*u),gz.z+.034f};},c,.0085f);}
 }
 void agiz(bool ad,V ten){
  float y0=(ad?.158f:.182f)-.02f*o.ag,w=((ad?.056f:.052f)+.024f*o.gul*(o.gul>0)-.012f*o.ag)*(.5f+.5f*o.agx),kos=.030f*o.gul,h=.006f+o.ag*.088f;auto P=[&](float x,float y,float n){V p=yuzey(x,y);return p+yuzN*n;};
  auto ust=[&](float t){return y0+kos*t*t+(o.ag>.06f?.006f:0)*(1-t*t);};auto altY=[&](float t){return ust(t)-h*powf(max(0.f,1-t*t),.62f);};
  if(o.ag>.06f){K.yama(AGIZ,34,18,[&](float u,float v){float t=2*u-1,x=w*t,y=mix(altY(t),ust(t),v);V c=rgb(0x4a0d1c);if(v>.7f-.1f*o.ag&&o.ag>.14f)c=rgb(0xfff6e4);else if(v<.36f)c=mix(rgb(0xe8605c),rgb(0xb83a46),s(.05f,.36f,v));V p=P(x,y,.004f);return Vertex{p,c,{t,v,0}};});
   for(int k:{0,1})K.loft(SKIN,26,[&](float u){float t=sinf((u-.5f)*pi);return P(w*t,k?ust(t):altY(t),.004f);},[&](float u){return gray((ad?.0085f:.0095f)*(.55f+.45f*sinf(pi*u)));},mix(ten,DUDAK,g.tip==1?.72f:.42f),9);
  }else{K.loft(INK,26,[&](float u){float t=2*u-1;return P(w*t,ust(t)-.004f*(1-t*t),.003f);},[&](float u){return gray(.0052f*powf(max(.001f,sinf(pi*u)),.4f)+.0006f);},rgb(0x6a1f28),8);
   if(!ad)K.loft(SKIN,18,[&](float u){float t=2*u-1;return P(w*.62f*t,ust(t*.5f)-.017f,.001f);},[&](float u){return V{.011f,.009f,0}*sqrtf(max(.001f,sinf(pi*u)));},mix(ten,DUDAK,g.tip==1?.65f:.32f),10);}
 }
 // yüz açıklığı olan başlık: örtü ya da saç
 template<class F>void baslik(int m,V o_,V r,F ac,V col,float dud,V uvs,float p2,int nu=96,int nv=44,float dalga=0){
  K.yama(m,nu,nv,[&](float u,float v){float a=u*tau,t0=ac(a),t=mix(t0,pi,v);V q{sinf(t)*sinf(a),sinf(t)*cosf(a),cosf(t)};float l=1+dud*bell(v/.045f)+dalga*sinf(a*23+t*3)*s(0,.2f,v)*s(.85f,.35f,v);V w=q*r;return Vertex{o_+q*r*l,col,V{atan2f(w.x,w.z)*.31f,w.y*1.05f+.12f*bell(w.x/.1f)*0,p2}};},true);}
 void sacCiz(){
  V c=g.sac;
  if(g.ortulu){float p2=uvp(g.ortu2);auto ac=[](float a){float cs=cosf(a),sn=sinf(a);return 1/sqrtf(sq(sn/.735f)+sq(cs/(cs>0?.80f:.93f)));};
   baslik(g.ortuM,{0,.312f,-.018f},{.338f,.342f,.325f},ac,g.ortu,.05f,{.21f,.24f,0},p2,110,46);
   K.loft(g.ortuM==CICEK?DUZ:g.ortuM,60,[&](float u){float a=tau*u,t=ac(a);return V{0,.312f,-.018f}+V{sinf(t)*sinf(a)*.342f,sinf(t)*cosf(a)*.346f,cosf(t)*.329f};},[&](float){return gray(.0125f);},g.ortu,9);
   // omuza inen etek + düğüm
   K.yama(g.ortuM,90,20,[&](float u,float v){float a=(u-.5f)*tau;float y=mix(.17f,-.135f,v),w=mix(.262f,.215f,s(0,.55f,v))+.025f*s(.5f,1,v)+.011f*s(.1f,.8f,v)*sinf(a*9+v*3);return Vertex{{w*sinf(a),y-.03f*s(.3f,1,v)*cosf(a),w*(cosf(a)>0?.86f:.92f)*cosf(a)-.012f},g.ortu,{a*.24f,y,p2}};},true);
   V n{0,-.052f,.2f};K.egg(DUZ,n,{.034f,.03f,.028f},g.ortu*.97f);for(int k:{-1,1})K.loft(DUZ,14,[&](float u){return n+bez(V{k*.012f,-.008f,.004f},V{k*.03f,-.05f,.03f},V{k*.058f,-.108f,.02f},u);},[&](float u){return V{.017f+.018f*u,.012f,0}*sqrtf(max(.01f,1-pow8(u)));},g.ortu*.97f,12);
   return;}
  if(g.kel){ // yanlarda ve ensede saç
   for(int i=0;i<11;i++){float a=mix(1.28f,tau-1.28f,i/10.f);V q=kafa(norm(V{sinf(a)*.97f,.16f,cosf(a)*.97f}));K.egg(HAIR,q+V{0,.028f,-.004f},{.062f,.098f,.058f},c*(1+.05f*(i%2)),ry(a)*rx(-.18f),22);}
   for(int k:{-1,1})for(int j=0;j<4;j++)K.loft(HAIR,14,[&](float u){return bez(V{k*(.178f+.006f*j),.44f-.034f*j,.052f-.03f*j},V{k*(.232f+.006f*j),.462f-.045f*j,.01f-.03f*j},V{k*(.252f+.008f*j),.43f-.05f*j,-.055f-.02f*j},u);},[&](float u){return V{.031f,.036f,0}*powf(max(.0001f,1-u),.55f);},c*(1+.07f*j),12);
  }else if(!g.kasket){
   bool kd=g.etek;auto ac=[&](float a){float cs=cosf(a);return kd?mix(1.62f,.66f,s(-.35f,.75f,cs)):mix(1.95f,.62f,s(-.15f,.62f,cs));};
   if(g.tip==0){baslik(HAIR,{0,.332f,-.018f},{.232f,.30f,.222f},ac,c,.03f,{1,1,0},0,90,34,.012f);for(int i=0;i<6;i++)K.loft(HAIR,16,[&](float u){float x=-.12f+.05f*i;return bez(V{x,.53f,.13f},V{x+.05f,.63f,.09f},V{x+.11f,.585f,-.06f},u);},[&](float u){return V{.042f,.03f,0}*powf(max(.0001f,sinf(pi*(.12f+.88f*u))),.5f);},c*(1+.07f*(i%3)),12);}
   else{baslik(HAIR,{0,.315f,-.026f},{.328f,.324f,.300f},ac,c,.03f,{1,1,0},0,110,40,.012f);
    if(!kd)for(int i=0;i<15;i++){float a=i*2.399f,r=.05f+.17f*sqrtf(i/15.f);V p{r*sinf(a),.6f-r*r*1.7f,.03f+r*cosf(a)*.9f};float y=a*.6f+.6f;K.loft(HAIR,12,[&](float u){return p+bez(V{},V{sinf(y)*.04f,.052f,cosf(y)*.04f},V{sinf(y)*.10f,.036f,cosf(y)*.10f},u);},[&](float u){return V{.046f,.036f,0}*powf(max(.0001f,1-u),.5f);},c*(1+.12f*rnd(i+4)),12);}
    for(int i=0;i<(kd?7:6);i++){float t=i/(kd?6.f:5.f)*2-1;V a{t*.10f,.585f-.03f*t*t,.13f},b{t*.21f,.55f-.045f*t*t,.262f-.05f*t*t},e{t*(kd?.235f:.19f)+(kd?0:.03f),(kd?.462f:.468f)-.03f*t*t-(kd?0:.014f*(i%2)),.262f-.085f*t*t};K.loft(HAIR,14,[&](float u){return bez(a,b,e,u);},[&](float u){return V{.041f,.024f,0}*powf(max(.0001f,1-u),kd?.32f:.5f);},c*(1+.1f*rnd(i+31)),12);}}
   if(g.orgu)for(int k:{-1,1}){for(int j=0;j<6;j++)for(int q:{-1,1})K.egg(HAIR,{k*(.302f+j*.008f)+q*.017f,.2f-j*.058f-(q>0?.012f:0),-.02f+j*.013f},{.036f-j*.002f,.046f,.036f-j*.002f},c*(1+.09f*(q>0)),rz(-q*.5f),16);V u{k*.348f,-.165f,.058f};d.ring(DUZ,K.P(u+V{0,.02f,0}),K.a*rx(pi*.5f),.021f*K.k,.013f*K.k,rgb(0xe8402f),20,8);K.egg(HAIR,u-V{0,.025f,0},{.027f,.044f,.027f},c);}
  }
  if(g.kasket){auto ac=[](float a){return mix(1.75f,1.15f,s(-.2f,.6f,cosf(a)));};baslik(HAIR,{0,.325f,-.02f},{.228f,.27f,.218f},ac,c,0,{1,1,0},0,70,24,.012f);if(g.kasket>1)return;V k=g.yel;
   K.yama(ORGU,72,22,[&](float u,float v){float a=u*tau,b=v*pi*.5f;V p{.262f*sinf(a)*powf(max(0.f,cosf(b)),.6f),.455f+(g.tip==0?.165f:.125f)*sinf(b),.268f*cosf(a)*powf(max(0.f,cosf(b)),.6f)-.01f};p.y+=.03f*cosf(a)*cosf(b)*-.4f;p.z+=.03f*sinf(b);return Vertex{p,k,{a*.2f,b*.2f,uvp0(k)}};},true);
   K.loft(DUZ,22,[&](float u){float t=2*u-1;return V{.17f*t,.452f-.018f*t*t,.262f-.10f*t*t};},[&](float u){return V{.014f,.075f,0}*powf(max(.001f,sinf(pi*u)),.4f);},k*.9f,14);K.egg(DUZ,{0,g.tip==0?.622f:.585f,.02f},gray(.02f),k);}
 }
 float up0=-1;float uvp0(V k){if(up0<0)up0=uvp(k*.8f);return up0;}
 void ciz(){bacakCiz();govdeCiz();for(int i:{0,1})kolCiz(i);yuzCiz();sacCiz();}
};
