#pragma once
// İç içe geçme ve kadraj denetimi: gövdeler kapsül olarak kaydedilir, başka yüzey içine girerse yazılır.
#include <cstring>
#include "../cpp/kisi.hpp"
struct Kaps{V a,b;float r0,r1;const char*ad;};
struct Cis{int a,b;string ad;vector<Kaps>k;V bas;float br;vector<V>el;};
inline vector<Cis>CIS;inline bool DENET=false;
inline void denetle(Stage&d,int kare,int cek,int L,int kk){
 for(size_t ci=0;ci<CIS.size();ci++){auto&c=CIS[ci];
  V q=d.cam.project(c.bas);if(q.z>.1f){float s_=d.cam.focal/q.z,x=.5f+s_*q.x/d.rw,y=.5f-s_*q.y/d.rh,rx_=s_*c.br/d.rw,ry_=s_*c.br/d.rh;if(x+rx_*.6f>0&&x-rx_*.6f<1&&y>-.1f&&y<1.05f&&(x-rx_<-.02f||x+rx_>1.02f||(y-ry_<-.01f&&rx_<.6f)))printf("KESIK c%d(%d,%d) k%d %s x=%.2f y=%.2f r=%.2f\n",cek,L,kk,kare,c.ad.c_str(),x,y,rx_);}
  for(auto&k:c.k){float R=max(k.r0,k.r1);V lo{min(k.a.x,k.b.x)-R,min(k.a.y,k.b.y)-R,min(k.a.z,k.b.z)-R},hi{max(k.a.x,k.b.x)+R,max(k.a.y,k.b.y)+R,max(k.a.z,k.b.z)+R};map<string,pair<int,float>>say;map<string,V>yer_;
   for(auto&f:d.faces){if(f.a>=c.a&&f.a<c.b||f.m==BUHAR||f.m==ISIK&&0)continue;V A=d.verts[f.a].p,B=d.verts[f.b].p,C=d.verts[f.c].p;
    if(max({A.x,B.x,C.x})<lo.x||min({A.x,B.x,C.x})>hi.x||max({A.y,B.y,C.y})<lo.y||min({A.y,B.y,C.y})>hi.y||max({A.z,B.z,C.z})<lo.z||min({A.z,B.z,C.z})>hi.z)continue;
    int n=clamp(int(max({len(B-A),len(C-A),len(C-B)})/.03f),1,60);float dep=0;V at;for(int i=0;i<=n;i++)for(int j=0;i+j<=n;j++){V p=A+(B-A)*(float(i)/n)+(C-A)*(float(j)/n);float e=-s_kap(p,k.a,k.b,k.r0,k.r1);if(e>dep){bool elde=false;for(V h:c.el)if(len(p-h)<.16f)elde=true;if(!elde){dep=e;at=p;}}}
    if(dep>.012f){string o="m"+to_string(f.m);for(auto&z:CIS)if(f.a>=z.a&&f.a<z.b)o=z.ad;char t[40];V col=d.verts[f.a].col;if(o[0]=='m')snprintf(t,40,"#%02x%02x%02x",int(clamp(col.x,0.f,255.f)),int(clamp(col.y,0.f,255.f)),int(clamp(col.z,0.f,255.f))),o+=t;auto&w=say[o];w.first++;if(dep>w.second)w.second=dep,yer_[o]=at;}}
   vector<pair<string,pair<int,float>>>S(say.begin(),say.end());sort(S.begin(),S.end(),[](auto&a,auto&b){return a.second.second>b.second.second;});for(size_t i=0;i<min<size_t>(3,S.size());i++){auto&z=S[i];V p=yer_[z.first];printf("ICICE c%d(%d,%d) k%d %s.%s <- %s n%d %.3f @%.2f,%.2f,%.2f\n",cek,L,kk,kare,c.ad.c_str(),k.ad,z.first.c_str(),z.second.first,z.second.second,p.x,p.y,p.z);}}}}
inline void cisEkle(Stage&d,int a,const char*ad,const G&g,vector<Kaps>k,V bas,float br){if(!DENET)return;for(auto&z:k){z.a=g.P(z.a);z.b=g.P(z.b);z.r0*=g.k;z.r1*=g.k;}CIS.push_back({a,(int)d.verts.size(),string(ad)+to_string(CIS.size()),k,g.P(bas),br*g.k,{}});}
