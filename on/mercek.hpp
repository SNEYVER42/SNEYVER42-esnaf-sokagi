// Uyarlandı: cpp-3d-styles 137 lens.hpp (MIT)
// Lens gather and print from Unit 04 light.hpp.
vector<V> NB,RB;
void kecele(Stage&d);void konturla(Stage&d);
void Stage::resolve(){NB.resize(w*h);RB.resize(w*h);if(stil==KECE)kecele(*this);
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
   int base=(y*rw+x)*2;
   Sample arr[4]={samples[base],samples[base+1],samples[base+rw],samples[base+rw+1]};
   V sum{};float closest=1000;
   V nr{},ren{};float zz=0;
   for(int k=0;k<4;k++){
    const Sample& a=arr[k];if(a.i==-2)continue;
    int f=a.i;
    float u=a.u,v=a.v;int n=1;
    for(int j=k+1;j<4;j++)if(arr[j].i==f){n++;u+=arr[j].u;v+=arr[j].v;arr[j].i=-2;}
    int px=2*x+(k&1),py=2*y+(k>>1);
    if(f<0){sum+=background(px,py)*float(n);continue;}
    u/=n;v/=n;
    auto face=faces[f];const Vertex&A=verts[face.a],&B=verts[face.b],&C=verts[face.c];
    auto interp=[&](V aa,V bb,V cc){return aa*(1-u-v)+bb*u+cc*v;};
    V p=interp(A.p,B.p,C.p),N=norm(interp(A.n,B.n,C.n)),uv=interp(A.uv,B.uv,C.uv),col=interp(A.col,B.col,C.col);
    float z=1/a.w;closest=min(closest,z);nr+=N*n;ren+=(face.m==ISIK?V{}:col)*n;zz+=n;
    sum+=material(face.m,p,N,norm(cam.eye-p),col,uv,px,py,z)*n;
   }
   float defocus=max(0.f,abs(closest-focus)-keep);
   float blur=min(w*(29.f/1024.f),defocus/closest*aperture);
   if(stil==MAKET){float q=(y+.5f)/h-odakY;blur=max(blur*.4f,w/1024.f*24*clamp(focus/5.f,.30f,1.f)*s(.12f,.46f,abs(q)));}
   depths[y*w+x]={closest,blur,sum*.25f};NB[y*w+x]=zz>0?nr/zz:V{};RB[y*w+x]=ren*.25f;
 }


 konturla(*this);
 // Gather far field light with a pupil disc. Keep foreground silhouettes clean.
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
   int i=y*w+x;
   auto a=depths[i];float rad=a.coc;
   V c=a.light;
   if(rad>.56f){
     float wt=1;
     V b=c*c;
     for(int j=0;j<(rad<4?16:32);j++){
       V t=taps[j&15];if(j>=16)t={-.843f*t.y+.537f*t.x,.843f*t.x+.537f*t.y,0};
       int dx=roundf(t.x*rad),dy=roundf(t.y*rad);
       const auto& src=depths[clamp(y+dy,0,h-1)*w+clamp(x+dx,0,w-1)];
       if(src.z<a.z-1&&src.coc<rad*.65f)continue;
       float mass=1+max(0.f,src.light.y-210.f)*.005f;
       b+=src.light*src.light*mass;wt+=mass;
     }
     c=mix(c,sqrt3(b/wt),s(.56f,1.63f,rad));
   }
   image[i]=c;
 }
 // Two separable light-diffusion passes for the background only.
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
   int i=y*w+x;float r=depths[i].coc;
   V c=image[i];
   if(r>2){
     float wt=1;
     for(int j=-5;j<=5;j++)if(j!=0){
       int k=y*w+clamp(x+int(roundf(j*r*.092f)),0,w-1);
       if(depths[k].coc>r*.5f){float q=1-.027f*j*j;c+=image[k]*q;wt+=q;}
     }
     c=c/wt;
   }
   work[i]=c;
 }
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
   int i=y*w+x;float r=depths[i].coc;
   V c=work[i];
   if(r>2){
     float wt=1;
     for(int j=-5;j<=5;j++)if(j!=0){
       int k=clamp(y+int(roundf(j*r*.092f)),0,h-1)*w+x;
       if(depths[k].coc>r*.5f){float q=1-.027f*j*j;c+=work[k]*q;wt+=q;}
     }
     c=c/wt;
   }
   image[i]=c;
 }
}
void yazilar(Stage&d,vector<unsigned char>&r);V bitir(Stage&d,V c,int x,int y);
void Stage::print(){
 vector<unsigned char> row(3*w*h);
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
  int i=y*w+x;V c=image[i];
  if(bloom>0){V a{};for(auto q:taps){V e=image[clamp(y+int(q.y*h*.025f),0,h-1)*w+clamp(x+int(q.x*h*.025f),0,w-1)];a+=e*s(158,265,e.y);}c+=a*(bloom/16.f);}
  float vign=sq(x/float(w)-.5f)+sq(y/float(h)-.5f);c=bitir(*this,c*(exposure*(1-vignette*vign)),x,y);
  float no=bipolar(i+uint32_t(frame)*HZ)*grain;auto cv=[&](float v){if(v>220)v=220+35*(1-expf(-(v-220)/35));return(unsigned char)clamp(v+no+.5f,0.f,255.f);};
  row[i*3]=cv(c.x);row[i*3+1]=cv(c.y);row[i*3+2]=cv(c.z);}
 yazilar(*this,row);fwrite(row.data(),1,row.size(),stdout);
}
