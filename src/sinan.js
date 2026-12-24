import{T,V,W,H,cl,ss,lerp,fbm,M,add,cv,kur,gunes,yaz,etiket,altyazi,bas,ver,g2,io,rng,kam}from'./ortak.js';
export{ver};export const SURE=13.6;const KEL=(await(await fetch('kelime.json')).json()).sinan.kel,B0=.3;
const E=kur({fov:38,bloom:.35,esik:1,env:.3,poz:1.08}),{sc,cam}=E,r=rng(11),PI=Math.PI;
// gök: gün batımı
sc.background=cv(16,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);[[0,'#1b2a55'],[.4,'#6a5a86'],[.62,'#e09a6a'],[.75,'#f6c88a'],[1,'#8a6a58']].forEach(a=>g.addColorStop(...a));c.fillStyle=g;c.fillRect(0,0,w,h)});sc.fog=new T.Fog(0xcf9a78,90,260);
const sun=gunes(sc,0xffd2a0,3.4,40,42,46,34);sc.add(new T.HemisphereLight(0xb9c6ff,0x7a5a40,.9));
const tas=(a,b,n=9)=>cv(512,512,(c,w,h)=>{c.fillStyle=a;c.fillRect(0,0,w,h);for(let j=0;j<n;j++)for(let i=-1;i<7;i++){c.fillStyle=`hsla(${32+r()*10},${20+r()*14}%,${58+r()*18}%,.75)`;c.fillRect(i*w/6+(j%2)*w/12+2,j*h/n+2,w/6-4,h/n-4)}for(let i=0;i<2500;i++){c.fillStyle=`rgba(${r()<.5?'60,40,25':'255,240,215'},${r()*.09})`;c.fillRect(r()*w,r()*h,3,3)}});
const tek=(t,x,y)=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(x,y);return t};
const TAS=new T.MeshStandardMaterial({map:tek(tas('#a08c70'),6,3),roughness:.95,side:T.DoubleSide}),KES=new T.MeshStandardMaterial({map:tek(tas('#7d5a40',0,8),.16,.16),color:0xffe2c4,roughness:1,side:T.DoubleSide});
const KUR=new T.MeshStandardMaterial({color:0x76838f,roughness:.42,metalness:.55,side:T.DoubleSide,map:tek(cv(256,64,c=>{c.fillStyle='#fff';c.fillRect(0,0,256,64);c.fillStyle='#b9c0c8';c.fillRect(0,0,14,64)}),40,1)});
// iç yüz: kalem işi bezeme
const BEZ=cv(2048,1024,(c,w,h)=>{c.fillStyle='#f1e4c8';c.fillRect(0,0,w,h);const n=24;for(let i=0;i<n;i++){const x=(i+.5)*w/n;c.save();c.translate(x,0);for(const[y,k,q]of[[150,1.1,'#a8322c'],[360,1.3,'#1f5f86'],[600,1.25,'#a8322c'],[850,1,'#1f7a72']]){c.save();c.translate(i%2?0:0,y);c.scale(k,k*1.35);c.fillStyle=q;c.beginPath();c.moveTo(0,-46);c.bezierCurveTo(30,-20,30,20,0,46);c.bezierCurveTo(-30,20,-30,-20,0,-46);c.fill();c.fillStyle='#e9c25a';c.beginPath();c.moveTo(0,-26);c.bezierCurveTo(14,-10,14,10,0,26);c.bezierCurveTo(-14,10,-14,-10,0,-26);c.fill();c.restore()}c.strokeStyle='#c49a45';c.lineWidth=4;c.beginPath();c.moveTo(w/n/2,0);c.lineTo(w/n/2,h);c.stroke();c.restore()}for(const y of[40,250,480,730,980]){c.fillStyle='#1f5f86';c.fillRect(0,y-9,w,18);c.fillStyle='#e9c25a';c.fillRect(0,y-13,w,4);c.fillRect(0,y+9,w,4)}});
const IC=new T.MeshStandardMaterial({map:BEZ,roughness:.9,side:T.DoubleSide});
const R=10,Y=13,K=1.5; // iç yarıçap, kubbe başlangıcı, duvar kalınlığı
const yay=(R,n=30)=>[...Array(n+1)].map((_,i)=>{const a=i/n*PI/2;return new T.Vector2(Math.max(.001,R*Math.cos(a)),Y+R*Math.sin(a))});
const icP=[new T.Vector2(R,0),new T.Vector2(R,Y*.5),...yay(R)],disK=yay(R+K),disD=[new T.Vector2(R+K+.5,0),new T.Vector2(R+K+.5,Y-3.2),new T.Vector2(R+K+.9,Y-3),new T.Vector2(R+K+.9,Y-2.6),new T.Vector2(R+K+.25,Y-2.5),new T.Vector2(R+K+.25,Y-.3),new T.Vector2(R+K+.6,Y-.2),new T.Vector2(R+K+.6,Y+.15),new T.Vector2(R+K,Y+.2)];
const kesG=new T.ShapeGeometry(new T.Shape([...icP,...[...disD,...disK].reverse()]),1);
const CAMI=new T.Group();sc.add(CAMI);const kabuk=[0,1,2].map(i=>add(CAMI,new T.BufferGeometry(),[IC,KUR,TAS][i])),kes=[0,1].map(()=>add(CAMI,kesG,KES));
// kesit her zaman +z yönüne açılır: açı aralığı [a, 2pi-a]
const ac=a=>{[icP,disK,disD].forEach((p,i)=>{kabuk[i].geometry.dispose();kabuk[i].geometry=new T.LatheGeometry(p,96,a,2*PI-2*a)});kes.forEach((k,i)=>{k.rotation.y=(i?-1:1)*a-PI/2;k.visible=a>.01})};
const kut=(ph,rr,y)=>V(Math.sin(ph)*rr,y,Math.cos(ph)*rr);
// kasnak pencereleri
const PEN=[];const camM=new T.MeshBasicMaterial({color:new T.Color(1.2,.85,.45),side:T.DoubleSide}),kem=(()=>{const s=new T.Shape();s.moveTo(-.55,0);s.lineTo(.55,0);s.lineTo(.55,1.3);s.absarc(0,1.3,.55,0,PI);s.lineTo(-.55,0);return new T.ShapeGeometry(s,10)})();
for(let i=0;i<24;i++){const ph=(i+.5)/24*2*PI;for(const[rr,o,y,sc_]of[[R-.03,PI,Y-2.4,1],[R+K+.29,0,Y-2.3,.95],[R-.03,PI,4.2,1.6],[R+K+.54,0,4.2,1.6]]){if(sc_>1&&i%2)continue;const m=add(CAMI,kem,camM);m.position.copy(kut(ph,rr,y));m.rotation.y=ph+o;m.scale.setScalar(sc_);m.castShadow=m.receiveShadow=false;PEN.push([m,ph])}}
// küpler: ağzı içeri, gövdesi duvarın içinde
const kup=new T.LatheGeometry([[.001,-1.15],[.3,-1.12],[.46,-.85],[.5,-.55],[.4,-.22],[.25,-.08],[.24,.02],[.33,.08],[.33,.13],[.2,.13],[.17,0],[.3,-.25],[.38,-.55],[.33,-.85],[.001,-1]].map(a=>new T.Vector2(...a)),22);
const A1=1.12,KM=()=>new T.MeshStandardMaterial({color:0xc8703c,roughness:.75,side:T.DoubleSide,emissive:0xff9a3c,emissiveIntensity:0}),KP=[];
// kesitteki küp: kil gövde + karanlık boşluk, kesit yüzüne yapışık
const pr=L=>{const c=new T.CatmullRomCurve3(L.map(a=>V(a[0],a[1],0))).getPoints(40).map(p=>[Math.max(0,p.x),p.y]);return new T.ShapeGeometry(new T.Shape([...c,...c.slice().reverse().map(([x,y])=>[-x,y])].map(a=>new T.Vector2(...a))))};
const kD=pr([[0,-1.35],[.36,-1.3],[.6,-1.0],[.62,-.65],[.44,-.28],[.29,-.1],[.29,.05],[.42,.16],[.4,.22],[.2,.22]]),kI=pr([[0,-1.2],[.28,-1.15],[.47,-.92],[.49,-.65],[.33,-.3],[.18,-.1],[.18,.1],[.24,.24]]);
const kesKup=(i,el)=>{const g=new T.Group(),z=i?-1:1;g.position.set(R*Math.cos(el),Y+R*Math.sin(el),z*.05);g.rotation.z=el+PI/2;kes[i].add(g);const m=new T.MeshStandardMaterial({color:0xc4622e,roughness:.8,side:T.DoubleSide,emissive:0xff8a2c,emissiveIntensity:0}),d=new T.MeshStandardMaterial({color:0x2a140c,roughness:1,side:T.DoubleSide,emissive:0xff9a3c,emissiveIntensity:0});add(g,kD,m);add(g,kI,d,0,0,z*.03);const ph=(i?-1:1)*A1,p=kut(ph,Math.cos(el),Math.sin(el)).multiplyScalar(R).add(V(0,Y,0));KP.push({m:g,ph,el,kesit:1,p,mat:m,ic:d})};
const koy=(ph,el,kesit)=>{if(kesit)return kesKup(ph>0?0:1,el);const m=add(CAMI,kup,KM()),d=kut(ph,Math.cos(el),Math.sin(el));m.position.copy(d).multiplyScalar(R+.02).add(V(0,Y,0));m.quaternion.setFromUnitVectors(V(0,1,0),d.clone().negate());m.scale.setScalar(1.12);KP.push({m,ph,el,kesit,mat:m.material,p:m.position.clone()})};
for(let j=0;j<6;j++){const el=.2+j*.215;for(const s of[1,-1])koy(s*A1,el,1);const n=Math.max(5,Math.round(18*Math.cos(el)));for(let i=1;i<n;i++)koy(lerp(A1,2*PI-A1,(i+(j%2)*.0)/n),el,0)}
// alem, minareler, yan kubbeler
const ALT=M(0xe3b34a,.3,.9);const alem=add(CAMI,new T.LatheGeometry([[0,0],[.35,.1],[.12,.5],[.4,.9],[.1,1.3],[.25,1.6],[.05,1.9],[0,2.6]].map(a=>new T.Vector2(...a)),16),ALT,0,Y+R+K-.1,0);
const mi=(x,z,h)=>{const g=new T.Group();g.position.set(x,0,z);sc.add(g);const t=M(0xd8c7a6,.9);add(g,new T.CylinderGeometry(1.25,1.4,6,12),t,0,3,0);add(g,new T.CylinderGeometry(.8,.95,h,16),t,0,6+h/2,0);for(const f of[.55,.8])add(g,new T.CylinderGeometry(1.35,.85,.9,16),t,0,6+h*f,0);add(g,new T.ConeGeometry(.95,5,16),KUR,0,8.5+h,0);add(g,new T.SphereGeometry(.2,10,8),ALT,0,11.2+h,0)};
mi(-17,-15,27);mi(17,-15,27);mi(-17,15,21);mi(17,15,21);
for(const[x,z,q]of[[-15,-3,4],[15,-3,4],[-12,-13,3.6],[12,-13,3.6],[0,-19,6]]){add(sc,new T.CylinderGeometry(q+.3,q+.5,8.4,30),TAS,x,4.2,z);add(sc,new T.SphereGeometry(q,36,18,0,2*PI,0,PI/2),KUR,x,8.4,z)}
add(sc,new T.CylinderGeometry(150,150,1,60),M(0x8f7a5e,1),0,-.52,0);add(sc,new T.CylinderGeometry(24,25,.5,60),new T.MeshStandardMaterial({color:0xcbb892,roughness:1}),0,-.2,0);
// uzak şehir
for(let i=0;i<260;i++){const a=r()*2*PI,d=48+r()*85,h=1.5+r()*4;add(sc,new T.BoxGeometry(2+r()*4,h,2+r()*4),M([0xb08a68,0xa3785a,0xc7a27c][i%3],1),Math.sin(a)*d,h/2,Math.cos(a)*d,0,r()*3).castShadow=false}
// iç mekân
const hal=add(CAMI,new T.CircleGeometry(R-.02,72).rotateX(-PI/2),new T.MeshStandardMaterial({roughness:1,map:cv(1024,1024,c=>{c.fillStyle='#8f1f24';c.fillRect(0,0,1024,1024);for(let j=0;j<22;j++)for(let i=0;i<22;i++){c.fillStyle='#b98a3a';c.fillRect(i*47+4,j*47+4,39,2);c.fillStyle='#5e1218';c.beginPath();c.moveTo(i*47+23,j*47+10);c.lineTo(i*47+36,j*47+24);c.lineTo(i*47+23,j*47+40);c.lineTo(i*47+10,j*47+24);c.fill()}})}),0,.08,0);
const av=new T.Group();CAMI.add(av);for(const[rr,n]of[[3.2,16],[1.8,9]]){add(av,new T.TorusGeometry(rr,.06,8,60).rotateX(PI/2),ALT,0,5.6,0);for(let i=0;i<n;i++){const p=kut(i/n*2*PI,rr,5.5);add(av,new T.SphereGeometry(.15,12,8),new T.MeshBasicMaterial({color:new T.Color(3,2,.9)}),p.x,p.y+.2,p.z).castShadow=false}}for(let i=0;i<4;i++){const p=kut(i*PI/2+.4,3.2,5.6);const c=new T.CatmullRomCurve3([p,V(0,10,0),V(0,Y+R,0)]);add(av,new T.TubeGeometry(c,16,.02,5),ALT)}
const ici=new T.PointLight(0xffc27a,40,30,1.5);ici.position.set(0,6.5,0);sc.add(ici);const ic2=new T.PointLight(0xffd9a0,20,26,1.4);ic2.position.set(0,15,2);sc.add(ic2);
const ins=(x,z,ry,k)=>{const g=new T.Group();g.position.set(x,.1,z);g.rotation.y=ry;g.scale.setScalar(k);CAMI.add(g);const q=[0x2f5f6c,0x6b3f2c,0x3f5a3a,0x5a4a72,0x7a6a4a][Math.floor(r()*5)];add(g,new T.SphereGeometry(.42,16,12),M(q,1),0,.28,0).scale.set(1,.7,1.1);add(g,new T.CylinderGeometry(.2,.36,.6,14),M(q,1),0,.65,0);add(g,new T.SphereGeometry(.17,16,12),M(0xd9a679,.8),0,1.1,0);add(g,new T.SphereGeometry(.21,16,10),M(0xf4efe2,1),0,1.24,-.02).scale.y=.72};
for(let j=0;j<4;j++)for(let i=-3-(j>1);i<=3+(j>1);i++)if(Math.hypot(i*1.35,1.8+j*1.5)<8.8)ins(i*1.35+(j%2)*.2,1.8+j*1.5,PI,.95);ins(0,-3.2,0,1.25);
// ses dalgaları
const KAY=V(0,1.7,-3.2),DG=[...Array(9)].map((_,i)=>{const m=new T.Mesh(new T.SphereGeometry(1,64,32,0,2*PI,0,PI*.5),new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{a:{value:0},c:{value:new T.Color(1,.72,.3)}},vertexShader:'varying vec3 n,v,w;void main(){n=normalize(normalMatrix*normal);vec4 p=modelViewMatrix*vec4(position,1.);v=normalize(-p.xyz);w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*p;}',fragmentShader:`varying vec3 n,v,w;uniform float a;uniform vec3 c;void main(){float r=length(w.y>${Y}.?vec3(w.x,w.y-${Y}.,w.z):vec3(w.x,0.,w.z));if(r>${R-.08})discard;float f=pow(1.-abs(dot(normalize(n),normalize(v))),3.5);gl_FragColor=vec4(c*(f*1.3+.03),a*(f*1.1+.03));}`}));m.position.copy(KAY);sc.add(m);return m});
const YANK=KP.filter((k,i)=>k.kesit||i%5==0).map(k=>{const m=new T.Mesh(new T.RingGeometry(.86,1,40),new T.MeshBasicMaterial({color:new T.Color(1.5,.95,.4),transparent:true,depthWrite:false,side:T.DoubleSide}));const d=V(0,Y,0).sub(k.p).normalize();m.quaternion.setFromUnitVectors(V(0,0,1),d);sc.add(m);return{m,k,d}});
const D0=B0+8.12,ark=KP.find(k=>k.kesit&&k.ph>0&&Math.abs(k.el-(.2+2*.215))<.01);
const N1=ark.p.clone();
export function kare(t){const a=lerp(0,A1,ss(B0+2.2,B0+4.3,t));if(Math.abs(a-(kare.a??-1))>1e-5){ac(a);kare.a=a}
  for(const[m,ph]of PEN){const q=Math.min(ph,2*PI-ph);m.visible=q>a+.06}
  for(const k of KP){const q=Math.min(k.ph%(2*PI)<0?-k.ph:k.ph,2*PI-Math.abs(k.ph));const g=k.kesit?ss(B0+4.0,B0+4.6,t+(k.el)*-.3):1;k.m.visible=a>=A1-.02||(!k.kesit&&q>a+.05);k.m.scale.setScalar(k.kesit?Math.max(.01,1.12*g*(1+.25*Math.sin(cl((t-B0-4-k.el*.3)/.7)*PI))):.85);
    let e=k.kesit?.35*io(t,B0+4.9,B0+8,.5):0;if(t>D0){const d=k.p.distanceTo(KAY)/7.5;for(let n=0;n<7;n++){const u=t-D0-n*.62-d;if(u>0)e+=1.3*Math.exp(-u*4)*(k.kesit?1:.8)}}k.mat.emissiveIntensity=Math.min(e*.45,.8);if(k.ic)k.ic.emissiveIntensity=Math.min(Math.max(0,e-.35)*.9,1.1)}
  DG.forEach((m,i)=>{const u=t-D0-i*.62;m.visible=u>0&&u<2.6;m.scale.setScalar(Math.max(.01,u*7.5));m.material.uniforms.a.value=cl(u*6)*(1-ss(1.2,2.6,u))*.95});
  YANK.forEach(({m,k,d})=>{let g=0;const s=k.p.distanceTo(KAY)/7.5;for(let n=0;n<7;n++){const u=(t-D0-n*.62-s)/.6;if(u>0&&u<1){g=1;m.position.copy(k.p).addScaledVector(d,.2+u*1.8);m.scale.setScalar(.35+u*1);m.material.opacity=.75*(1-u)}}m.visible=!!g});
  camM.color.setRGB(1.15,.8,.42);ici.intensity=34*ss(B0+2.2,B0+4,t);ic2.intensity=16*ss(B0+2.2,B0+4,t);
  const n=N1;kam(cam,[[0,[34,20,58],[0,15.5,0],42],[B0+2.2,[18,20,56],[0,14.5,0],40],[B0+4.6,[1,17,40],[0,13,0],40],[B0+5.7,[n.x-4.5,n.y+.6,n.z+8.2],[n.x+.2,n.y,n.z],36],[B0+7.7,[n.x-3.6,n.y+.3,n.z+6.8],[n.x+.2,n.y+.1,n.z],35],[D0+1.1,[0,13.5,40],[0,11.6,0],41],[SURE,[-3,15.5,46],[0,12.2,0],41]],t);
  sc.fog.near=70;bas(E,.6);
  yaz('BOŞ KÜP',W/2,360,86,{a:io(t,B0+5.7,B0+7.9),c:'#ffd9a0',w:900});yaz('ağzı içeri bakar',W/2,446,46,{a:io(t,B0+6,B0+7.9),w:600});
  const s=io(t,0,B0+3.6,.3);yaz('SÜLEYMANİYE',W/2,250,100,{a:s,c:'#ffe7b0',w:900});yaz('1557 · MİMAR SİNAN',W/2,340,44,{a:s,w:600,ara:4});
  altyazi([{t:B0,kel:KEL}],t);const k=1-ss(0,.3,t);if(k>0){g2.fillStyle=`rgba(0,0,0,${k})`;g2.fillRect(0,0,W,H)}}
