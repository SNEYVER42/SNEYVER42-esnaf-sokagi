#pragma once
// On görünüm: aynı geometri, on ayrı ışık/boya/çizgi dili
#include "../cpp/mekan.hpp"
#include <map>
#include <cstring>
#include <iostream>
#include <fstream>
#include <optional>
#include <functional>
enum Stil{CGI,NOIR,KAGIT,VINIL,KECE,ROMAN,MINYATUR,KIL,MAKET,TIG};
int stil=CGI;float kilB=1,altY=.765f;float odakY=.52f,zaman=0;bool gece_=false;
struct Isik{V key,edge,sky,ground;float amb,fill;}IS;
struct Gok{V ust,alt,bulut;float bk=.8f,yil=0;V gunes{};float gunR=0;}GK;V SIS;float sisB=9,sisK=0;float karart=0;
#include "mercek.hpp"
bool delik(float,float){return true;}
float lifN(V p){return noise(p*38)*.5f+noise(V{p.x*150,p.y*32,p.z*90})*.5f;}
V gokRenk(V u,float sx,float sy){
 if(stil==MINYATUR){V c=mix(GK.alt,GK.ust,sy);float a=sx*13,b=sy*23;int j=floorf(b);a+=.5f*(j&1);float x=frac(a)-.5f,y=frac(b)-.5f,r=sqrtf(x*x+y*y),t=atan2f(y,x);float pt=.30f*(.6f+.4f*abs(cosf(t*2)));return mix(c,c*V{1.13f,1.1f,1.02f},s(pt+.04f,pt-.04f,r)*(gece_?.8f:1));}
 float y=u.y,az=atan2f(u.x,-u.z);V c=mix(GK.alt,GK.ust,s(-.04f,.62f,y));
 if(GK.gunR>0){float d=len(u-norm(GK.gunes));c=mix(c,V{275,262,225},s(GK.gunR*1.04f,GK.gunR*.97f,d));c+=V{60,48,26}*bell(d/(GK.gunR*2.6f));}
 float best=0,gol=0;if(GK.bk>0)for(int i=0;i<16;i++){float a=(i-8)*.42f+.16f*bipolar(i+71)+zaman*.006f,b=.10f+.62f*rnd(i*13+5),w=.13f+.12f*rnd(i+17);for(int j=0;j<6;j++){float dx=(az-a-w*(j-2.5f)*.36f)/(w*(.34f-.035f*abs(j-2.5f))),dy=(y-b-.012f*rnd(i*7+j))/(.034f+.024f*rnd(i*5+j)*(1-.2f*abs(j-2.5f)));if(dy<0)dy*=2.4f;float k=1-sqrtf(dx*dx+dy*dy);if(k>0){best=max(best,s(0,stil==KAGIT||stil==ROMAN?.05f:.35f,k));gol=max(gol,sat(.55f+.6f*dy));}}}
 c=mix(c,mix(GK.bulut*.82f,GK.bulut,stil==KAGIT||stil==ROMAN?1.f:gol),best*GK.bk);
 if(GK.yil>0&&best<.3f){float X1=az*190,Y1=y*190;int i=floorf(X1),j=floorf(Y1);uint32_t k=i*HX+j*HY;if(rnd(k)>.975f&&y>.03f){float dx=frac(X1)-.5f,dy=frac(Y1)-.5f,r=.15f+.25f*rnd(k+3);c+=V{250,240,205}*(GK.yil*s(r,r*.3f,sqrtf(dx*dx+dy*dy))*(.65f+.35f*sinf(zaman*3+rnd(k+4)*9)));}}
 if(stil==KECE||stil==TIG||stil==KAGIT)c=c*(1+.035f*noise(V{sx*400,sy*700,1})+.03f*noise(V{sx*60,sy*100,4}));
 if(stil==ROMAN){float a=(sx*.8f+sy*1.78f*.6f)*62,b=(sx*.6f-sy*1.78f*.8f)*62;float r=sqrtf(sq(frac(a)-.5f)+sq(frac(b)-.5f));c=mix(c,GK.ust*.93f,s(.02f,-.02f,r-.34f*s(.9f,.1f,sy)));}
 return c;}
V Stage::background(float x,float y){return gokRenk(norm(cam.axes*V{x-rw*.5f,rh*.5f-y,-cam.focal}),x/rw,y/rh);}
V Stage::material(int m,V p,V n,V eye,V col,V uv,int x,int y,float z){
 if(m==ISIK)return stil==NOIR&&!(col.x>2.3f*col.y)?gray(col.y*.8f+col.x*.2f):col;if(m==INK)return col;if(dot(n,eye)<0)n=-n;
 V refl=reflect(-eye,n);float view=sat(dot(n,eye)),fres=sq(1-view);auto P2=[&]{return pal[int(uv.z+.5f)&63];};
 bool goz=m==EYE;float sh=shade(p,n),o=ao(x,y,n,z),nl=dot(n,lamp),gloss=.36f,spec=stil==VINIL?70:stil==CGI?22:12;V extra{},wrap{};
 // ---- desen
 if(goz){V R=cam.axes.inv(refl);float strip=s(.034f,.014f,len2(R-norm(V{-.50f,.55f,1}))),orb=s(.010f,.004f,len2(R-norm(V{.45f,-.35f,1})));float r=sqrtf(uv.x*uv.x+uv.y*uv.y),mask=s(1.f,.94f,r)*s(-.05f,.4f,uv.z);bool duz=stil==KAGIT||stil==MINYATUR||stil==ROMAN||stil==KECE||stil==TIG;
  V ir=duz?rgb(0x2a1a1c):mix(rgb(0x6a2c14),rgb(0xe09038),s(.55f,-.75f,uv.y));if(!duz){ir=ir*(1-.55f*s(.8f,1,r));ir=mix(ir,rgb(0x180c14),s(.62f,.54f,r));}V c=mix(mix(rgb(0xfffbf0),rgb(0xf0b096),duz?0.f:.5f*pow4(abs(col.x-.5f)*2)),ir,mask);if(stil==NOIR)c=gray(c.y);float g=1-.30f*s(.6f,1,col.y);
  float is=duz?.96f:(.62f+.26f*sh+.12f*o);return c*(g*is*(gece_?.86f:1.f))+V{250,246,236}*(strip*.95f+(duz?0:.35f)*orb);}
 if(m==AGIZ)return col*(.72f+.28f*o);if(m==BUHAR)return mix(col,IS.sky,.2f);
 switch(m){
 case CIZGI:col=mix(col,P2(),s(.17f,.13f,abs(frac(uv.x/.062f)-.5f)));break;
 case YATAY:col=mix(col,P2(),s(.0f,.03f,frac(uv.y/.165f+.12f)-.52f));break;
 case ORGU:if(stil!=TIG&&stil!=KECE){float a=uv.x/.021f,b=uv.y/.017f,f=frac(a)-.5f,w=frac(b+abs(f)*1.15f)-.5f;float h=1-sq(w*2)*.8f-sq(abs(f)*2-.5f)*.7f;col=col*(.80f+.26f*h);}break;
 case CICEK:{float sc=.105f,a=uv.x/sc,b=uv.y/sc;int i=floorf(a),j=floorf(b);for(int q=0;q<9;q++){int I=i+q%3-1,J=j+q/3-1;uint32_t k=I*HX+J*HY;if(rnd(k+9)<.18f)continue;float dx=(a-I-.5f-.26f*bipolar(k+1))*sc,dy=(b-J-.5f-.26f*bipolar(k+2))*sc,r=sqrtf(dx*dx+dy*dy),t=atan2f(dy,dx)+rnd(k+3)*6;float R=sc*(.30f+.1f*rnd(k+4)),pt=R*(.62f+.38f*abs(cosf(t*2.5f)));col=mix(col,P2(),s(pt+.002f,pt-.002f,r));col=mix(col,rgb(0xffc83a),s(R*.34f+.0015f,R*.34f-.0015f,r));}break;}
 case HALI:{float X1=(uv.x-.5f)*4,Y1=(uv.y-.5f)*3,k=min(2-abs(X1),1.5f-abs(Y1));V al=rgb(0xffc85a),la=rgb(0x1f4f86),be=rgb(0xfff0cf);if(k>.07f&&k<.11f)col=al;if(k>.17f&&k<.33f)col=abs(k-.25f)<.07f*abs(frac((abs(X1)/2>abs(Y1)/1.5f?Y1:X1)*5)-.5f)*2?be:la;float q=abs(frac(X1/.7f)-.5f)*2+abs(Y1)/.8f;if(k>.45f&&q<1)col=al;if(k>.45f&&q<.6f)col=la;break;}
 case DUVAR:{float a=uv.x/.30f,f=frac(a);col=mix(col,P2(),s(.02f,.05f,f)*s(.52f,.49f,f));break;}
 case KIREMIT:col=col*(.92f+.14f*rnd(int(floorf(uv.x/.16f))*31+int(floorf(uv.y/.2f))*77));break;
 case WOOD:{float b=noise(V{uv.x*2.1f,uv.y*2.1f,uv.z*2.1f})*2+noise(p*V{9,9,9})*.8f;float r=sinf(b*9+p.y*3);col=col*(1+(stil==KAGIT||stil==MINYATUR?.04f:.085f)*r);break;}
 case YOL:{col=col*(1+.05f*noise(p*3)+.03f*noise(p*21));break;}
 case HAIR:case TUY:{float st=sinf(uv.x*170+uv.y*92+uv.z*60+noise(uv*30)*3.2f);col=col*(1+.07f*st);extra=(col*.3f+V{14,10,9})*(.25f+.8f*fres)*s(.2f,.8f,refl.y);spec=10;break;}
 case SKIN:wrap=V{.26f,.075f,.03f}*sat(.72f-nl)+V{.06f,.07f,.09f}*fres;extra=V{52,17,8}*fres;spec=stil==VINIL?60:17;gloss=.42f;break;
 case METAL:if(stil==CGI||stil==VINIL||stil==MAKET||stil==NOIR){float h=refl.y-.16f*refl.z,sn=.15f+.6f*s(-.15f,.68f,h)+.73f*bell((h-.37f)*9)+.62f*bell((h+.64f)*16)+.44f*bell((refl.x+.3f)*12);extra=(col*.78f+IS.sky*.22f)*sn*(.27f+.6f*o)*(gece_?.55f:1.f);spec=150;gloss=.87f;col=col*.35f;}break;
 case CAM:{V R=gokRenk(refl.y<.01f?norm(V{refl.x,.01f,refl.z}):refl,.5f,.3f);float dal=noise(V{p.x*1.6f+zaman*.5f,zaman*.7f,p.z*2.6f})+.5f*noise(V{p.x*5-zaman*.8f,zaman,p.z*7});V c=mix(col*(.92f+.16f*dal),R,.10f+.42f*fres);if(stil==ROMAN||stil==KAGIT||stil==MINYATUR)c=mix(col,col*1.25f,s(.55f,.6f,dal));c+=V{120,125,120}*s(.92f,1.1f,dal)*(gece_?.3f:1.f);float q=.72f+.28f*sh;if(sisK>0)c=mix(c,SIS,sisK*(1-expf(-max(0.f,z-sisB)/24)));return stil==NOIR?gray(c.y*.5f)*q:c*q*(gece_?.7f:1.f);}
 case GLAZE:spec=stil==VINIL?120:90;gloss=.8f;break;
 }
 // ---- görünüm
 float mid=.5f+.5f*n.y;
 if(stil==KAGIT){float k=.60f+.40f*sh;float g=noise(p*55)*.035f+noise(V{p.x*14,p.y*160,p.z*14})*.025f;V c=col*(k*(.80f+.20f*o)*(.90f+.10f*sat(nl+.5f))*(1+g));c=c*mix(V{1,1,1},IS.key,.55f);for(auto&q:nokta){float r2=len2(q.p-p);c+=col*q.c*(.55f/(1+r2/sq(q.r)));}if(sisK>0)c=mix(c,SIS,sisK*(1-expf(-max(0.f,z-sisB)/24)));return c;}
 if(stil==MINYATUR){V c=col*(.90f+.10f*sat(n.y+.4f))*(.93f+.07f*o)*(.86f+.14f*sh)*(1+.035f*noise(p*60));if(m==METAL)c=mix(rgb(0xd49a2c),rgb(0xffe08a),s(-.2f,.7f,noise(p*30)+refl.y*.7f));c=c*mix(V{1,1,1},IS.key,.6f);for(auto&q:nokta){float r2=len2(q.p-p);c+=col*q.c*(.5f/(1+r2/sq(q.r)));}return c;}
 if(stil==ROMAN){float L=sh*sat(nl*1.25f+.22f)*(.55f+.45f*o);for(auto&q:nokta){V l=q.p-p;L+=q.c.x*sat(dot(norm(l),n)+.2f)/(1+len2(l)/sq(q.r));}float a=(x+y)*.7071f,b=(x-y)*.7071f,k=rw/150.f;float r=sqrtf(sq(frac(a/k)-.5f)+sq(frac(b/k)-.5f));V kk=mix(gray(1),IS.key,.35f);V ac=col*kk*1.06f,ko=col*V{.60f,.52f,.74f}*kk;float nokta_=s(.045f,-.045f,r-.62f*s(.56f,.22f,L));V c=L>.56f?ac:mix(ac,ko,nokta_);if(L<.20f)c=ko;if((m==GLAZE||m==METAL||m==HAIR)&&pow16(sat(dot(norm(eye+lamp),n)))>.45f)c=mix(col,gray(255),.75f);return c;}
 if(stil==KECE){V q=uv*1.f+n*.02f;float a=lifN(p*1.3f),b=noise(p*9);col=col*(1+.17f*a+.07f*b);wrap+=gray(.12f);spec=0;extra=col*(.42f*fres+.10f*max(0.f,a))+V{14,13,12}*fres;n=norm(n+V{noise(p*70),noise(p*70+X*9),noise(p*70+Y*7)}*.22f);nl=dot(n,lamp);(void)q;}
 if(stil==TIG){V a=abs3(n);V w=p;if(m==SKIN||m==HAIR||m==ORGU||m==DUZ||m==MATTE||m==GLAZE||m==METAL||m==TUY)w=p;float U,Vv;if(a.y>a.x&&a.y>a.z){U=w.x;Vv=w.z;}else if(a.x>a.z){U=w.z;Vv=w.y;}else{U=w.x;Vv=w.y;}float k=min(.052f,max(.010f,z*.0062f));k=powf(2,floorf(log2f(k/.01f)*1+.5f))*.01f;float A=U/k,B=Vv/(k*.82f),f=frac(A)-.5f,g=frac(B+abs(f)*1.15f)-.5f;float h=1-sq(g*2)*.85f-sq(abs(f)*2-.5f)*.75f;float tw=sinf((g+f*.6f)*28)*.05f,gu=s(.05f,.30f,view)*s(26,12,z);col=col*mix(.95f,.70f+.42f*h+tw,gu);f*=gu;g*=gu;spec=0;extra=col*(.34f*fres);n=norm(n+cam.axes.x*(f*.35f)+Y*(g*.3f));nl=dot(n,lamp);wrap+=gray(.08f);}
 if(stil==KIL){float kare=floorf(zaman*12*kilB+.001f);V q=p+V{rnd(int(kare))*.004f,0,0};V b{noise(q*7+X*kare*.03f),noise(q*7+Y*5),noise(q*7+Z*9)};float iz=noise(q*3.1f+gray(4));float ri=iz>.18f?sinf((len(V{q.x,q.y*.8f,q.z}-V{floorf(q.x*3)/3,floorf(q.y*3)/3,0}))*520)*.10f*s(.18f,.4f,iz):0;n=norm(n+b*.20f+gray(ri));nl=dot(n,lamp);col=col*(1+.05f*noise(q*11)+.03f*noise(q*46));spec=20;gloss=.05f;fres*=.5f;}
 V bounce=mix(IS.ground,IS.sky,mid)*(IS.amb/177.f)+gray(IS.fill*sat(.25f+.75f*view));float shine=pow16(sat(dot(norm(eye+lamp),n)));shine*=mix(1.f,pow8(shine),gloss);float back=sq(sat(dot(n,norm(cam.axes*V{.62f,.75f,-.55f}))));
 V light=(bounce+wrap)*o*o+IS.key*(sh*sat((nl+.18f)/1.18f)*(.38f+.62f*o))+IS.edge*((.07f+.93f*fres)*back*o);
 for(auto&q:nokta){V l=q.p-p;float r2=len2(l),nn=dot(n,l)/sqrtf(r2+1e-6f);light+=q.c*(sat((nn+.25f)/1.25f)*o/(1+r2/sq(q.r)));}
 V c=col*sqrt3(light)+extra*o+V{1,.93f,.82f}*(spec*shine*sh*o)+IS.edge*((stil==KECE||stil==TIG?14:42)*fres*back*o);
 if(stil==VINIL){V R=cam.axes.inv(refl);float pen=s(.30f,.22f,max(abs(R.x+.42f),abs(R.y-.52f)*1.5f))*s(0,.3f,R.z);c+=gray(46)*pen*(.35f+fres)*o+col*(.10f*fres);}
 if(sisK>0)c=mix(c,SIS,sisK*(1-expf(-max(0.f,z-sisB)/24)));
 if(stil==NOIR){bool kir=col.x>2.3f*col.y&&col.x>1.5f*col.z&&col.x>90;if(m==SKIN)kir=false;float L=c.x*.36f+c.y*.5f+c.z*.14f;return kir?V{max(c.x,60.f)*1.1f,c.y*.35f,c.z*.35f}:gray(L);}
 return c;}
void kecele(Stage&d){ // lif saçağı: örnekleri rastgele yarıçapla kaydır
 static vector<Sample>k;k=d.samples;float r=d.rw/1024.f*3.4f;for(int y=0;y<d.rh;y++)for(int x=0;x<d.rw;x++){float a=noise2(x*.21f*1400/d.rw,y*.21f*1400/d.rw)*6,b=bipolar(y*d.rw+x);int X1=clamp(x+int(cosf(a)*r*b),0,d.rw-1),Y1=clamp(y+int(sinf(a)*r*b),0,d.rh-1);d.samples[y*d.rw+x]=k[Y1*d.rw+X1];}}
void konturla(Stage&d){
 if(stil!=ROMAN&&stil!=MINYATUR&&stil!=KAGIT)return;int w=d.w,h=d.h;static vector<V>k;k.resize(w*h);
 float kal=stil==ROMAN?2.9f:stil==KAGIT?1.7f:1.35f;kal*=w/1024.f;kal=max(kal,.8f);
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x;float z0=d.depths[i].z,e=0,on=0;V n0=NB[i],r0=RB[i];
  for(int q=0;q<8;q++){float a=q*pi/4;int X1=clamp(x+int(roundf(cosf(a)*kal)),0,w-1),Y1=clamp(y+int(roundf(sinf(a)*kal)),0,h-1),j=Y1*w+X1;float z1=d.depths[j].z;float dz=(z1-z0)/max(.3f,min(z0,z1));float t=s(.012f,.035f,abs(dz));if(stil==KAGIT){e+=dz>.012f?s(.012f,.03f,dz):0;}
   else{t=max(t,(z0<900&&z1<900)?max(s(.55f,.95f,1-dot(n0,NB[j]))*.9f,s(38,80,len(r0-RB[j]))*(stil==MINYATUR?.8f:.75f)):0.f);e+=t;}(void)on;}
  float g=sat(e/(stil==KAGIT?3.2f:2.6f));if(z0<900&&stil!=KAGIT)g*=1-.7f*s(18,60,z0);k[i]=stil==KAGIT?mix(d.depths[i].light,mix(d.depths[i].light,rgb(0xfffaf0),.75f)*(gece_?.75f:1.f),g*(z0<900?1:0)):mix(d.depths[i].light,stil==ROMAN?rgb(0x16101e):d.depths[i].light*V{.30f,.24f,.22f},g);}
 for(int i=0;i<w*h;i++)d.depths[i].light=k[i];}
V bitir(Stage&d,V c,int x,int y){float u=x/float(d.w),v=y/float(d.h);
 if(karart>0)c=c*(1-karart);
 if(stil==NOIR){auto e=[](float a){a=a/255;return 255*mix(a,a*a*(3-2*a),.75f);};c={e(c.x),e(c.y),e(c.z)};float yag=rnd(int(zaman*12)*7+x/max(1,d.w/360))>.9985f?18:0;c+=gray(yag);}
 if(stil==MAKET){float l=c.x*.3f+c.y*.59f+c.z*.11f;c=gray(l)+(c-gray(l))*1.24f;}
 if(stil==MINYATUR){c=c*(1+.03f*noise2(u*300,v*530));float k=min(min(u,1-u),min(v,1-v)*1.778f);float t=(u<v*1.778f?0:0);(void)t;if(k<.045f){V al=rgb(0xe2ac3c),la=rgb(0x1f4a86),ki=rgb(0xb8322c);bool yat=min(v,1-v)*1.778f<min(u,1-u);float L=(yat?u:v*1.778f)*16;float f=abs(frac(L)-.5f)*2;if(k<.006f||(k>.034f&&k<.040f))c=al;else if(k>=.040f)c=rgb(0x3a2418);else{float q=abs(k-.020f)/.014f+f;c=q<.55f?al:q<.95f?ki:la;if(q<.22f)c=rgb(0xfff0cf);}}}
 return c;}
// ---- yazılar
struct Yz{int w,h;vector<unsigned char>p;};map<string,Yz>YZ;struct Yazi{string ad;float x,y,s,a,r;};vector<Yazi>YL;
void yazilar(Stage&d,vector<unsigned char>&r){for(auto&q:YL){auto it=YZ.find(q.ad);if(it==YZ.end()){cerr<<"yazi yok "<<q.ad<<"\n";exit(5);}auto&g=it->second;float k=q.s*d.w/1440.f,hw=g.w*k*.5f,hh=g.h*k*.5f,X1=q.x*d.w,Y1=q.y*d.h,cs=cosf(q.r),sn=sinf(q.r),R=hypotf(hw,hh);if(k<=0)continue;
  for(int y=max(0,int(Y1-R));y<min(d.h,int(Y1+R)+1);y++)for(int x=max(0,int(X1-R));x<min(d.w,int(X1+R)+1);x++){float a=x+.5f-X1,b=y+.5f-Y1,u=((a*cs+b*sn)+hw)/k-.5f,v=((-a*sn+b*cs)+hh)/k-.5f;if(u<0||v<0||u>=g.w-1||v>=g.h-1)continue;int i=u,j=v;u-=i;v-=j;float c[4]={};for(int t=0;t<4;t++){auto*z=&g.p[((j+(t>>1))*g.w+i+(t&1))*4];float w=((t&1)?u:1-u)*((t>>1)?v:1-v);float al=z[3]/255.f*w;c[3]+=al;for(int e=0;e<3;e++)c[e]+=z[e]*al;}
   if(c[3]<=0)continue;float al=c[3]*q.a;auto*o=&r[(y*d.w+x)*3];for(int e=0;e<3;e++)o[e]=o[e]*(1-al)+c[e]/c[3]*al;}}}
