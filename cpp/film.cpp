// Mahallede İlk Televizyon — C++ sürümü. Kullanım: film <kare klasörü> <en> <boy> <ilk> <adet> > rgb24
#include "mekan.hpp"
#include "mercek.hpp"
#include <fstream>
#include <sstream>
#include <iostream>
#include <map>
#include <set>
using D=vector<V>;
bool delik(float u,float v){ // true: iplik var
 float a=abs(u-.5f)*2,b=abs(v-.5f)*2,k=max(a,b);
 if(k>.90f){float q=(a>b?v:u)*22,f=frac(q)-.5f,e=(k-.90f)/.10f;float r=sqrtf(f*f+sq(e-.15f)*.35f);return (e<.26f)||(r<.5f&&r>.30f)||r<.13f;}
 if(k>.84f)return true;
 float x=u*5,y=v*5;int i=floorf(x),j=floorf(y);x=frac(x)-.5f;y=frac(y)-.5f;float r=sqrtf(x*x+y*y),t=atan2f(y,x);
 if((i+j)%2==0){float p=.40f*(.62f+.38f*abs(cosf(t*4)));if(r<p&&r>.055f)return !(r>p-.12f&&r<p-.05f);if(r<=.055f)return r<.03f;return r>.43f&&r<.475f?true:(abs(frac(x*7+.5f)-.5f)<.10f||abs(frac(y*7+.5f)-.5f)<.10f);}
 return abs(frac(x*9)-.5f)<.17f||abs(frac(y*9)-.5f)<.17f||r<.10f;}
const Giyim KIS[12]={ // tip ten ust ust2 ustM alt alt2 altM etek sac ortu ortu2 ortuM ortulu yelek gozluk kel biyik orgu kasket yel kas ayak gobek burun
 {0,rgb(0xf9a266),rgb(0xfff3dc),rgb(0x8fb4cf),CIZGI,rgb(0x7a4a34),{},DUZ,0,rgb(0x5b4a50),{},{},DUZ,0,1,1,1,1,0,0,rgb(0x2e8c54),rgb(0x4a3a40),rgb(0xc96a2e),.38f,1},
 {1,rgb(0xffb27c),rgb(0xc8478c),rgb(0xe06aa6),ORGU,rgb(0x2b6f9e),rgb(0xffe2a8),CICEK,1,rgb(0x4a2418),rgb(0xfff2d8),rgb(0xf0502f),CICEK,1,0,0,0,0,0,0,{},rgb(0x4a2018),rgb(0xe0345a),.2f,.95f},
 {1,rgb(0xffb27c),rgb(0xf7b52c),rgb(0xffd062),ORGU,rgb(0xa8283c),rgb(0xffc0a0),DUZ,1,rgb(0x7a3a1c),{},{},DUZ,0,0,0,0,0,1,0,{},rgb(0x5a2a16),rgb(0x1f9a90),.08f,.85f},
 {2,rgb(0xffac74),rgb(0xea3f34),rgb(0xfff3dc),YATAY,rgb(0x2a62a4),{},DUZ,0,rgb(0x6a3118),{},{},DUZ,0,0,0,0,0,0,0,{},rgb(0x54260f),rgb(0x2c86c8),.25f,.9f},
 {0,rgb(0xf0935a),rgb(0xe6f0f5),rgb(0x4a86b8),CIZGI,rgb(0x50505f),{},DUZ,0,rgb(0x3a1c18),{},{},DUZ,0,0,0,0,1,0,1,rgb(0xb07a40),rgb(0x33160f),rgb(0x9a5a30),.35f,1.05f},
 {1,rgb(0xffb27c),rgb(0x239a80),rgb(0x4ab89c),ORGU,rgb(0x8a3a86),rgb(0xffcf70),CICEK,1,rgb(0x5a2a20),rgb(0xf4f6f4),rgb(0x2b7fd0),CICEK,1,0,0,0,0,0,0,{},rgb(0x4a2018),rgb(0x2f5f9a),.3f,1},
 {0,rgb(0xf49b60),rgb(0xf0a04c),rgb(0xd98434),DUZ,rgb(0x3d5678),{},DUZ,0,rgb(0x2e1a1e),{},{},DUZ,0,1,0,0,1,0,0,rgb(0xb02f3a),rgb(0x2e1a1e),rgb(0x8a4a28),.3f,1.12f},
 {2,rgb(0xffac74),rgb(0x2f93d0),rgb(0xfff3dc),YATAY,rgb(0x8a5a30),{},DUZ,0,rgb(0x33201e),{},{},DUZ,0,0,0,0,0,0,0,{},rgb(0x2a1614),rgb(0xd8483a),.2f,.9f},
 {1,rgb(0xffb27c),rgb(0xe8683a),rgb(0xf28a5a),ORGU,rgb(0x2f7a4a),{},DUZ,1,rgb(0x4a2418),rgb(0xffdf9c),rgb(0xf0a030),DUZ,1,0,0,0,0,0,0,{},rgb(0x4a2018),rgb(0x7a3a86),.3f,1},
 {0,rgb(0xf7a878),rgb(0xfff0d8),rgb(0xd87a44),CIZGI,rgb(0x6a5a52),{},DUZ,0,rgb(0xd8d2cc),{},{},DUZ,0,0,0,1,1,0,0,{},rgb(0xc4bcb6),rgb(0x6a4a8a),.45f,1.12f},
 {2,rgb(0xffb27c),rgb(0x58b04c),rgb(0x86d070),ORGU,rgb(0xd8486a),{},DUZ,1,rgb(0xa04a1c),{},{},DUZ,0,0,0,0,0,1,0,{},rgb(0x7a3414),rgb(0xf0a030),.1f,.85f},
 {0,rgb(0xe88c54),rgb(0x5a74b8),rgb(0x7a94d8),DUZ,rgb(0x6a4030),{},DUZ,0,rgb(0x40241e),{},{},DUZ,0,0,0,0,0,0,1,rgb(0x33486a),rgb(0x33160f),rgb(0x3a3a4a),.3f,1.05f}};
struct Kare{map<string,pair<M,V>>m;map<string,float>olc;set<string>v;string mod;float t,kis,fov,f[10];int tve;Poz p[12];vector<float>dn;vector<V>kablo;struct A{M a;V o;float k;V c;};vector<A>ay;float tvi=0,evi=0;V tvp,evp;
 bool oku(const string&yol){ifstream f_(yol);if(!f_)return false;string L;while(getline(f_,L)){istringstream s(L);string k;s>>k;auto rv=[&]{V a;s>>a.x>>a.y>>a.z;return a;};
  if(k=="T")s>>t>>mod>>kis>>tve;else if(k=="F"){s>>fov;for(int i=0;i<10;i++)s>>f[i];}else if(k=="M"){string a;s>>a;M q;q.x=rv();q.y=rv();q.z=rv();V o=rv();float l=len(q.x);olc[a]=l;m[a]={M{norm(q.x),norm(q.y),norm(q.z)},o};}
  else if(k=="V"){string a;s>>a;v.insert(a);}else if(k=="P"){string a;s>>a;V q=rv();float i;s>>i;if(a=="tv"){tvi=i;tvp=q;}else{evi=i;evp=q;}}
  else if(k=="K"){int n;s>>n;Poz&q=p[n];q.var=true;for(auto&c:q.kol){c.S=rv();c.D=rv();c.W=rv();c.X=rv();c.F=rv();c.N=rv();s>>c.el;}for(auto&b:q.bac)for(auto&c:b)c=rv();for(int i=0;i<2;i++){q.ayP[i]=rv();q.ayR[i]=rv();s>>q.ayV[i];}float o;s>>q.goz>>q.kas>>q.kiz>>q.gul>>q.ag>>q.agx>>q.bx>>q.by>>q.kr>>o;q.ot=o;}
  else if(k=="D"){float a;while(s>>a)dn.push_back(a);}else if(k=="L"){int n;s>>n;for(int i=0;i<n;i++)kablo.push_back(rv());}
  else if(k=="A"){int n;s>>n;for(int i=0;i<n;i++){M q;q.x=rv();q.y=rv();q.z=rv();V o=rv();int c;s>>c;ay.push_back({M{norm(q.x),norm(q.y),norm(q.z)},o,len(q.x),rgb(c)});}}}
  for(int i=0;i<12;i++)if(p[i].var){auto n=to_string(i);p[i].ga=m["g"+n].first;p[i].gc=m["g"+n].second;p[i].s=olc["g"+n];p[i].va=m["v"+n].first;p[i].vc=m["v"+n].second;p[i].ka=m["k"+n].first;p[i].kc=m["k"+n].second;}return true;}
};
string mod_;float zaman=0;
V yildiz(V u){ // gökyüzü: yön -> renk
 float y=u.y,az=atan2f(u.x,-u.z);bool gun=mod_=="gun",ge=mod_=="gece";V c;
 if(gun)c=mix(rgb(0xffe9b8),mix(rgb(0x7fd4e8),rgb(0x1f8fd0),s(.18f,.85f,y)),s(-.02f,.28f,y));else if(ge)c=mix(rgb(0x4a5aa8),mix(rgb(0x24348a),rgb(0x101a52),s(.2f,.8f,y)),s(-.02f,.3f,y));else c=mix(rgb(0xffb35c),mix(rgb(0xf0687a),mix(rgb(0x8a4aa8),rgb(0x36338c),s(.35f,.85f,y)),s(.10f,.42f,y)),s(-.02f,.16f,y));
 // yumuşak kümeler
 float best=0,gol=0;for(int i=0;i<16;i++){float a=(i-8)*.23f+.12f*bipolar(i+71)+zaman*.0035f,b=.13f+.55f*rnd(i*13+5),w=.11f+.10f*rnd(i+17);for(int j=0;j<6;j++){float dx=(az-a-w*(j-2.5f)*.36f)/(w*(.34f-.035f*abs(j-2.5f))),dy=(y-b-.012f*rnd(i*7+j))/(.032f+.022f*rnd(i*5+j)*(1-.2f*abs(j-2.5f)));if(dy<0)dy*=2.4f;float k=1-sqrtf(dx*dx+dy*dy);if(k>0){float e=s(0,.35f,k+.10f*noise2(az*60,y*60));best=max(best,e);gol=max(gol,e*sat(.55f+.6f*dy));}}}
 V bul=gun?mix(rgb(0xb9dcea),rgb(0xffffff),gol):ge?mix(rgb(0x2f4296),rgb(0x7086d8),gol):mix(rgb(0xc85a86),rgb(0xffd0a0),gol);c=mix(c,bul,best*(ge?.62f:.88f));
 if(ge&&best<.3f){float q=190,X1=az*q,Y1=y*q;int i=floorf(X1),j=floorf(Y1);uint32_t k=i*HX+j*HY;if(rnd(k)>.972f&&y>.05f){float dx=frac(X1)-.5f-.3f*bipolar(k+1),dy=frac(Y1)-.5f-.3f*bipolar(k+2),r=.13f+.2f*rnd(k+3);c+=V{250,240,205}*(s(r,r*.3f,sqrtf(dx*dx+dy*dy))*(.65f+.35f*sinf(zaman*3+rnd(k+4)*9)));}}
 return c;}
V Stage::background(float x,float y){V u=norm(cam.axes*V{x-rw*.5f,rh*.5f-y,-cam.focal});return yildiz(u);}
struct Isik{V key,edge,sky,ground;float amb,fill;}IS;
V Stage::material(int m,V p,V n,V eye,V col,V uv,int x,int y,float z){
 if(m==ISIK||m==INK)return col;if(dot(n,eye)<0)n=-n;V refl=reflect(-eye,n);float view=sat(dot(n,eye)),fres=sq(1-view);
 if(m==EKRAN){float u=clamp(uv.x*200-.5f,0.f,198.99f),v=clamp(uv.y*150-.5f,0.f,148.99f);int i=u,j=v;auto q=[&](int a,int b){return float(gri[b*200+a]);};float g=mix(mix(q(i,j),q(i+1,j),u-i),mix(q(i,j+1),q(i+1,j+1),u-i),v-j);float par=.10f*s(.05f,.16f,uv.x-.3f*uv.y+.12f)*s(.36f,.25f,uv.x-.3f*uv.y+.12f);return V{.96f,1.04f,1.1f}*(g*1.12f)+V{230,220,200}*(par+.10f*fres)+V{10,9,14};}
 float sh=shade(p,n),o=ao(x,y,n,z),nl=dot(n,lamp),gloss=.36f,spec=12;V extra{},wrap{};V peach{1,.83f,.62f};
 auto P2=[&]{return pal[int(uv.z+.5f)&63];};
 switch(m){
 case EYE:{float strip=s(.13f,.03f,len2(refl-norm(V{-.55f,.55f,1}*1.f)));V R=cam.axes.inv(refl);strip=s(.034f,.014f,len2(R-norm(V{-.50f,.55f,1})));float orb=s(.010f,.004f,len2(R-norm(V{.45f,-.35f,1})));float r=sqrtf(uv.x*uv.x+uv.y*uv.y);V c;if(uv.z==0&&uv.x==0&&uv.y==0)c=rgb(0xfff6e2);
   float mask=s(1.f,.94f,r)*s(-.05f,.4f,uv.z);V ir=mix(rgb(0x6a2c14),rgb(0xe09038),s(.55f,-.75f,uv.y));ir=ir*(.95f+.08f*sinf(atan2f(uv.y,uv.x)*31))*(1-.55f*s(.8f,1,r));ir=mix(ir,rgb(0x180c14),s(.62f,.54f,r));c=mix(mix(rgb(0xfffbf0),rgb(0xf0b096),.5f*pow4(abs(col.x-.5f)*2)),ir,mask);
   float g=1-.34f*s(.6f,1,col.y);return c*(g*(.62f+.26f*sh+.12f*o)*(mod_=="gece"?.86f:1.f))+V{250,246,236}*(strip*.95f+.35f*orb);}
 case AGIZ:return col*(.72f+.28f*o);
 case SKIN:{float por=noise(uv*139);col=col*(1+.014f*por);wrap=V{.26f,.075f,.03f}*sat(.72f-nl)+V{.06f,.07f,.09f}*fres;extra=V{52,17,8}*fres;spec=17;gloss=.42f;break;}
 case HAIR:{float st=sinf(uv.x*170+uv.y*92+uv.z*60+noise(uv*30)*3.2f);col=col*(1+.07f*st);extra=(col*.35f+V{20,10,9})*(.25f+.8f*fres)*s(.2f,.8f,refl.y);spec=15;gloss=.3f;break;}
 case TUY:{float st=sinf((uv.x+uv.y*.5f)*210+noise(uv*40)*3);col=col*(1+.09f*st);extra=V{40,52,120}*(fres*.8f+.25f*s(.1f,.8f,refl.y));spec=20;gloss=.3f;break;}
 case METAL:{float h=refl.y-.16f*refl.z,sn=.15f+.6f*s(-.15f,.68f,h)+.73f*bell((h-.37f)*9)+.62f*bell((h+.64f)*16)+.44f*bell((refl.x+.3f)*12);extra=(col*.78f+sky*.22f)*sn*(.27f+.6f*o)*(mod_=="gece"?.55f:1.f)+peach*(70*fres);spec=150;gloss=.87f;col=col*.45f;break;}
 case GLAZE:extra=sky*(.09f+.16f*fres)*sat(refl.y+.3f);gloss=.92f;spec=110;break;
 case MATTE:col=col*(1+.05f*noise(uv*41)+.03f*noise(p*9));spec=9;gloss=.2f;break;
 case YAPRAK:wrap=V{.10f,.16f,.03f}*sat(.6f-nl);extra=V{26,34,8}*fres;spec=14;gloss=.3f;break;
 case WOOD:{float g=uv.x*7+uv.z*6+uv.y*24+noise(uv*6)*1.7f;col=col*(.97f+.06f*sinf(g)+.085f*noise(uv*V{4,30,40}));spec=16;gloss=.25f;if(n.y>.9f&&abs(p.y)<.14f){float a=p.x*5.2f;int i=floorf(a);float f=frac(a),zz=p.z*.8f+rnd(i*7)*3;col=col*(.86f+.24f*rnd(i*13+int(floorf(zz))*7))*(1-.45f*s(.035f,.0f,min(f,1-f)))*(1-.4f*s(.012f,0,min(frac(zz),1-frac(zz))));extra=sky*(.10f*fres);}break;}
 case KIREMIT:col=col*(1+.10f*noise(uv*17)+.06f*noise(uv*53));spec=8;gloss=.2f;break;
 case SIVA:col=col*(1+.035f*noise(p*6)+.03f*noise(p*31));spec=3;break;
 case TAVAN:col=col*(1+.03f*noise(p*5));break;
 case YOL:{float a=uv.x*2.1f,b=uv.y*2.6f;int j=floorf(b);a+=.5f*(j&1)+.12f*bipolar(j);int i=floorf(a);uint32_t k=i*HX+j*HY;float u=frac(a),v=frac(b),e=min(min(u,1-u)*1.25f,min(v,1-v))+.035f*noise2(uv.x*9,uv.y*9),q=s(.03f,.12f,e);col=mix(rgb(0x94686a),col*(.80f+.36f*rnd(k))*(1+.06f*noise2(uv.x*31,uv.y*31)),q);n=norm(n+V{(u-.5f)*.35f,0,(v-.5f)*.35f}*(q*.8f));spec=22;gloss=.25f;extra=sky*(.10f*fres*q);break;}
 case DUVAR:{float a=uv.x/.29f,f=frac(a);col=mix(col,col*V{.955f,.86f,.72f},s(.02f,.05f,f)*s(.46f,.43f,f));int i=floorf(a);float Y1=uv.y/.30f+.5f*(i&1);float fx=(f-.72f)*.29f,fy=(frac(Y1)-.5f)*.30f,r=sqrtf(fx*fx+fy*fy),t=atan2f(fy,fx);float pt=.026f*(.62f+.38f*abs(cosf(t*2.5f)));col=mix(col,rgb(0xea5a34),s(pt+.003f,pt-.003f,r));col=mix(col,rgb(0xffd85a),s(.0095f,.006f,r));if(fy<-.022f&&fy>-.062f)col=mix(col,rgb(0x4f9a58),s(.004f,.002f,abs(fx-.006f*sinf(fy*90))));for(int k:{-1,1}){float lx=fx-k*.012f,ly=fy+.044f;col=mix(col,rgb(0x4f9a58),s(1,.75f,sqrtf(sq((lx*.8f+ly*k*.6f)/.011f)+sq((-lx*k*.6f+ly*.8f)/.005f))));}col=col*(1+.02f*noise(p*40));break;}
 case HALI:{float X1=(uv.x-.5f)*4.4f,Y1=(uv.y-.5f)*3.1f,k=min(2.2f-abs(X1),1.55f-abs(Y1));V kr=rgb(0xd62f38),al=rgb(0xffc85a),la=rgb(0x1f4f86),be=rgb(0xfff0cf);col=kr;if(k>.07f&&k<.11f)col=al;if(k>.17f&&k<.33f){float q=(abs(X1)/2.2f>abs(Y1)/1.55f?Y1:X1)*5;float h=abs(frac(q)-.5f)*2;col=abs(k-.25f)<.07f*h?be:la;}if(k>.38f&&k<.42f)col=al;if(k>.46f){col=la;float cx=X1/.68f;int i=roundf(cx);if(abs(i)<=2){float q=abs(cx-i)/.44f+abs(Y1)/.82f;if(q<1)col=i&1?al:kr;if(q<.72f)col=be;if(q<.56f)col=i&1?kr:la;if(q<.28f)col=al;}float g=abs(frac(X1/.68f)-.5f)*2+abs(abs(Y1)-.93f)/.11f;if(g<.6f)col=be;}
   col=col*(1+.09f*sinf(uv.x*1500)*0+.10f*noise(p*70)+.05f*sinf(uv.y*900));spec=1;extra=col*(.10f*fres);break;}
 case TAKVIM:{int i=clamp(int(uv.x*420),0,419),j=clamp(int(uv.y*560),0,559);unsigned char*q=&takvim[(j*420+i)*3];col={float(q[0]),float(q[1]),float(q[2])};spec=4;break;}
 case BUHAR:return mix(col,sky,.2f)*.98f;
 case DANTEL:spec=4;extra=V{26,24,20};wrap=V{.12f,.10f,.08f};break;
 case DUZ:case CIZGI:case YATAY:case ORGU:case CICEK:case PERDE:{float dk=cosf(uv.x*900)*cosf(uv.y*900);
   if(m==CIZGI)col=mix(col,P2(),s(.17f,.13f,abs(frac(uv.x/.062f)-.5f)));
   if(m==YATAY)col=mix(col,P2(),s(.0f,.03f,frac(uv.y/.165f+.12f)-.52f));
   if(m==ORGU){float a=uv.x/.021f,b=uv.y/.017f,f=frac(a)-.5f,w=frac(b+abs(f)*1.15f)-.5f;float h=1-sq(w*2)*.8f-sq(abs(f)*2-.5f)*.7f;col=col*(.80f+.26f*h);n=norm(n+cam.axes.x*(f*.18f)+Y*(w*.22f));}
   if(m==CICEK||m==PERDE){float sc=m==PERDE?.13f:.105f,a=uv.x/sc,b=uv.y/sc;int i=floorf(a),j=floorf(b);for(int q=0;q<9;q++){int I=i+q%3-1,J=j+q/3-1;uint32_t k=I*HX+J*HY;if(rnd(k+9)<.18f)continue;float dx=(a-I-.5f-.26f*bipolar(k+1))*sc,dy=(b-J-.5f-.26f*bipolar(k+2))*sc,r=sqrtf(dx*dx+dy*dy),t=atan2f(dy,dx)+rnd(k+3)*6;float R=sc*(.30f+.1f*rnd(k+4)),pt=R*(.62f+.38f*abs(cosf(t*2.5f)));col=mix(col,P2(),s(pt+.002f,pt-.002f,r));col=mix(col,rgb(0xffc83a),s(R*.34f+.0015f,R*.34f-.0015f,r));}}
   if(m==DUZ||m==PERDE)col=col*(1+.03f*dk);col=col*(1+.04f*noise(p*120));extra=col*(.16f*fres);if(m==PERDE)wrap=V{.14f,.11f,.07f};spec=3;break;}
 }
 // ışık toplamı
 float mid=.5f+.5f*n.y;V bounce=mix(IS.ground,IS.sky,mid)*(IS.amb/177.f)+gray(IS.fill*sat(.25f+.75f*view));float shine=pow16(sat(dot(norm(eye+lamp),n)));shine*=mix(1.f,pow8(shine),gloss);float back=sq(sat(dot(n,norm(cam.axes*V{.62f,.75f,-.55f}))));
 V light=(bounce+wrap)*o*o+IS.key*(sh*sat((nl+.18f)/1.18f)*(.38f+.62f*o))+IS.edge*((.07f+.93f*fres)*back*o);
 for(auto&q:nokta){V l=q.p-p;float r2=len2(l),nn=dot(n,l)/sqrtf(r2+1e-6f);light+=q.c*(sat((nn+.25f)/1.25f)*o/(1+r2/sq(q.r)));}
 V c=col*sqrt3(light)+extra*o+peach*(spec*shine*sh*o)+IS.edge*(42*fres*back*o);
 if(mod_!="ic"){V u=norm(p-cam.eye);u.y=max(.02f,u.y*.5f+.03f);u=norm(u);V sis=mod_=="gun"?rgb(0xcfe6dc):mod_=="gece"?rgb(0x42529c):rgb(0xf08a78);c=mix(c,sis,.80f*(1-expf(-max(0.f,z-9)/24)));}
 return c;}
Kare KR;string KL;
void Stage::run(int fi){frame=fi;char b[32];snprintf(b,32,"/%04d",fi);KR=Kare{};if(!KR.oku(KL+b+".txt")){cerr<<"kare yok "<<fi<<"\n";exit(3);}{ifstream f(KL+b+".gri",ios::binary);gri.assign(30000,0);f.read((char*)gri.data(),30000);}
 auto&k=KR;mod_=k.mod;zaman=k.t;verts.clear();faces.clear();nokta.clear();npal=0;Sahne S{*this,k.t,k.mod,k.kis,k.tve,G{*this,{},{},1}};
 auto g=[&](const char*a){auto&q=k.m[a];return G{*this,q.second,q.first,k.olc[a]};};auto var=[&](const char*a){return k.m.count(a)>0;};bool ic=k.mod=="ic";
 // kamera
 auto&cm=k.m["kam"];cam.eye=cm.second;cam.axes=cm.first;cam.focal=.5f*rh/tanf(k.fov*pi/360);V hedef{k.f[0],k.f[1],k.f[2]},e0{k.f[3],k.f[4],k.f[5]},h0{k.f[6],k.f[7],k.f[8]};focus=cam.project(hedef).z;aperture=(ic?26.f:19.f)*w/1024;keep=.55f+.10f*focus;
 float D0=len(e0-h0),sp=D0*tanf(k.f[9]*pi/360)*2;
 if(ic){float s1=clamp(sp*1.5f,3.6f,7.5f);V m=mix(h0,e0,.12f);sun({-.62f,1.05f,.78f},m,s1);float q=mix(.62f,1.f,k.kis);IS={V{1.08f,.90f,.66f}*q,V{1.25f,.66f,.33f}*q,rgb(0xc9b7dc),rgb(0xf0915c),.36f*q,.17f*q};softness=.12f;if(k.v.count("lamba"))nokta.push_back({{.3f,2.6f,.6f},V{1.1f,.72f,.34f}*q,1.3f});if(k.tvi>0)nokta.push_back({k.tvp,V{.42f,.58f,.85f}*(k.tvi*.42f),1.0f});if(e0.x<-1.2f)nokta.push_back({{-1.75f,.75f,-1.0f},V{.9f,.36f,.12f},.6f});}
 else{float s1=clamp(sp*1.35f,4.2f,15.f);V m=mix(h0,e0,.05f);if(k.mod=="gun"){sun({-.72f,.95f,.72f},m,s1);IS={{1.30f,1.10f,.78f},{1.2f,.95f,.6f},rgb(0x8fc4e6),rgb(0xe8a878),.42f,.16f};}else if(k.mod=="gece"){sun({.62f,.95f,.72f},m,s1);IS={{.46f,.56f,.98f},{.62f,.72f,1.3f},rgb(0x5a6cd0),rgb(0x6a4a8a),.34f,.12f};}else{sun({-.95f,.62f,.78f},m,s1);IS={{1.22f,.72f,.44f},{1.3f,.55f,.5f},rgb(0x9a86dc),rgb(0xd87a78),.42f,.15f};}
  softness=.10f;if(k.mod!="gun"){float q=k.mod=="gece"?1.25f:.6f;nokta.push_back({{-1.45f,1.5f,.7f},V{1.1f,.62f,.24f}*q,.8f});nokta.push_back({{.9f,1.6f,.55f},V{1.0f,.58f,.24f}*q,.7f});if(k.evi>10)nokta.push_back({k.evp,{.95f,.70f,.42f},1.1f});}else nokta.clear();}
 sky=IS.sky;aoStrength=1;grain=1.3f;vignette=.42f;bloom=.085f;exposure=1.03f;
 // sahne
 if(ic)S.oda(k.v.count("lamba"),k.v.count("tabure"),k.v.count("tabure"),k.v.count("koltuk"));else S.ev();
 if(var("tv")&&ic){S.televizyon(g("tv"));}if(var("kugu"))S.kuguCiz(g("kugu"));if(var("dn")&&k.dn.size()>=6075)S.dantel(k.dn,g("dn"));if(var("fis")&&k.v.count("kablo"))S.fis(g("fis"),k.kablo);
 if(!ic){if(var("anten")){auto&a=k.m["anten"];auto&c=k.m["kol2"];S.anten(a.first,a.second,c.first,c.second);}if(var("kapak"))S.kapak(g("kapak"));if(var("catal"))S.catal(g("catal"),0);if(var("kasik"))S.catal(g("kasik"),1);if(var("karga"))S.karga(g("karga"),g("kbas"),k.v.count("ucus"));for(size_t i=0;i<k.ay.size();i++){auto&a=k.ay[i];static const V R[]={rgb(0x7a3a22),rgb(0x33304a),rgb(0xd8342f),rgb(0x2b6fc0),rgb(0xf0c070),rgb(0xb8602c),rgb(0x2f8a5a),rgb(0x8a3a7a)};S.ayakkabi(a.o,a.a,a.k,R[int(rnd(i/2*7+3)*8)]);}}
 for(int i=0;i<12;i++)if(k.p[i].var)Kisi(*this,KIS[i],k.p[i]).ciz();
 if(npal>64){cerr<<"palet tasti\n";exit(4);}
 raster<true>();raster<false>();resolve();print();}
int main(int c,char**v){if(c!=6)return 2;KL=v[1];Stage d('t',atoi(v[2]),atoi(v[3]));{string y=KL+"/../cpp/takvim.rgb";ifstream f(y,ios::binary);d.takvim.assign(420*560*3,240);f.read((char*)d.takvim.data(),d.takvim.size());}for(int i=0;i<atoi(v[5]);i++)d.run(atoi(v[4])+i);}
