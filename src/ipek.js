import{T,V,W,H,cl,ss,lerp,fbm,M,add,cv,kur,gunes,yaz,etiket,bas,ver,g2,io,rng}from'./ortak.js';import feature from'/node_modules/topojson-client/src/feature.js';
export{ver};export const SURE=11;
const E=kur({fov:36,bloom:.28,esik:1,env:.22,poz:1.15}),{sc,cam}=E;sc.background=new T.Color(0x05070d);sc.fog=new T.Fog(0x05070d,45,130);
const L0=8,L1=130,B0=3,B1=62,KX=.79,X=l=>(l-70)*KX,Z=b=>-(b-36),NX=1100,NZ=Math.round(1100*(B1-B0)/((L1-L0)*KX));
// kara maskesi (Natural Earth, kamu malı)
const top=await(await fetch('/node_modules/world-atlas/land-50m.json')).json(),geo=feature(top,top.objects.land);
const cm=document.createElement('canvas');cm.width=NX;cm.height=NZ;const c=cm.getContext('2d',{willReadFrequently:true});c.fillStyle='#000';c.fillRect(0,0,NX,NZ);c.fillStyle='#fff';
const px=l=>(l-L0)/(L1-L0)*NX,py=b=>(B1-b)/(B1-B0)*NZ;c.beginPath();for(const f of geo.features||[geo]){const G=f.geometry;for(const P of G.type=='Polygon'?[G.coordinates]:G.coordinates)for(const r of P){r.forEach(([l,b],i)=>i?c.lineTo(px(l),py(b)):c.moveTo(px(l),py(b)));c.closePath()}}c.fill('evenodd');
const oku=f=>{const q=document.createElement('canvas');q.width=NX;q.height=NZ;const d=q.getContext('2d');d.filter=f;d.drawImage(cm,0,0);return d.getImageData(0,0,NX,NZ).data};const ms=oku('blur(1px)'),mg=oku('blur(9px)');
const SIRA=[[[[73,35.3],[80,31],[88,28.2],[97,28.5]],3.4,1.7],[[[79,33.5],[88,33],[96,33]],1.7,4.6],[[[70.5,38],[75,37.5]],2.8,1.7],[[[69,41.6],[77,42.2],[84,43],[92,43.3]],2.5,1.2],[[[84,50],[93,47.5],[99,46]],1.8,1.8],[[[76,36.3],[84,36.2],[92,36.4]],2.4,1.1],[[[94,38.9],[102.5,37.6]],2,1],[[[64,34.6],[71,36]],2.1,1.2],[[[43,37.5],[48,33.6],[53,30.2],[58,28]],1.8,1.4],[[[47.5,37.4],[51.5,36.1],[56,36.8]],2,.7],[[[39.5,43.5],[44,42.7],[48,41.4]],2.5,.7],[[[29.5,37],[34,37.2],[39,38.4],[43,38.6]],1.5,1.1],[[[33,41],[38,40.6],[42,40.9]],1.3,.7],[[[20,43],[24,42.4]],1.2,1.2],[[[104,33.7],[111,33.8]],1.3,1],[[[99,30],[101,25]],2,2.4],[[[110,40.8],[117,41.5]],1,1.3],[[[74,18],[76,11]],.8,1],[[[10,46.4],[14,47]],2.2,1]];
const dag=(l,b)=>{let s=0;for(const[P,h,w]of SIRA){let d=1e9;for(let i=0;i<P.length-1;i++){const[ax,ay]=P[i],[bx,by]=P[i+1],u=cl(((l-ax)*(bx-ax)+(b-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2));d=Math.min(d,Math.hypot(l-ax-u*(bx-ax),b-ay-u*(by-ay)))}s=Math.max(s,h*Math.exp(-((d/w)**2)))}return s};
const HT=new Float32Array(NX*NZ);for(let j=0;j<NZ;j++)for(let i=0;i<NX;i++){const k=j*NX+i,m=ms[k*4]/255,g=mg[k*4]/255,l=L0+(i+.5)/NX*(L1-L0),b=B1-(j+.5)/NZ*(B1-B0),r=1-Math.abs(2*fbm(l*.75,b*.75,5)-.95)*1.7,n=fbm(l*.35+5,b*.35,4);HT[k]=m<.5?-.35:.10+(m-.5)*.3+ss(.45,1,g)*(n*.42+dag(l,b)*.62*(.35+.85*cl(r)))}
const yuk=(l,b)=>HT[cl(Math.round(py(b)),0,NZ-1)*NX+cl(Math.round(px(l)),0,NX-1)];
{const G=new T.PlaneGeometry((L1-L0)*KX,B1-B0,NX-1,NZ-1);G.rotateX(-Math.PI/2);G.translate(X((L0+L1)/2),0,Z((B0+B1)/2));const p=G.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,HT[i]);G.computeVertexNormals();const n=G.attributes.normal,C=new Float32Array(p.count*3),q=new T.Color(),A=new T.Color(0x6b4a2a),B=new T.Color(0x3d3a24),D=new T.Color(0x3a2a20),K=new T.Color(0xeef2f7),S=new T.Color(0x9c6f3a);
for(let i=0;i<p.count;i++){const y=p.getY(i),l=L0+(i%NX)/NX*(L1-L0),b=B1-Math.floor(i/NX)/NZ*(B1-B0),f=fbm(l*.5,b*.5,4);q.copy(A).lerp(S,ss(.4,.62,f)*ss(20,40,b)*(1-ss(43,47,b))).lerp(B,ss(46,54,b)*.8+ss(100,112,l)*.6).lerp(D,(1-ss(.6,.9,n.getY(i)))*.7).lerp(K,ss(1.05,1.6,y+f*.4)*ss(.35,.75,n.getY(i)));C.set([q.r,q.g,q.b],i*3)}G.setAttribute('color',new T.BufferAttribute(C,3));add(sc,G,new T.MeshStandardMaterial({vertexColors:true,roughness:.95}))}
add(sc,new T.PlaneGeometry(400,400).rotateX(-Math.PI/2),M(0x0a2036,.32,.35),0,0,0);
const sun=gunes(sc,0xffd9a0,3.6,-30,26,-34,60);sc.add(new T.HemisphereLight(0x6f8fd0,0x1a1208,.55));sun.target.position.set(0,0,-2);
// rota
const SH=[["CHANG'AN",108.94,34.27],['DUNHUANG',94.66,40.14],['KAŞGAR',75.99,39.47],['SEMERKANT',66.97,39.65],['MERV',62.18,37.66],['REY',51.43,35.6],['TEBRİZ',46.29,38.08],['İSTANBUL',28.97,41.01]];
const ARA=[SH[0],[0,103.8,36.1],[0,98.5,39.6],SH[1],[0,89.2,42.9],[0,80.3,41.2],SH[2],[0,72.8,40.5],SH[3],SH[4],[0,57,36.6],SH[5],SH[6],[0,41.3,39.9],[0,35.5,39.7],SH[7]];
const eg=new T.CatmullRomCurve3(ARA.map(a=>V(X(a[1]),0,Z(a[2]))),false,'centripetal'),N=500,PT=eg.getSpacedPoints(N).map(p=>{const l=p.x/KX+70,b=36-p.z;let y=0;for(const[a,d]of[[0,0],[.4,0],[-.4,0],[0,.4],[0,-.4]])y=Math.max(y,yuk(l+a,b+d));return p.setY(y)});
for(let k=0;k<4;k++)for(let i=1;i<N;i++)PT[i].y=Math.max(PT[i].y*.0+(PT[i-1].y+PT[i].y+PT[i+1].y)/3,.12);PT.forEach(p=>p.y+=.16);
const rad=x=>x*Math.PI/180;let km=0;for(let i=1;i<ARA.length;i++){const[,a,b]=ARA[i-1],[,d,e]=ARA[i],h=Math.sin(rad(e-b)/2)**2+Math.cos(rad(b))*Math.cos(rad(e))*Math.sin(rad(d-a)/2)**2;km+=12742*Math.asin(Math.sqrt(h))}
const alt=new T.CatmullRomCurve3(PT),tg=new T.TubeGeometry(alt,N,.1,8),yol=add(sc,tg,new T.MeshBasicMaterial({color:new T.Color(1.9,.95,.2)}));yol.castShadow=yol.receiveShadow=false;
const bas_=add(sc,new T.SphereGeometry(.24,20,14),new T.MeshBasicMaterial({color:new T.Color(3,2,.8)}));bas_.castShadow=false;const isik=new T.PointLight(0xffb24a,16,9,1.6);sc.add(isik);
const yer=SH.map(([,l,b])=>{let e=1e9,k=0;PT.forEach((p,i)=>{const d=Math.hypot(p.x-X(l),p.z-Z(b));if(d<e){e=d;k=i}});return Math.min(k/N,.966)});
const pin=SH.map((s,i)=>{const g=new T.Group(),p=PT[Math.round(yer[i]*N)];g.position.copy(p);sc.add(g);const m=new T.MeshBasicMaterial({color:new T.Color(2,1.3,.5)});add(g,new T.CylinderGeometry(.035,.035,1.5,8),m,0,.75,0).castShadow=false;add(g,new T.SphereGeometry(.17,16,12),m,0,1.55,0).castShadow=false;const h=add(g,new T.TorusGeometry(.5,.045,8,40).rotateX(Math.PI/2),m,0,.05,0);h.castShadow=false;return g});
// toz
const r=rng(5),tz=new Float32Array(900*3);for(let i=0;i<900;i++)tz.set([(r()-.5)*90,.6+r()*9,(r()-.5)*40],i*3);const tG=new T.BufferGeometry();tG.setAttribute('position',new T.BufferAttribute(tz,3));const toz=new T.Points(tG,new T.PointsMaterial({color:0xffcf8a,size:.09,transparent:true,opacity:.5}));sc.add(toz);
const ilerle=t=>{const u=cl((t-.9)/7.3);return u<.5?2*u*u*.96+u*.04:(1-2*(1-u)*(1-u))*.96+u*.04};
const nok=u=>alt.getPoint(cl(u));
export function kare(t){const u=ilerle(t),p=nok(u);tg.setDrawRange(0,Math.floor(u*N)*8*6);bas_.position.copy(p);bas_.scale.setScalar(1+.15*Math.sin(t*9));isik.position.copy(p).add(V(0,1.2,0));toz.position.x=-t*.35;
  pin.forEach((g,i)=>{const a=ss(yer[i]-.004,yer[i]+.035,u+(i==0?.05:0));g.visible=a>0;g.scale.setScalar(Math.max(.001,a*(1+.35*Math.sin(a*3.14))))});
  // baş noktayı yumuşak izler, sonda bütün yol görünür
  const f=V(0,0,0);let w=0;for(let k=-6;k<=6;k++){const q=nok(ilerle(t+k*.09)),g=Math.exp(-k*k/14);f.addScaledVector(q,g);w+=g}f.divideScalar(w);f.y=.6;
  const s=ss(7.2,10.2,t),b=1-ss(0,2.2,t),C1=f.clone().add(V(11+b*7,8.5+b*7,5.5-b*2)),H1=f.clone().add(V(-4.2,0,-.8)),C2=V(56,66,1.5),H2=V(-5.5,0,-3);
  cam.position.lerpVectors(C1,C2,s);cam.lookAt(V().lerpVectors(H1,H2,s));cam.fov=lerp(36,37,s);cam.updateProjectionMatrix();cam.updateMatrixWorld();sc.fog.near=lerp(24,70,s);sc.fog.far=lerp(75,190,s);
  bas(E,.75);
  SH.forEach(([n],i)=>{const on=ss(yer[i],yer[i]+.03,u+(i==0?.05:0)),uz=lerp(1-ss(.13,.2,Math.abs(yer[i]-u)),[0,2,3,5,7].includes(i)?1:0,s);etiket(n,pin[i].position.clone().add(V(0,1.7,0)),cam,on*uz,{z:lerp(44,34,s)})});
  const a=ss(.2,.8,t);yaz('TARİHÎ',W/2,205,46,{a,c:'#d9b36a',ara:22,w:600});yaz('İPEK YOLU',W/2,290,112,{a,c:'#ffe7b0',w:900});
  const ka=ss(7.6,9,t);yaz('≈ '+(Math.round(u*km/50)*50).toLocaleString('tr-TR')+' km',W/2,1610,84,{a:ss(.9,1.3,t),c:'#ffd27a',w:900});yaz("Chang'an'dan İstanbul'a",W/2,1700,40,{a:ss(8.3,8.9,t),c:'#e9e2d2',w:600});
  const k=1-ss(0,.4,t);if(k>0){g2.fillStyle=`rgba(0,0,0,${k})`;g2.fillRect(0,0,W,H)}}
