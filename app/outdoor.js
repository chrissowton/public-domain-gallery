// Outdoor gallery settings for the 3D walk-through (the forest glade styles).
// Loaded by index.html; engine() calls GMOutdoor(E) once and uses the returned object only for styles with `outdoor` set in STY.
// An outdoor room keeps the indoor room's plan (same picture positions, same doorways, same walking limits),
// but has no walls or ceiling: pictures stand on easels and timber boards, a rail fence marks the edge,
// and a forest (instanced trunks, crowns and undergrowth) with a photographic sky stands beyond it.
// Assets (all CC0, see textures/CREDITS.txt): Poly Haven skies in sky/ and env/, ambientCG ground, bark and plank sets in textures/.
(function(){
"use strict";
// fog: [colour, near, far]; hemi: [sky, ground, strength]; sun: [colour, strength, direction]; haze: [bottom, top] of the horizon haze band, as a fraction of the sky radius
const KINDS={
 misty:{sky:"misty_pines",yaw:2.2,skyTint:"#f2f2f2",fog:["#c3c9c6",7,52],haze:[-.16,.1],hemi:["#eef2f4","#6f6a55",.5],sun:["#fff3df",.3,[-.5,1,.35]],
  ground:{set:"Ground068",tile:3.4,base:"#5d5140",tint:"#b9b6a6",ns:1.1},patch:"#3a2c20",bark:"#a59a8c",wood:"#b9ad9c",
  trees:[["pine",1]],gap:5.4,reach:52,under:[["fern",.75],["grass",.25]],rocks:.05,rockCol:"#8d8f86"},
 snow:{sky:"snowy_forest_path_01",yaw:-.35,skyTint:"#ffffff",fog:["#b9c6d8",14,85],haze:[-.16,.02],hemi:["#cfe0f6","#9fb0c8",.55],sun:["#fff0d8",.9,[.55,.8,.5]],
  ground:{set:"Snow006",tile:4.5,base:"#dfe6ee",tint:"#f4f7fb",ns:.9},patch:"#8fa0b8",bark:"#5d5752",wood:"#a59c90",
  trees:[["bare",.6],["fir",.4]],gap:4.8,reach:70,under:[["mound",.8],["drygrass",.2]],rocks:.03,rockCol:"#c9d0d8",flakes:1},
 jungle:{sky:"rainforest_trail",yaw:1.2,skyTint:"#f4f4f4",fog:["#8f9a78",9,58],haze:[-.16,.03],hemi:["#e9f2d2","#5d6040",.75],sun:["#fff4d2",.6,[.3,1,-.4]],
  ground:{set:"Ground078",tile:3.2,base:"#5a4a34",tint:"#a79f8f",ns:1},patch:"#2c2418",bark:"#8a8672",wood:"#a89a84",
  trees:[["leafy",1]],gap:3.4,reach:46,under:[["bigleaf",.55],["fern",.45]],rocks:.06,rockCol:"#8a8c7c"},
 // tint darkens and gam (>1) deepens the photograph; pillar is the angle in the panorama of something that should sit in a corner of the room, not on a wall
 // photo halls: a whole panorama of a real interior wrapped around each room (pano), turned by yaw so its best end faces down the room
 oldhall:{pano:"old_hall",yaw:0,hemi:["#fff4dc","#6a6050",.45],tint:1},
 metro:{pano:"metro_vijzelgracht",yaw:0,pillar:-2.76,hemi:["#f2f4f6","#77756f",.5],tint:1},
 powerplant:{pano:"peppermint_powerplant",yaw:0,hemi:["#eef2f0","#6a665c",.45],tint:1},
 cloister:{pano:"bellapais_abbey_cloister",yaw:0,hemi:["#fff0d2","#7a6a4c",.42],tint:.8,gam:1.3}
};
window.GMOutdoor=function(E){
 const T=E.THREE,coarse=!!E.coarse,TX={},PH={},SKY={};
 // seeded random numbers, so a gallery's forest is the same every time it is built
 let seed=1;const rnd=(a=1,b)=>{if(b===undefined){b=a;a=0}seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return a+((t^t>>>14)>>>0)/4294967296*(b-a)};
 const pickW=list=>{let r=rnd(list.reduce((a,x)=>a+x[1],0));for(const x of list){if((r-=x[1])<=0)return x[0]}return list[0][0]};
 const cnv=(w,h)=>{const c=document.createElement("canvas");c.width=w;c.height=h;return c};
 const ctex=c=>{const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=Math.min(4,E.aniso);return t};
 const own=m=>{m.userData.own=1;return m};
 // ---------- photographic texture sets ----------
 const loadSet=d=>PH[d]||(PH[d]=Promise.all(["c","n","r"].map((f,i)=>new Promise(res=>E.loader.load(`textures/${d}/${f}.jpg`,t=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=Math.min(8,E.aniso);if(!i)t.encoding=T.sRGBEncoding;res(t)},undefined,()=>res(null))))).then(([c,n,r])=>c?{c,n,r}:null));
 function photo(mat,d,tint,ns){loadSet(d).then(t=>{if(!t||mat.userData.dead)return;mat.map=t.c;if(t.n){mat.normalMap=t.n;mat.normalScale=new T.Vector2(ns||1,ns||1)}if(t.r){mat.roughnessMap=t.r;mat.roughness=1}mat.color.set(tint||"#ffffff");mat.needsUpdate=true});return mat}
 // ---------- drawn textures for foliage cards (no downloads) ----------
 function hsl(h,s,l,a){return`hsla(${h},${s}%,${l}%,${a===undefined?1:a})`}
 // a frond: a curved midrib with leaflets either side
 function frond(g,x,y,ang,len,bend,hue,lt,wid){let px=x,py=y,a=ang;const n=22;for(let i=0;i<n;i++){const t=i/n,st=len/n;a+=bend/n;const nx=px+Math.sin(a)*st,ny=py-Math.cos(a)*st;g.strokeStyle=hsl(hue,48,lt*.8);g.lineWidth=Math.max(.6,2.2*(1-t));g.beginPath();g.moveTo(px,py);g.lineTo(nx,ny);g.stroke();
   if(i>1){const ll=wid*Math.sin(Math.PI*Math.min(1,t*1.15+.08))*(1-t*.35);for(const s of [-1,1]){const la=a+s*1.15;g.strokeStyle=hsl(hue+rnd(-8,8),rnd(42,60),lt*rnd(.85,1.2));g.lineWidth=Math.max(1,3.2*(1-t));g.beginPath();g.moveTo(nx,ny);g.lineTo(nx+Math.sin(la)*ll,ny-Math.cos(la)*ll);g.stroke()}}px=nx;py=ny}}
 function fernTex(){if(TX.fern)return TX.fern;const c=cnv(256,256),g=c.getContext("2d");g.lineCap="round";for(let i=0;i<11;i++){const a=(i/10-.5)*2.3+rnd(-.1,.1);frond(g,128+rnd(-8,8),252,a,rnd(150,215),a*.55,rnd(88,118),rnd(26,40),rnd(13,20))}return TX.fern=ctex(c)}
 function bladeTex(key,hue,sat,l0,l1){if(TX[key])return TX[key];const c=cnv(256,256),g=c.getContext("2d");g.lineCap="round";for(let i=0;i<70;i++){const x=128+rnd(-46,46),a=rnd(-.75,.75),len=rnd(90,235),bx=x+Math.sin(a)*len,by=252-Math.cos(a)*len;g.strokeStyle=hsl(hue+rnd(-10,10),sat+rnd(-8,8),rnd(l0,l1));g.lineWidth=rnd(1.5,3.6);g.beginPath();g.moveTo(x,254);g.quadraticCurveTo(x+Math.sin(a)*len*.3,252-len*.62,bx+rnd(-18,18),by);g.stroke()}return TX[key]=ctex(c)}
 // broad tropical leaves on arching stalks
 function bigleafTex(){if(TX.bigleaf)return TX.bigleaf;const c=cnv(256,256),g=c.getContext("2d");g.lineCap="round";for(let i=0;i<9;i++){const a=(i/8-.5)*2.1+rnd(-.12,.12),len=rnd(110,190),ex=128+Math.sin(a)*len,ey=250-Math.cos(a)*len,hue=rnd(92,128),lt=rnd(22,36);
   g.strokeStyle=hsl(hue,40,lt*.7);g.lineWidth=3;g.beginPath();g.moveTo(128,254);g.quadraticCurveTo(128+Math.sin(a)*len*.2,250-len*.7,ex,ey);g.stroke();
   g.save();g.translate(ex,ey);g.rotate(a*1.25);const L=rnd(52,84),W=L*rnd(.36,.5);g.fillStyle=hsl(hue,rnd(44,58),lt);g.beginPath();g.moveTo(0,L*.25);g.bezierCurveTo(W,L*.1,W*.8,-L*.6,0,-L*.78);g.bezierCurveTo(-W*.8,-L*.6,-W,L*.1,0,L*.25);g.fill();g.strokeStyle=hsl(hue,40,lt*1.5,.7);g.lineWidth=1.4;g.beginPath();g.moveTo(0,L*.25);g.lineTo(0,-L*.74);for(let k=1;k<6;k++){const yy=L*.2-k*L*.15;g.moveTo(0,yy);g.lineTo(W*.6,yy-L*.12);g.moveTo(0,yy);g.lineTo(-W*.6,yy-L*.12)}g.stroke();g.restore()}return TX.bigleaf=ctex(c)}
 // the underside of a pine's flat crown: boughs radiating from the trunk (v runs from the trunk at the top to the tips at the bottom)
 function boughTex(){if(TX.bough)return TX.bough;const c=cnv(512,256),g=c.getContext("2d");g.lineCap="round";const n=11;for(let i=0;i<n;i++){const x0=(i+.5)/n*512+rnd(-8,8);let x=x0,y=0;const len=rnd(205,252);
   for(let s=0;s<34;s++){const t=s/34,ny=y+len/34,nx=x+rnd(-2.4,2.4);g.strokeStyle=hsl(28,22,rnd(13,19));g.lineWidth=Math.max(1,5*(1-t));g.beginPath();g.moveTo(x,y);g.lineTo(nx,ny);g.stroke();
    if(s>5){const tuft=6+22*Math.min(1,t*1.6);for(let k=0;k<7;k++){const a=rnd(0,6.28),l=rnd(.4,1)*tuft;g.strokeStyle=hsl(rnd(96,128),rnd(18,34),rnd(15,30),.95);g.lineWidth=rnd(1.2,2.6);g.beginPath();g.moveTo(nx,ny);g.lineTo(nx+Math.cos(a)*l,ny+Math.sin(a)*l*.8);g.stroke()}}x=nx;y=ny}}
  const t=ctex(c);t.wrapS=T.RepeatWrapping;return TX.bough=t}
 // one tier of a snow-laden fir: snow on top, dark needles hanging below
 function firTex(){if(TX.fir)return TX.fir;const c=cnv(256,128),g=c.getContext("2d");
  for(let x=0;x<256;x+=3){const d=rnd(.55,1),h=128*d;const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,"#f6f9fd");gr.addColorStop(.42,"#e6edf6");gr.addColorStop(.6,hsl(150,22,24));gr.addColorStop(1,hsl(150,26,13));g.fillStyle=gr;g.fillRect(x,0,3.4,h)}
  for(let i=0;i<70;i++){g.fillStyle=`rgba(244,248,253,${rnd(.35,.8)})`;g.beginPath();g.ellipse(rnd(0,256),rnd(48,96),rnd(3,8),rnd(5,14),0,0,7);g.fill()}
  const t=ctex(c);t.wrapS=T.RepeatWrapping;return TX.fir=t}
 // a bare winter crown, with a line of snow along the top of each branch
 function bareTex(){if(TX.bare)return TX.bare;const c=cnv(512,512),g=c.getContext("2d");g.lineCap="round";
  const br=(x,y,a,len,w,d)=>{const ex=x+Math.sin(a)*len,ey=y-Math.cos(a)*len,mx=(x+ex)/2+rnd(-len,len)*.12,my=(y+ey)/2;g.strokeStyle=hsl(25,rnd(8,16),rnd(14,22));g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(mx,my,ex,ey);g.stroke();
   if(w>1.6&&Math.abs(Math.sin(a))>.35){g.strokeStyle="rgba(244,248,253,.9)";g.lineWidth=Math.max(1,w*.42);g.beginPath();g.moveTo(x,y-w*.45);g.quadraticCurveTo(mx,my-w*.45,ex,ey-w*.45);g.stroke()}
   if(d>0){const k=d>3?2:rnd()<.6?3:2;for(let i=0;i<k;i++)br(ex,ey,a+rnd(-.75,.75),len*rnd(.62,.8),w*.62,d-1)}};
  br(256,512,0,118,15,6);return TX.bare=ctex(c)}
 // a clump of broad leaves for a rainforest crown
 function clumpTex(){if(TX.clump)return TX.clump;const c=cnv(512,512),g=c.getContext("2d");
  for(let i=0;i<14;i++){const a=rnd(0,6.28),l=rnd(80,230);g.strokeStyle=hsl(30,20,rnd(14,22));g.lineWidth=rnd(2,6);g.beginPath();g.moveTo(256,300);g.quadraticCurveTo(256+Math.cos(a)*l*.4,300+Math.sin(a)*l*.2-40,256+Math.cos(a)*l,256+Math.sin(a)*l*.8);g.stroke()}
  for(let i=0;i<1500;i++){const a=rnd(0,6.28),r=Math.sqrt(rnd())*236,x=256+Math.cos(a)*r,y=256+Math.sin(a)*r*.86,up=1-(y/512);g.save();g.translate(x,y);g.rotate(rnd(0,6.28));g.fillStyle=hsl(rnd(78,122),rnd(28,48),rnd(11,22)+up*20);g.beginPath();g.ellipse(0,0,rnd(7,16),rnd(3,6.5),0,0,7);g.fill();g.restore()}
  return TX.clump=ctex(c)}
 const dotTex=()=>{if(TX.dot)return TX.dot;const c=cnv(32,32),g=c.getContext("2d"),r=g.createRadialGradient(16,16,1,16,16,15);r.addColorStop(0,"rgba(255,255,255,1)");r.addColorStop(1,"rgba(255,255,255,0)");g.fillStyle=r;g.fillRect(0,0,32,32);return TX.dot=new T.CanvasTexture(c)};
 function gradA(key,stops,horiz){if(TX[key])return TX[key];const c=horiz?cnv(64,4):cnv(4,64),g=c.getContext("2d"),r=horiz?g.createLinearGradient(0,0,64,0):g.createLinearGradient(0,0,0,64);stops.forEach(([o,a])=>{const v=Math.round(a*255);r.addColorStop(o,`rgb(${v},${v},${v})`)});g.fillStyle=r;g.fillRect(0,0,c.width,c.height);return TX[key]=new T.CanvasTexture(c)}
 // a soft-edged, slightly uneven patch: the worn ground of a clearing
 function patchTex(){if(TX.patch)return TX.patch;const c=cnv(128,128),g=c.getContext("2d");g.fillStyle="#000";g.fillRect(0,0,128,128);g.fillStyle="#fff";g.filter="blur(7px)";g.beginPath();g.moveTo(14,16);for(let i=0;i<=40;i++){const t=i/40*Math.PI*2,sx=Math.sign(Math.cos(t))*Math.pow(Math.abs(Math.cos(t)),.35),sy=Math.sign(Math.sin(t))*Math.pow(Math.abs(Math.sin(t)),.35);g.lineTo(64+sx*(50+rnd(-3,3)),64+sy*(52+rnd(-3,3)))}g.closePath();g.fill();g.filter="none";return TX.patch=new T.CanvasTexture(c)}
 // ---------- one merged mesh per room for all its timber, so a room costs a few draw calls ----------
 const UP=new T.Vector3(0,1,0);
 function batch(){const P=[],N=[],U=[],I=[];let n=0;
  const put=(g,m)=>{g.applyMatrix4(m);const p=g.attributes.position.array,nn=g.attributes.normal.array,u=g.attributes.uv.array,ix=g.index.array;for(let i=0;i<p.length;i++){P.push(p[i]);N.push(nn[i])}for(let i=0;i<u.length;i++)U.push(u[i]);for(let i=0;i<ix.length;i++)I.push(ix[i]+n);n+=p.length/3;g.dispose()};
  const M=new T.Matrix4(),M2=new T.Matrix4(),Q=new T.Quaternion(),S1=new T.Vector3(1,1,1),tile=1.5;
  const api={n:()=>n,
   // a box; `grain` 1 runs the wood grain along the height (posts), 0 along the width (boards)
   box(w,h,d,x,y,z,fm,grain,rot){const g=new T.BoxGeometry(w,h,d),a=g.attributes.uv,f=[[d,h],[d,h],[w,d],[w,d],[w,h],[w,h]];for(let i=0;i<a.count;i++){const q=f[Math.floor(i/4)],u=a.getX(i)*q[0]/tile,v=a.getY(i)*q[1]/tile;if(grain)a.setXY(i,v,u);else a.setXY(i,u,v)}
    M.compose(new T.Vector3(x,y,z),rot||Q.identity(),S1);if(fm)M.premultiply(fm);put(g,M)},
   // a square timber from a to b
   beam(a,b,w,d,fm){const va=new T.Vector3(...a),vb=new T.Vector3(...b),dir=vb.clone().sub(va),len=dir.length();const q=new T.Quaternion().setFromUnitVectors(UP,dir.normalize());const mid=va.add(vb).multiplyScalar(.5);api.box(w,len,d,mid.x,mid.y,mid.z,fm,1,q)},
   // a round post standing at x,z
   post(r,h,x,z,fm,y0){const g=new T.CylinderGeometry(r*.88,r,h,8,1),a=g.attributes.uv;for(let i=0;i<a.count;i++)a.setXY(i,a.getY(i)*h/tile,a.getX(i)*r*6.3/tile);M.makeTranslation(x,(y0||0)+h/2,z);if(fm)M.premultiply(fm);put(g,M)},
   mesh(mat){if(!n)return null;const g=new T.BufferGeometry();g.setAttribute("position",new T.Float32BufferAttribute(P,3));g.setAttribute("normal",new T.Float32BufferAttribute(N,3));g.setAttribute("uv",new T.Float32BufferAttribute(U,2));g.setIndex(I);return new T.Mesh(g,mat)}};
  return api}
 const frameM=(x,z,ry)=>new T.Matrix4().makeRotationY(ry).setPosition(x,0,z);
 // ---------- scene: sky, fog, light, ground ----------
 let cur=null;
 function begin(scene,kind,R,exposure){const K=KINDS[kind]||KINDS.misty;seed=0x9e3779b9^(kind.length*7919);
  if(K.pano){scene.add(new T.HemisphereLight(new T.Color(K.hemi[0]),new T.Color(K.hemi[1]),K.hemi[2]));cur={K,kind,scene,sky:null,flakes:null,t:0};return K}
  const fogC=new T.Color(K.fog[0]);scene.background=fogC.clone();scene.fog=new T.Fog(fogC.getHex(),K.fog[1],K.fog[2]);
  scene.add(new T.HemisphereLight(new T.Color(K.hemi[0]),new T.Color(K.hemi[1]),K.hemi[2]));
  const sun=new T.DirectionalLight(new T.Color(K.sun[0]),K.sun[1]);sun.position.set(K.sun[2][0],K.sun[2][1],K.sun[2][2]).multiplyScalar(40);scene.add(sun);
  // the sky: the upper part of a Poly Haven panorama on a dome that travels with the visitor, with a band of haze where it meets the ground
  const RAD=130,g=new T.Group(),KEEP=.535;g.renderOrder=-20;
  const sg=new T.SphereGeometry(RAD,48,14,0,Math.PI*2,0,Math.PI*KEEP);sg.scale(-1,1,1);
  const sm=own(new T.MeshBasicMaterial({color:fogC.clone(),fog:false,depthWrite:false,toneMapped:false}));const dome=new T.Mesh(sg,sm);dome.rotation.y=K.yaw;dome.renderOrder=-20;g.add(dome);
  const file=`sky/${K.sky}${coarse?"_2k":""}.jpg`,sc=scene;
  const useSky=t=>{if(!t||sm.userData.dead)return;sm.map=t;sm.color.set(K.skyTint);sm.needsUpdate=true};
  if(SKY[file]&&SKY[file].isTexture)useSky(SKY[file]);else{SKY[file]=SKY[file]||new Promise(res=>E.loader.load(file,t=>{t.encoding=T.sRGBEncoding;t.generateMipmaps=false;t.minFilter=T.LinearFilter;SKY[file]=t;res(t)},undefined,()=>{SKY[file]=null;res(null)}));SKY[file].then(useSky)}
  const hz0=K.haze[0]*RAD,hz1=K.haze[1]*RAD,hg=new T.CylinderGeometry(RAD*.97,RAD*.97,hz1-hz0,48,1,true),zero=-hz0/(hz1-hz0);
  const hm=own(new T.MeshBasicMaterial({color:fogC.clone(),alphaMap:gradA("hz"+zero.toFixed(2),[[0,0],[Math.max(.02,1-zero),1],[1,1]]),transparent:true,side:T.BackSide,fog:false,depthWrite:false}));
  const haze=new T.Mesh(hg,hm);haze.position.y=(hz0+hz1)/2;haze.renderOrder=-19;g.add(haze);
  // below the dome's lower edge only the ground is ever seen; a plain disc in the fog colour closes the gap
  const fl=new T.Mesh(new T.CircleGeometry(RAD,24),own(new T.MeshBasicMaterial({color:fogC.clone(),fog:false,depthWrite:false})));fl.rotation.x=-Math.PI/2;fl.position.y=hz0+.5;fl.renderOrder=-21;g.add(fl);
  scene.add(g);
  cur={K,kind,scene,sky:g,flakes:null,t:0};return K}
 // the forest floor, the trees and the undergrowth around the rooms. dist(X,Z) = metres from the nearest room (0 inside one); box = [minX,minZ,maxX,maxZ] of the rooms
 function finish(scene,dist,box){if(!cur||cur.K.pano)return;const K=cur.K,reach=K.reach*(coarse?.8:1);
  const cx=(box[0]+box[2])/2,cz=(box[1]+box[3])/2,rad=Math.hypot(box[2]-box[0],box[3]-box[1])/2+K.fog[2]+30;
  {const G=K.ground,gm=own(E.std({color:G.base,roughness:.95,metalness:0,envMapIntensity:.35}));photo(gm,G.set,G.tint,G.ns);
   const gg=new T.CircleGeometry(rad,40),a=gg.attributes.uv;for(let i=0;i<a.count;i++)a.setXY(i,(a.getX(i)-.5)*2*rad/G.tile,(a.getY(i)-.5)*2*rad/G.tile);
   const m=new T.Mesh(gg,gm);m.rotation.x=-Math.PI/2;m.position.set(cx,-.015,cz);scene.add(m)}
  // where things stand
  const trees=[],under=[],rocks=[];
  {const gp=K.gap*(coarse?1.25:1);for(let x=box[0]-reach;x<box[2]+reach;x+=gp)for(let z=box[1]-reach;z<box[3]+reach;z+=gp){const X=x+rnd(-.42,.42)*gp,Z=z+rnd(-.42,.42)*gp,d=dist(X,Z);if(d<1.7||d>reach)continue;if(rnd()>(d<reach*.45?1:1-(d-reach*.45)/(reach*.55)*.7))continue;trees.push([X,Z,d,pickW(K.trees)])}}
  {const gp=coarse?1.5:1.15,far=coarse?11:15;for(let x=box[0]-far;x<box[2]+far;x+=gp)for(let z=box[1]-far;z<box[3]+far;z+=gp){const X=x+rnd(-.5,.5)*gp,Z=z+rnd(-.5,.5)*gp,d=dist(X,Z);if(d<.75||d>far)continue;if(rnd()>.92-d/far*.62)continue;
    if(trees.some(t=>(t[0]-X)**2+(t[1]-Z)**2<.5))continue;if(rnd()<K.rocks&&d>1.2)rocks.push([X,Z]);else under.push([X,Z,d,pickW(K.under)])}}
  const M=new T.Matrix4(),Q=new T.Quaternion(),P=new T.Vector3(),S=new T.Vector3(),EU=new T.Euler();
  const CC=new T.Color(),inst=(geo,mat,list,fn,vary)=>{if(!list.length)return;const im=new T.InstancedMesh(geo,mat,list.length);list.forEach((o,i)=>{fn(o);M.compose(P,Q,S);im.setMatrixAt(i,M);if(vary){const v=rnd(1-vary,1);im.setColorAt(i,CC.setRGB(v*rnd(.94,1),v,v*rnd(.9,1)))}});im.instanceMatrix.needsUpdate=true;im.frustumCulled=false;scene.add(im);return im};
  // card geometries: crossed upright planes standing on the ground, and the same with a level plane for crowns seen from below
  const cards=(flat)=>{const p=[],u=[],ix=[];let n=0;const quad=(a,b,c,d)=>{p.push(...a,...b,...c,...d);u.push(0,0,1,0,1,1,0,1);ix.push(n,n+1,n+2,n,n+2,n+3);n+=4};
   for(const an of [0,Math.PI/2]){const cx=Math.cos(an)*.5,sz=Math.sin(an)*.5;quad([-cx,0,-sz],[cx,0,sz],[cx,1,sz],[-cx,1,-sz])}if(flat)quad([-.5,.55,.5],[.5,.55,.5],[.5,.55,-.5],[-.5,.55,-.5]);
   const g=new T.BufferGeometry();g.setAttribute("position",new T.Float32BufferAttribute(p,3));g.setAttribute("uv",new T.Float32BufferAttribute(u,2));g.setIndex(ix);g.computeVertexNormals();return g};
  const cardM=(map,col,at)=>own(new T.MeshBasicMaterial({map,color:col||"#ffffff",alphaTest:at||.4,side:T.DoubleSide}));
  // trunks
  const tg=new T.CylinderGeometry(.62,1,1,7,1,true);tg.translate(0,.5,0);{const a=tg.attributes.uv;for(let i=0;i<a.count;i++)a.setXY(i,a.getX(i)*2,a.getY(i)*7)}
  const bm=own(E.std({color:"#4a4038",roughness:.95,envMapIntensity:.25}));photo(bm,"Bark014",K.bark,1.2);
  const TR=trees.map(([X,Z,d,ty])=>{const s=rnd(.8,1.25);const o=ty==="pine"?{h:rnd(15,21)*s,r:rnd(.2,.3)*s}:ty==="fir"?{h:rnd(1.2,2),r:rnd(.12,.18)}:ty==="bare"?{h:rnd(8,12)*s,r:rnd(.11,.2)*s}:{h:rnd(8,14)*s,r:rnd(.11,.26)*s};
   return Object.assign(o,{X,Z,ty,s,lean:ty==="leafy"?.12:ty==="bare"?.05:.025,ry:rnd(0,6.28),lx:0,lz:0})});
  inst(tg,bm,TR,o=>{o.lx=rnd(-o.lean,o.lean);o.lz=rnd(-o.lean,o.lean);P.set(o.X,-.05,o.Z);EU.set(o.lx,o.ry,o.lz);Q.setFromEuler(EU);S.set(o.r,o.h,o.r)});
  // crowns
  const pines=[],firs=[],bares=[],leafs=[];
  for(const o of TR){// the lean is small enough to ignore when placing the crown
   if(o.ty==="pine"){const n=5;for(let j=0;j<n;j++)pines.push({X:o.X,Z:o.Z,y:o.h*(.7+.075*j),r:(3.6-.62*j)*o.s*rnd(.85,1.15),ry:rnd(0,6.28)})}
   else if(o.ty==="fir"){const n=6,H=rnd(6,10)*o.s,R=H*.3;for(let j=0;j<n;j++){const f=j/n;firs.push({X:o.X,Z:o.Z,y:.9+H*f*.86,r:R*(1-f*.84),h:H*.3*(1-f*.4),ry:rnd(0,6.28)})}}
   else if(o.ty==="bare")bares.push({X:o.X,Z:o.Z,y:o.h*.42,s:o.h*rnd(.8,1),ry:o.ry});
   else{leafs.push({X:o.X,Z:o.Z,y:o.h*.5,s:o.h*rnd(.62,.85),ry:o.ry});if(rnd()<.5)leafs.push({X:o.X+rnd(-1,1),Z:o.Z+rnd(-1,1),y:o.h*rnd(.18,.3),s:o.h*rnd(.3,.42),ry:rnd(0,6.28)})}}
  if(pines.length){const cg=new T.ConeGeometry(1,.34,11,1,true);inst(cg,cardM(boughTex(),"#c9d2c4",.3),pines,o=>{P.set(o.X,o.y,o.Z);EU.set(0,o.ry,0);Q.setFromEuler(EU);S.set(o.r,o.r*.9,o.r)},.25)}
  if(firs.length){const cg=new T.ConeGeometry(1,1,9,1,true);cg.translate(0,.5,0);{const a=cg.attributes.uv;for(let i=0;i<a.count;i++)a.setX(i,a.getX(i)*3)}inst(cg,cardM(firTex(),"#ffffff",.5),firs,o=>{P.set(o.X,o.y,o.Z);EU.set(0,o.ry,0);Q.setFromEuler(EU);S.set(o.r,o.h,o.r)})}
  if(bares.length)inst(cards(false),cardM(bareTex(),"#b9b2aa",.35),bares,o=>{P.set(o.X,o.y,o.Z);EU.set(0,o.ry,0);Q.setFromEuler(EU);S.set(o.s,o.s,o.s)},.15);
  if(leafs.length)inst(cards(true),cardM(clumpTex(),"#9aa58a",.45),leafs,o=>{P.set(o.X,o.y,o.Z);EU.set(0,o.ry,0);Q.setFromEuler(EU);S.set(o.s,o.s*.8,o.s)},.45);
  // undergrowth, in one instanced mesh per kind
  const UG={fern:[fernTex,"#b9c4ac",.7,1.25],grass:[()=>bladeTex("grass",96,46,24,42),"#c2caae",.45,.9],drygrass:[()=>bladeTex("dry",42,36,38,62),"#e6e2d6",.4,.8],bigleaf:[bigleafTex,"#a9b698",1.1,2.1]};
  for(const k in UG){const list=under.filter(u=>u[3]===k);if(!list.length)continue;const [tx,col,s0,s1]=UG[k];inst(cards(false),cardM(tx(),col,.4),list,o=>{const s=rnd(s0,s1)*(o[2]<1.4?.75:1);P.set(o[0],-.03,o[1]);EU.set(0,rnd(0,6.28),0);Q.setFromEuler(EU);S.set(s*1.15,s,s*1.15)},.3)}
  {const list=under.filter(u=>u[3]==="mound");if(list.length){const sm=own(E.std({color:"#f1f5fa",roughness:.92,envMapIntensity:.5}));inst(new T.SphereGeometry(1,10,4,0,Math.PI*2,0,Math.PI/2),sm,list,o=>{const s=rnd(.6,1.7);P.set(o[0],-.04,o[1]);EU.set(0,rnd(0,6.28),0);Q.setFromEuler(EU);S.set(s,s*rnd(.2,.3),s*rnd(.7,1.1))})}}
  if(rocks.length){const rg=new T.DodecahedronGeometry(1,0),rm=own(E.std({color:"#55564f",roughness:.9,flatShading:true,envMapIntensity:.3}));photo(rm,K.ground.set,K.rockCol,1);inst(rg,rm,rocks,o=>{const s=rnd(.25,.75);P.set(o[0],s*.18,o[1]);EU.set(rnd(0,3),rnd(0,6.28),rnd(0,3));Q.setFromEuler(EU);S.set(s*rnd(.9,1.5),s*rnd(.55,.9),s)})}
  // falling snow: a box of flakes that travels with the visitor
  if(K.flakes&&!matchMedia("(prefers-reduced-motion:reduce)").matches){const n=coarse?260:620,p=new Float32Array(n*3),v=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=rnd(-13,13);p[i*3+1]=rnd(0,11);p[i*3+2]=rnd(-13,13);v[i]=rnd(.45,1.05)}
   const g=new T.BufferGeometry();g.setAttribute("position",new T.BufferAttribute(p,3));const m=own(new T.PointsMaterial({map:dotTex(),color:"#ffffff",size:.07,transparent:true,opacity:.9,depthWrite:false,sizeAttenuation:true}));
   const pts=new T.Points(g,m);pts.frustumCulled=false;scene.add(pts);cur.flakes={pts,p,v,n}}
  cur.stats={trees:TR.length,under:under.length,rocks:rocks.length}}
 function tick(cam,dt){if(!cur||!cur.sky)return;cur.sky.position.copy(cam.position);const f=cur.flakes;if(f){cur.t+=dt;const p=f.p,cx=cam.position.x,cz=cam.position.z;for(let i=0;i<f.n;i++){let y=p[i*3+1]-f.v[i]*dt;if(y<0)y+=11;p[i*3+1]=y;p[i*3]+=Math.sin(cur.t*.6+i)*.12*dt}f.pts.position.set(cx,0,cz);f.pts.geometry.attributes.position.needsUpdate=true}}
 function end(){cur=null}
 // ---------- one room: clearing, fence, gateway, easels and boards ----------
 // o: {scene,k,WD,D,z0,z1,cz,H,ST,lay,first,last,turn,dsd,zd,DOOR,idx0,signs,floors,LBL,LGAP,OW,OH}
 // ---------- a photo hall: the room is a plain box, painted with a panorama as seen from the middle of the room at eye height ----------
 // o as for room(), plus cw(x,z) = room point to world, phi = the room's turn in the plan, walls = the engine's list of things that stop a click
 const PANO_V="varying vec3 vW;void main(){vW=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}";
 const PANO_F="uniform sampler2D map;uniform vec3 uC;uniform float uYaw;uniform float uOn;uniform vec3 uTint;uniform float uGam;varying vec3 vW;void main(){vec3 d=normalize(vW-uC);float a=atan(d.z,d.x)+uYaw;vec2 uv=vec2(fract(a/6.2831853+.5),asin(clamp(d.y,-1.,1.))/3.14159265+.5);vec3 c=mix(vec3(.45,.43,.4),pow(texture2D(map,uv).rgb,vec3(uGam)),uOn);gl_FragColor=vec4(c*uTint,1.);}";
 function hall(o){const K=cur.K,{scene,WD,D,z0,z1,cz,H,ST,DOOR}=o,file=`sky/${K.pano}${coarse?"_2k":""}.jpg`,[CX,CZ]=o.cw(0,cz);
  const mat=own(new T.ShaderMaterial({vertexShader:PANO_V,fragmentShader:PANO_F,side:T.DoubleSide,uniforms:{map:{value:null},uC:{value:new T.Vector3(CX,1.6,CZ)},uYaw:{value:(K.pillar!=null?K.pillar+Math.PI-Math.atan2(Math.abs(z1-z0)/2+.2,WD/2):K.yaw)+o.phi+(o.k%2?Math.PI:0)},uGam:{value:K.gam||1},uOn:{value:0},uTint:{value:new T.Vector3(K.tint,K.tint,K.tint)}}}));
  const use=t=>{if(!t||mat.userData.dead)return;mat.uniforms.map.value=t;mat.uniforms.uOn.value=1};
  if(SKY[file]&&SKY[file].isTexture)use(SKY[file]);else{SKY[file]=SKY[file]||new Promise(res=>E.loader.load(file,t=>{t.generateMipmaps=false;t.minFilter=T.LinearFilter;t.wrapS=T.RepeatWrapping;SKY[file]=t;res(t)},undefined,()=>{SKY[file]=null;res(null)}));SKY[file].then(use)}
  const mk=()=>{const p=[],ix=[];let n=0;return{quad(a,b,c,d){p.push(...a,...b,...c,...d);ix.push(n,n+1,n+2,n,n+2,n+3);n+=4},mesh(){const g=new T.BufferGeometry();g.setAttribute("position",new T.Float32BufferAttribute(p,3));g.setIndex(ix);return new T.Mesh(g,mat)}}};
  const xa=-WD/2,xb=WD/2,za=z0-.2,zb=z1+.2,W=mk(),F=mk(),dh=ST.doorH,hd=DOOR/2;
  // a wall from p to q (x,z pairs), with one doorway centred s metres along it if s is a number
  const wall=(px,pz,qx,qz,s)=>{const L=Math.hypot(qx-px,qz-pz),ux=(qx-px)/L,uz=(qz-pz)/L,at=(t,y)=>[px+ux*t,y,pz+uz*t],seg=(t0,t1,y0,y1)=>W.quad(at(t0,y0),at(t1,y0),at(t1,y1),at(t0,y1));
   if(typeof s!=="number"){seg(0,L,0,H);return}seg(0,s-hd,0,H);seg(s+hd,L,0,H);seg(s-hd,s+hd,dh,H)};
  wall(xa,za,xb,za,o.first?null:WD/2);wall(xa,zb,xb,zb,!o.last&&!o.turn?WD/2:null);
  for(const sd of [-1,1])wall(sd*WD/2,za,sd*WD/2,zb,o.turn&&sd===o.dsd?za-o.zd:null);
  W.quad([xa,H,za],[xb,H,za],[xb,H,zb],[xa,H,zb]);F.quad([xa,0,za],[xb,0,za],[xb,0,zb],[xa,0,zb]);
  const wm=W.mesh(),fm=F.mesh();scene.add(wm);scene.add(fm);o.walls.push(wm);o.floors.push(fm);
  // plain dark reveals inside each doorway, so the gap between two rooms is not a hole
  const dk=own(E.std({color:"#2b2723",roughness:.8,envMapIntensity:.3})),rev=(x,z,alongX)=>{for(const s of [-1,1]){const j=new T.Mesh(new T.BoxGeometry(alongX?.06:.42,dh,alongX?.42:.06),dk);j.position.set(x+(alongX?s*(hd+.03):0),dh/2,z+(alongX?0:s*(hd+.03)));scene.add(j)}
   const l=new T.Mesh(new T.BoxGeometry(alongX?DOOR+.12:.42,.06,alongX?.42:DOOR+.12),dk);l.position.set(x,dh+.03,z);scene.add(l);const t=new T.Mesh(new T.BoxGeometry(alongX?DOOR:.42,.02,alongX?.42:DOOR),dk);t.position.set(x,.01,z);scene.add(t)};
  if(!o.last&&!o.turn)rev(0,z1,true);if(o.turn)rev(o.dsd*(WD/2+.2),o.zd,false);
  return{sign(wall,x,y,w,h){const z=wall==="E"?zb:za,s=wall==="E"?1:-1,m=new T.Mesh(new T.BoxGeometry(w+.16,h+.1,.008),dk);m.position.set(x,y,z+s*.005);scene.add(m)},done(){}}}
 function room(o){if(cur&&cur.K.pano)return hall(o);const K=(cur&&cur.K)||KINDS.misty,{scene,WD,D,z0,z1,cz,H,ST,lay,DOOR}=o,B=batch(),PB=batch(),painted=ST.wall==="paint"&&ST.paint;
  const wood=own(E.std({color:"#6b5a48",roughness:.9,envMapIntensity:.3}));photo(wood,"Planks012",K.wood,.9);
  // worn ground: also the surface a click lands on to walk somewhere
  {const pm=own(new T.MeshBasicMaterial({color:K.patch,alphaMap:patchTex(),transparent:true,opacity:.42,depthWrite:false}));const fl=new T.Mesh(new T.PlaneGeometry(WD+1.2,D+.9),pm);fl.rotation.x=-Math.PI/2;fl.position.set(0,.012,cz);fl.renderOrder=-3;scene.add(fl);o.floors.push(fl)}
  // rail fence along an edge from a to b (room coordinates), leaving the gaps open
  const fence=(ax,az,bx,bz,gaps)=>{const L=Math.hypot(bx-ax,bz-az),ux=(bx-ax)/L,uz=(bz-az)/L,segs=[];let s=0;for(const [g0,g1] of (gaps||[]).slice().sort((p,q)=>p[0]-q[0])){if(g0>s+.3)segs.push([s,g0]);s=Math.max(s,g1)}if(L>s+.3)segs.push([s,L]);
   for(const [s0,s1] of segs){const n=Math.max(1,Math.round((s1-s0)/2.1));for(let i=0;i<=n;i++){const t=s0+(s1-s0)*i/n;B.post(.055,1.02,ax+ux*t,az+uz*t)}
    for(const y of [.42,.82])B.beam([ax+ux*(s0-.08),y,az+uz*(s0-.08)],[ax+ux*(s1+.08),y,az+uz*(s1+.08)],.09,.04)}};
  const fx=WD/2+.34,dg=DOOR/2+.26;
  for(const sd of [-1,1])fence(sd*fx,z0+.1,sd*fx,z1-.1,o.turn&&sd===o.dsd?[[z0+.1-(o.zd+dg),z0+.1-(o.zd-dg)]]:null);
  const through=!o.last&&!o.turn;fence(-fx,z1+.08,fx,z1+.08,through?[[fx-dg,fx+dg]]:null);if(o.first)fence(-fx,z0-.08,fx,z0-.08,null);
  // a timber gateway where a doorway would be: two posts and a lintel, with a board for the room sign
  const gate=(m)=>{for(const s of [-1,1])B.post(.1,H+.25,s*(DOOR/2+.16),0,m);B.box(DOOR+1,.14,.16,0,H+.05,0,m);B.box(DOOR+.34,.1,.12,0,ST.doorH+.06,0,m);B.box(DOOR+.3,H-.02-(ST.doorH+.11),.05,0,(H-.02+ST.doorH+.11)/2,.07,m)};
  if(through)gate(frameM(0,z1+.1,0));if(o.turn)gate(frameM(o.dsd*(WD/2+.1),o.zd,-o.dsd*Math.PI/2));
  // what hangs on each side: pictures (with their labels) and text boards, in each wall's own frame (x along the wall, y up, z into the room)
  const FR={L:[-WD/2,z0,Math.PI/2],R:[WD/2,z0,-Math.PI/2],E:[-WD/2,z1+.2,0],F:[WD/2,z0-.2,Math.PI]},LW=lay.lab?o.LGAP+o.LBL:0,rc={L:[],R:[],E:[],F:[]};
  lay.items.forEach((x,i)=>{if(x.r.cut||!rc[x.wall])return;const ow=o.OW(x.dm),oh=o.OH(x.dm),c=x.wall==="R"?-x.u:x.u;rc[x.wall].push({x0:c-ow/2,x1:c+ow/2+LW,y0:x.y-oh/2,y1:x.y+oh/2,c,ow,oh,x,i})});
  for(const b of lay.tbs||[]){if(!b.t.trim()||!rc[b.wall])continue;const c=b.wall==="R"?-b.u:b.u;rc[b.wall].push({x0:c-b.w/2,x1:c+b.w/2,y0:b.y-b.h/2,y1:b.y+b.h/2,c,tb:1})}
  const grouped=NOLAB_HANGS.has(lay.hang),blob=(x,z,w,d,op)=>{const s=new T.Mesh(new T.PlaneGeometry(w,d),own(new T.MeshBasicMaterial({map:E.blobTex(),transparent:true,depthWrite:false,opacity:op})));s.rotation.x=-Math.PI/2;s.position.set(x,.018,z);s.renderOrder=-2;scene.add(s)};
  for(const wl in rc){const list=rc[wl].sort((a,b)=>a.x0-b.x0);if(!list.length)continue;const [ox,oz,ry]=FR[wl],fm=frameM(ox,oz,ry),cl=[];
   for(const r of list){const c=cl[cl.length-1];if(c&&r.x0-c.x1<.45){c.x1=Math.max(c.x1,r.x1);c.y0=Math.min(c.y0,r.y0);c.y1=Math.max(c.y1,r.y1);c.list.push(r)}else cl.push({x0:r.x0,x1:r.x1,y0:r.y0,y1:r.y1,list:[r]})}
   const toRoom=(lx,lz)=>{const v=new T.Vector3(lx,0,lz).applyMatrix4(fm);return[v.x,v.z]};
   for(const c of cl){const one=c.list.length===1&&!c.list[0].tb?c.list[0]:null;
    if(one&&!grouped&&!painted&&one.ow<=1.7&&one.oh<=1.9&&one.y0>=.4){// an easel: two splayed legs, a back leg, a ledge under the frame and a mast behind it
     one.x.easel=true;const top=one.y1+.24,hw=Math.min(.6,one.ow*.34)+.14,x=one.c,lx=y=>hw-(hw-.07)*y/top;
     for(const s of [-1,1])B.beam([x+s*hw,0,-.07],[x+s*.07,top,-.06],.055,.04,fm);B.beam([x,0,-1.0],[x,top-.06,-.09],.05,.04,fm);
     B.box(one.ow+.14,.035,.11,x,one.y0-.018,.035,fm);B.box(.07,top-one.y0+.1,.028,x,(top+one.y0-.1)/2,-.03,fm,1);B.box(2*lx(.5)+.05,.05,.026,x,.5,-.085,fm);B.box(.2,.045,.09,x,one.y1+.022,.012,fm);
     const [bx,bz]=toRoom(x,-.3);blob(bx,bz,one.ow+1,1.5,.5);
     if(lay.lab){// its label stands beside it on a stake
      const lh=o.LBL*.66,cy=one.x.y;let sy=1.42-cy;if(Math.abs(sy)>one.oh/2-lh/2)sy=-one.oh/2+lh/2;const px=x+one.ow/2+o.LGAP+o.LBL/2,py=cy+sy,g=new T.Group();g.applyMatrix4(fm);scene.add(g);
      const st=new T.Mesh(new T.BoxGeometry(.04,py+lh/2+.02,.03),wood);st.position.set(px,(py+lh/2+.02)/2,-.03);const pl=new T.Mesh(new T.BoxGeometry(o.LBL+.05,lh+.05,.014),wood);pl.position.set(px,py,-.008);
      for(const m of [st,pl]){m.userData.sign=o.idx0+one.i;g.add(m);o.signs.push(m)}}}
    else{// a display board on posts: planks behind the pictures (painted in the room's colour if one was chosen)
     const x0=c.x0-.16,x1=c.x1+.16,y0=Math.max(.3,c.y0-.16),y1=c.y1+.16,w=x1-x0,n=Math.max(2,Math.ceil(w/2.8)+1);
     (painted?PB:B).box(w,y1-y0,.04,(x0+x1)/2,(y0+y1)/2,-.024,fm);B.box(w+.12,.05,.1,(x0+x1)/2,y1+.025,-.03,fm);
     for(let i=0;i<n;i++)B.post(.065,y1+.16,x0+.14+(w-.28)*i/(n-1),-.11,fm);
     const [bx,bz]=toRoom((x0+x1)/2,.12);const s=wl==="L"||wl==="R";blob(bx,bz,s?.9:w+.5,s?w+.5:.9,.6)}}}
  // a log to sit on
  if(D>=8&&!(lay.floor&&lay.floor.length)){const bk=own(E.std({color:"#4a4038",roughness:.95,envMapIntensity:.25}));photo(bk,"Bark014",K.bark,1.2);
   const lg=new T.Mesh(new T.CylinderGeometry(.21,.23,2.3,12),bk);lg.rotation.x=Math.PI/2;lg.position.set(0,.3,cz);{const a=lg.geometry.attributes.uv;for(let i=0;i<a.count;i++)a.setXY(i,a.getX(i)*1.2,a.getY(i)*2)}scene.add(lg);
   for(const s of [-1,1]){const st=new T.Mesh(new T.CylinderGeometry(.17,.19,.2,10),bk);st.position.set(0,.1,cz+s*.8);scene.add(st)}
   B.box(.34,.04,2.2,0,.5,cz);blob(0,cz,1.4,3,.6)}
  let pmat=null;if(painted){pmat=own(E.std({color:ST.paint,roughness:.7,envMapIntensity:.35}));loadSet("Planks012").then(t=>{if(t&&t.n&&!pmat.userData.dead){pmat.normalMap=t.n;pmat.normalScale=new T.Vector2(.8,.8);pmat.needsUpdate=true}})}
  return{// a board behind a sign that is not on a gateway (wall "E" = far end, "F" = entrance end), on two posts
   sign(wall,x,y,w,h){if(wall==="E"&&through&&Math.abs(x)<DOOR/2&&y>ST.doorH)return;const z=wall==="E"?z1+.2:z0-.2,s=wall==="E"?-1:1;
    B.box(w+.2,h+.14,.04,x,y,z+s*.024);for(const q of [-1,1])B.post(.06,y+h/2+.2,x+q*(w/2-.02),z+s*.11)},
   done(){const m=B.mesh(wood);if(m)scene.add(m);const p=PB.mesh(pmat||wood);if(p)scene.add(p)}}}
 const NOLAB_HANGS=new Set(["salon","grid","cluster"]);
 return{begin,finish,room,tick,end,kinds:KINDS,stats:()=>cur&&cur.stats}};
})();
