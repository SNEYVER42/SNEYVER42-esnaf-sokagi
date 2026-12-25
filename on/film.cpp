// film <ad> <en> <boy> <ilk> <adet> > rgb24   (veri: on/veri/<ad>.txt/.yz)
#include "esya.hpp"
#include FILMLER
int main(int c,char**v){if(c!=6)return 2;string ad=v[1];if(!FILM.count(ad))return 3;if(ad=="fon"||ad=="kilo")kilB=0;auto&fl=FILM[ad];stil=fl.stil;Stage d('o',atoi(v[2]),atoi(v[3]));F f{d,0,0,1,0,0,G{d,{},{},1},{},{}};
 ifstream a("on/veri/"+ad+".txt");float sure;int n,m;a>>sure>>n>>m;f.sat.resize(m);for(auto&q:f.sat)a>>q;f.kel.resize(n);for(auto&q:f.kel)a>>q.first>>q.second;if(!a)return 4;
 {ifstream y("on/veri/"+ad+".yz",ios::binary);int k;y.read((char*)&k,4);while(k--){int L,w,h;y.read((char*)&L,4);y.read((char*)&w,4);y.read((char*)&h,4);string s(L,' ');y.read(&s[0],L);Yz q{w,h,vector<unsigned char>(w*h*4)};y.read((char*)q.p.data(),q.p.size());YZ[s]=move(q);}}
 if(!strcmp(v[4],"sure")){printf("%d\n",int(sure*30));return 0;}
 if(!strcmp(v[4],"cekim")){for(auto&q:fl.c)printf("%d ",int((f.kt(q.L,q.k)-.06f)*30));puts("");return 0;}
 auto&C=fl.c;for(int i=0;i<atoi(v[5]);i++){int fi=atoi(v[4])+i;f.T=fi/30.f;if(stil==KIL&&kilB>0)f.T=floorf(fi/2.f)*2/30.f;int s0=0;auto bas=[&](int j){return j==0?0.f:j>=(int)C.size()?sure:f.kt(C[j].L,C[j].k)-.06f-(ad=="kilo"&&(C[j].L==10||C[j].L==19||C[j].L==25)?.03f:0);};for(int j=0;j<(int)C.size();j++)if(f.T>=bas(j)-1e-4f)s0=j;
  f.no=s0;f.t=f.T-bas(s0);f.D=bas(s0+1)-bas(s0);f.u=sat(f.t/f.D);zaman=f.T;d.frame=fi;d.verts.clear();d.faces.clear();d.nokta.clear();d.npal=0;YL.clear();karart=0;altY=.765f;
  // varsayılanlar
  d.aoStrength=1;d.grain=stil==NOIR?3.2f:1.2f;d.vignette=stil==NOIR?.9f:stil==MINYATUR?0:.34f;d.bloom=stil==ROMAN||stil==KAGIT||stil==MINYATUR?0:.07f;d.exposure=1.02f;d.softness=.10f;f.gun={-.62f,1.05f,.78f};odakY=.52f;sisK=0;gunduz(f);
  C[s0].f(f);if(d.npal>64)return 6;d.sky=IS.sky;d.sun(f.gun,f.or_,f.ge);
  if(ad!="kilo"){ // altyazı ve başlık (kilo'da kilo/ekle.py yazar)
  for(int k=0;k<n;k++){float a0=f.kel[k].first-.03f,b0=k+1<n?min(f.kel[k+1].first-.03f,f.kel[k].second+.45f):f.kel[k].second+.5f;if(f.T>=a0&&f.T<b0){float q=sat((f.T-a0)/.12f);YL.push_back({"k"+to_string(k),.5f,altY,.82f+.18f*sek(q),1,0});}}
  if(f.T<2.9f)for(int k:{0,1}){float q=1-sat((f.T-2.65f)/.2f);YL.push_back({"b"+to_string(k),.5f,.105f+.066f*k,(f.T<.02f?1.f:1+.05f*expf(-f.T*9)),q,0});}
  }
  d.raster<true>();d.raster<false>();d.resolve();d.print();}
}
