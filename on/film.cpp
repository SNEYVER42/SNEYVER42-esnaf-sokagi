// film <ad> <en> <boy> <ilk> <adet> > rgb24   (veri: on/veri/<ad>.txt/.yz)
#include "esya.hpp"
inline map<string,map<int,array<float,3>>>KADRAJ;
#include FILMLER
#include "kadraj.hpp"
int main(int c,char**v){if(c!=6)return 2;string ad=v[1];if(!FILM.count(ad))return 3;auto&fl=FILM[ad];stil=fl.stil;Stage d('o',atoi(v[2]),atoi(v[3]));F f{d,0,0,1,0,0,G{d,{},{},1},{},{}};
 ifstream a("on/veri/"+ad+".txt");float sure;int n,m;a>>sure>>n>>m;f.sat.resize(m);for(auto&q:f.sat)a>>q;f.kel.resize(n);for(auto&q:f.kel)a>>q.first>>q.second;if(!a)return 4;
 {ifstream y("on/veri/"+ad+".yz",ios::binary);int k;y.read((char*)&k,4);while(k--){int L,w,h;y.read((char*)&L,4);y.read((char*)&w,4);y.read((char*)&h,4);string s(L,' ');y.read(&s[0],L);Yz q{w,h,vector<unsigned char>(w*h*4)};y.read((char*)q.p.data(),q.p.size());YZ[s]=move(q);}}
 if(!strcmp(v[4],"sure")){printf("%d\n",int(sure*30));return 0;}
 if(!strcmp(v[4],"cekim")){for(auto&q:fl.c)printf("%d ",int((f.kt(q.L,q.k)-.06f)*30));puts("");return 0;}
 auto&C=fl.c;vector<int>dk;if(!strcmp(v[4],"denet")){DENET=true;for(size_t j=0;j<C.size();j++){float a=j?f.kt(C[j].L,C[j].k)-.06f:0,b=j+1<C.size()?f.kt(C[j+1].L,C[j+1].k)-.06f:sure;for(int q=0;q<atoi(v[5]);q++)dk.push_back(int(ceilf(mix(a,b,(q+.05f)/atoi(v[5]))*30)));}}
 for(int i=0;i<(DENET?(int)dk.size():atoi(v[5]));i++){int fi=DENET?dk[i]:atoi(v[4])+i;CIS.clear();YERDE.clear();f.T=fi/30.f;if(stil==KIL)f.T=floorf(fi/2.f)*2/30.f;int s0=0;auto bas=[&](int j){return j==0?0.f:j>=(int)C.size()?sure:f.kt(C[j].L,C[j].k)-.06f;};for(int j=0;j<(int)C.size();j++)if(f.T>=bas(j)-1e-4f)s0=j;
  f.no=s0;f.t=f.T-bas(s0);f.D=bas(s0+1)-bas(s0);f.u=sat(f.t/f.D);zaman=f.T;d.frame=fi;d.verts.clear();d.faces.clear();d.nokta.clear();d.npal=0;YL.clear();karart=0;
  // varsayılanlar
  d.aoStrength=1;d.grain=stil==NOIR?3.2f:1.2f;d.vignette=stil==NOIR?.9f:stil==MINYATUR?0:.34f;d.bloom=stil==ROMAN||stil==KAGIT||stil==MINYATUR?0:.07f;d.exposure=1.02f;d.softness=.10f;f.gun={-.62f,1.05f,.78f};odakY=.52f;sisK=0;gunduz(f);
  {auto k=KADRAJ[ad].find(s0);f.kd=k==KADRAJ[ad].end()?nullptr:&k->second;}C[s0].f(f);if(d.npal>64)return 6;if(DENET&&atoi(v[2])==1){for(auto&c:CIS){V q=d.cam.project(c.bas);if(q.z>.1f)printf("B %d %d %s %f %f %f %f %f\n",s0,fi,c.ad.c_str(),q.x,q.y,q.z,c.br,f.KD_);}continue;}if(DENET){denetle(d,fi,s0,C[s0].L,C[s0].k);continue;}d.sky=IS.sky;d.sun(f.gun,f.or_,f.ge);
  // altyazı ve başlık
  for(int k=0;k<n;k++){float a0=f.kel[k].first-.03f,b0=k+1<n?min(f.kel[k+1].first-.03f,f.kel[k].second+.45f):f.kel[k].second+.5f;if(f.T>=a0&&f.T<b0){float q=sat((f.T-a0)/.12f);YL.push_back({"k"+to_string(k),.5f,.765f,.82f+.18f*sek(q),1,0});}}
  if(f.T<2.9f)for(int k:{0,1}){float q=1-sat((f.T-2.65f)/.2f);YL.push_back({"b"+to_string(k),.5f,.105f+.066f*k,(f.T<.02f?1.f:1+.05f*expf(-f.T*9)),q,0});}
  d.raster<true>();d.raster<false>();d.resolve();d.print();}
}
