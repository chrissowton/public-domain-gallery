function engine(){
 const EYE=1.6;let WD=9.6;const RW=[],RS=[];let floors=[];
 let ST=STY.ng,DOOR=2.6;
 const cv=$("cv"),coarse=matchMedia("(pointer:coarse)").matches;
 const R=new THREE.WebGLRenderer({canvas:cv,antialias:true});
 R.setPixelRatio(Math.min(devicePixelRatio||1,coarse?1.5:2));R.outputEncoding=THREE.sRGBEncoding;
 R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1;
 if(THREE.RectAreaLightUniformsLib)THREE.RectAreaLightUniformsLib.init();
 const pmrem=new THREE.PMREMGenerator(R);
 const ENV=THREE.RoomEnvironment?pmrem.fromScene(new THREE.RoomEnvironment(),.04).texture:null;
 const cam=new THREE.PerspectiveCamera(65,1,.05,160);cam.rotation.order="YXZ";
 const loader=new THREE.TextureLoader(),aniso=R.capabilities.getMaxAnisotropy();
 let zoomK=1,zoomT=1,scene,arts=[],signs=[],walls=[],floor,stops=[],placed=[],bounds=[],roomsC=[],yaw=0,pitch=0,path=null,cur=-1,running=false,inside=false,cardFor=-1,shownRoom=-1,ringGroups=[];
 const keys={};
 // ---------- procedural textures ----------
 const TX={};
 const cnv=(w,h)=>{const c=document.createElement("canvas");c.width=w;c.height=h;return c};
 const rnd=(a,b)=>a+Math.random()*(b-a);
 function tex(c,rep,srgb=true){const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;if(rep)t.repeat.set(rep,rep);if(srgb)t.encoding=THREE.sRGBEncoding;t.anisotropy=Math.min(8,aniso);return t}
 function noise(g,w,h,a,n=6000){for(let i=0;i<n;i++){const v=Math.random()<.5?0:255;g.fillStyle=`rgba(${v},${v},${v},${a*Math.random()})`;g.fillRect(Math.random()*w,Math.random()*h,1+Math.random()*2,1+Math.random()*2)}}
 const shade=(hex,f)=>{const n=parseInt(hex.slice(1),16);let r=n>>16&255,g=n>>8&255,b=n&255;const m=f<0?0:255,k=Math.abs(f);r=Math.round(r+(m-r)*k);g=Math.round(g+(m-g)*k);b=Math.round(b+(m-b)*k);return`rgb(${r},${g},${b})`};
 function floorTex(kind){if(TX["f"+kind])return TX["f"+kind];const c=cnv(1024,1024),g=c.getContext("2d");
  if(kind==="concrete"){g.fillStyle="#8c8a86";g.fillRect(0,0,1024,1024);for(let i=0;i<160;i++){const r=g.createRadialGradient(rnd(0,1024),rnd(0,1024),0,rnd(0,1024),rnd(0,1024),rnd(60,260));const v=Math.random()<.5?0:255;r.addColorStop(0,`rgba(${v},${v},${v},.05)`);r.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=r;g.fillRect(0,0,1024,1024)}noise(g,1024,1024,.08,40000);g.strokeStyle="rgba(40,40,40,.35)";g.lineWidth=2;g.strokeRect(0,0,1024,1024)}
  else if(kind==="chevron"){const hue=30,base=[42,36];const L=256,Wp=64;g.fillStyle="#6b4a2c";g.fillRect(0,0,1024,1024);
   for(let col=-1;col<9;col++)for(let row=-2;row<20;row++){const x=col*Wp*2*Math.SQRT1_2*1.414,y=row*Wp*1.414;for(const s of [1,-1]){g.save();g.translate(col*181+(s>0?0:90.5),row*90.5);g.rotate(s*Math.PI/4);const l=rnd(37,41);g.fillStyle=`hsl(${hue+rnd(-2,2)},${rnd(34,40)}%,${l*.5}%)`;g.fillRect(0,0,L*.5,Wp*.5);g.strokeStyle="rgba(20,10,0,.45)";g.lineWidth=1.5;g.strokeRect(0,0,L*.5,Wp*.5);for(let k=0;k<6;k++){g.strokeStyle=`rgba(0,0,0,${rnd(.03,.09)})`;g.beginPath();const yy=rnd(2,Wp*.5-2);g.moveTo(0,yy);g.bezierCurveTo(40,yy+rnd(-3,3),80,yy+rnd(-3,3),L*.5,yy+rnd(-2,2));g.stroke()}g.restore()}}}
  else{const dark=kind==="darkboards";const pw=1024/7;for(let i=0;i<7;i++){let y=-rnd(0,400);while(y<1024){const len=rnd(300,700),l=dark?rnd(13,19):rnd(24,33);g.fillStyle=`hsl(${dark?22:28}, ${rnd(26,38)}%, ${l}%)`;g.fillRect(i*pw,y,pw,len);for(let k=0;k<14;k++){g.strokeStyle=`rgba(0,0,0,${rnd(.04,.12)})`;g.lineWidth=rnd(.5,1.5);const xx=i*pw+rnd(3,pw-3);g.beginPath();g.moveTo(xx,y);g.bezierCurveTo(xx+rnd(-6,6),y+len*.3,xx+rnd(-6,6),y+len*.7,xx+rnd(-3,3),y+len);g.stroke()}g.fillStyle="rgba(10,5,0,.55)";g.fillRect(i*pw,y,pw,2);y+=len}g.fillStyle="rgba(10,5,0,.5)";g.fillRect(i*pw,0,2,1024)}noise(g,1024,1024,.05,20000)}
  const t=tex(c);return TX["f"+kind]=t}
 function wallTex(kind,col){const key="w"+kind+col;if(TX[key])return TX[key];const c=cnv(512,512),g=c.getContext("2d");
  g.fillStyle=kind==="white"?"#eeece7":col;g.fillRect(0,0,512,512);
  if(kind==="damask"){const dk=shade(col,-.09),lt=shade(col,.045);
   const motif=(cx,cy,s,fill)=>{g.save();g.translate(cx,cy);g.scale(s,s);g.fillStyle=fill;for(const m of [1,-1]){g.save();g.scale(m,1);g.beginPath();g.moveTo(0,-110);g.bezierCurveTo(40,-90,70,-40,30,0);g.bezierCurveTo(70,30,60,80,0,110);g.bezierCurveTo(20,60,10,30,0,20);g.closePath();g.fill();g.beginPath();g.ellipse(55,-55,14,26,.6,0,7);g.fill();g.beginPath();g.ellipse(48,62,10,20,-.5,0,7);g.fill();g.restore()}g.beginPath();g.ellipse(0,0,14,30,0,0,7);g.fill();g.restore()};
   motif(128,128,1,dk);motif(384,384,1,dk);motif(384,128,.55,lt);motif(128,384,.55,lt);motif(0,0,.55,lt);motif(512,0,.55,lt);motif(0,512,.55,lt);motif(512,512,.55,lt);noise(g,512,512,.05,9000)}
  else if(kind==="fabric"){for(let y=0;y<512;y+=2){g.fillStyle=`rgba(0,0,0,${rnd(.02,.06)})`;g.fillRect(0,y,512,1)}for(let x=0;x<512;x+=3){g.fillStyle=`rgba(255,255,255,${rnd(0,.03)})`;g.fillRect(x,0,1,512)}}
  else{noise(g,512,512,kind==="white"?.025:.05,16000);for(let i=0;i<40;i++){const r=g.createRadialGradient(rnd(0,512),rnd(0,512),0,rnd(0,512),rnd(0,512),rnd(40,160));r.addColorStop(0,`rgba(${Math.random()<.5?0:255},${0},${0},0)`);r.addColorStop(.5,`rgba(0,0,0,${rnd(0,.03)})`);r.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=r;g.fillRect(0,0,512,512)}}
  const t=tex(c);return TX[key]=t}
 function panelTex(){if(TX.panel)return TX.panel;const c=cnv(512,256),g=c.getContext("2d");g.fillStyle="#4a2e1a";g.fillRect(0,0,512,256);for(let k=0;k<60;k++){g.strokeStyle=`rgba(0,0,0,${rnd(.04,.12)})`;g.beginPath();const y=rnd(0,256);g.moveTo(0,y);g.bezierCurveTo(170,y+rnd(-8,8),340,y+rnd(-8,8),512,y+rnd(-4,4));g.stroke()}
  for(const x0 of [24,280]){g.strokeStyle="rgba(0,0,0,.55)";g.lineWidth=6;g.strokeRect(x0,28,208,200);g.strokeStyle="rgba(255,220,170,.18)";g.lineWidth=2;g.strokeRect(x0+6,34,196,188)}return TX.panel=tex(c)}
 function rugTex(){if(TX.rug)return TX.rug;const c=cnv(512,768),g=c.getContext("2d");g.fillStyle="#7a1f1c";g.fillRect(0,0,512,768);g.fillStyle="#1f2a44";g.fillRect(24,24,464,720);g.fillStyle="#7a1f1c";g.fillRect(48,48,416,672);
  for(let i=0;i<30;i++){g.fillStyle=["#c49a4a","#e8dcc0","#1f2a44"][i%3];g.save();g.translate(36,40+i*23.5);g.rotate(Math.PI/4);g.fillRect(-5,-5,10,10);g.restore();g.save();g.translate(476,40+i*23.5);g.rotate(Math.PI/4);g.fillRect(-5,-5,10,10);g.restore()}
  g.save();g.translate(256,384);for(let r=0;r<5;r++){g.fillStyle=["#1f2a44","#c49a4a","#7a1f1c","#e8dcc0","#2f5a4a"][r];g.beginPath();for(let a=0;a<16;a++){const ang=a/16*Math.PI*2,rad=(170-r*32)*(a%2?.78:1);g.lineTo(Math.cos(ang)*rad*.8,Math.sin(ang)*rad*1.2)}g.closePath();g.fill()}g.restore();noise(g,512,768,.12,30000);return TX.rug=tex(c)}
 function gridTex(){if(TX.grid)return TX.grid;const c=cnv(256,256),g=c.getContext("2d");const r=g.createLinearGradient(0,0,0,256);r.addColorStop(0,"#fffaf0");r.addColorStop(1,"#f3e9d6");g.fillStyle=r;g.fillRect(0,0,256,256);g.strokeStyle="rgba(90,80,60,.55)";g.lineWidth=5;for(let i=0;i<=256;i+=64){g.beginPath();g.moveTo(i,0);g.lineTo(i,256);g.stroke();g.beginPath();g.moveTo(0,i);g.lineTo(256,i);g.stroke()}return TX.grid=tex(c)}
 function gradTex(stops){const key="g"+stops.join();if(TX[key])return TX[key];const c=cnv(4,256),g=c.getContext("2d"),r=g.createLinearGradient(0,0,0,256);stops.forEach(([o,a])=>{const v=Math.round(a*255);r.addColorStop(o,`rgb(${v},${v},${v})`)});g.fillStyle=r;g.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);return TX[key]=t}
 function blobTex(){if(TX.blob)return TX.blob;const c=cnv(128,128),g=c.getContext("2d"),r=g.createRadialGradient(64,64,10,64,64,64);r.addColorStop(0,"rgba(0,0,0,.55)");r.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=r;g.fillRect(0,0,128,128);return TX.blob=new THREE.CanvasTexture(c)}
 function washTex(){if(TX.wash)return TX.wash;const c=cnv(128,128),g=c.getContext("2d"),r=g.createRadialGradient(64,40,4,64,64,64);r.addColorStop(0,"rgba(255,236,205,1)");r.addColorStop(.55,"rgba(255,230,195,.35)");r.addColorStop(1,"rgba(255,230,195,0)");g.fillStyle=r;g.fillRect(0,0,128,128);return TX.wash=new THREE.CanvasTexture(c)}
 // ---------- materials ----------
 const std=(o)=>new THREE.MeshStandardMaterial(Object.assign({envMap:ENV,envMapIntensity:1},o));
 const giltM=std({color:"#a07a2c",metalness:1,roughness:.3,envMapIntensity:1});
 const blackM=std({color:"#1d1b19",metalness:.1,roughness:.55});
 const darkWood=std({color:"#2e1b10",roughness:.5,envMapIntensity:.6});
 const paintedWood=std({color:"#ece7dc",roughness:.6});
 const marble=std({color:"#e9e4da",roughness:.22});
 const corniceM=std({color:"#ddd6c8",roughness:.75,envMapIntensity:.6});
 const ringM=(()=>{const c=cnv(128,128),g=c.getContext("2d");g.beginPath();g.arc(64,64,52,0,7);g.fillStyle="rgba(20,14,6,.55)";g.fill();g.lineWidth=10;g.strokeStyle="#fff";g.stroke();g.beginPath();g.arc(64,64,24,0,7);g.fillStyle="#e2b85e";g.fill();return new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true,depthWrite:false,toneMapped:false})})();
 // ---------- helpers ----------
 const add=(geo,mat,x,y,z,ry=0)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.rotation.y=ry;scene.add(m);return m};
 const box=(w,h,d,m,x,y,z)=>add(new THREE.BoxGeometry(w,h,d),m,x,y,z);
 function shapeWall(len,H,hole,mat){const s=new THREE.Shape();s.moveTo(-len/2,0);s.lineTo(len/2,0);s.lineTo(len/2,H);s.lineTo(-len/2,H);s.closePath();
  if(hole){const p=new THREE.Path(),w=hole.w/2;p.moveTo(-w,0);p.lineTo(w,0);if(hole.arch){p.lineTo(w,hole.h-w);p.absarc(0,hole.h-w,w,0,Math.PI,false)}else{p.lineTo(w,hole.h);p.lineTo(-w,hole.h)}p.lineTo(-w,0);s.holes.push(p)}
  const g=new THREE.ExtrudeGeometry(s,{depth:.2,bevelEnabled:false});return new THREE.Mesh(g,mat)}
 function textPlane(lines,w,h,S,font){const c=cnv(Math.round(w*S),Math.round(h*S)),g=c.getContext("2d");let y=S*.12;
  for(const [t,sz,wt,col] of lines){g.font=`${wt} ${sz}px ${font||'"Instrument Sans",system-ui,sans-serif'}`;g.fillStyle=col;let line="";
   for(const wd of String(t).split(" ")){const test=line?line+" "+wd:wd;if(g.measureText(test).width>c.width-S*.24&&line){g.fillText(line,S*.12,y+sz);y+=sz*1.25;line=wd}else line=test}
   g.fillText(line,S*.12,y+sz);y+=sz*1.25+sz*.4}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=8;
  return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,toneMapped:false}))}
 // wall label colours: a contrasting card, dark on light walls and light on dark walls
 let CURCOL="#6e2024";
 function labelCols(){const light=ST.wall==="white"||lumH(CURCOL)>.5;return light?{bg:"#2a2622",t:"#f6efe2",a:"#e3c98f",d:"#cfc3ad"}:{bg:"#f4eee3",t:"#1d1710",a:"#6a4c17",d:"#4a3f31"}}
 const lumH=hex=>{if(!/^#[0-9a-f]{6}$/i.test(hex))return .3;const n=parseInt(hex.slice(1),16);return(.299*(n>>16&255)+.587*(n>>8&255)+.114*(n&255))/255};
 function labelPlane(r,w,h,C){const S=1860,c=cnv(Math.round(w*S),Math.round(h*S)),g=c.getContext("2d"),F='"Instrument Sans",system-ui,sans-serif',pad=c.width*.075;
  const title=r.t+(r.d?` (${r.d})`:""),life=(r.ab||r.ad)?` (${r.ab||"?"}–${r.ad||"?"})`:"",artist=(r.a||"Unknown artist")+life;
  const wrap=(t,sz,wt)=>{g.font=`${wt} ${sz}px ${F}`;const out=[];let line="";for(const wd of String(t).split(" ")){const test=line?line+" "+wd:wd;if(g.measureText(test).width>c.width-2*pad&&line){out.push(line);line=wd}else line=test}out.push(line);return out};
  // largest type that fits the card, with the title about 1.3 times the artist line
  let k=1,T,A,ts,as;for(let sz=96;sz>=30;sz-=3){ts=sz;as=Math.round(sz*.76);T=wrap(title,ts,"700");A=wrap(artist,as,"500");const hh=T.length*ts*1.16+as*.55+A.length*as*1.2;if(hh<=c.height-2*pad*.9&&T.length<=4){k=hh;break}k=hh}
  let y=(c.height-k)/2;g.textBaseline="top";g.font=`700 ${ts}px ${F}`;g.fillStyle=C.t;for(const l of T){g.fillText(l,pad,y);y+=ts*1.16}
  y+=as*.55;g.font=`500 ${as}px ${F}`;g.fillStyle=C.a;for(const l of A){g.fillText(l,pad,y);y+=as*1.2}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=8;
  return new THREE.Mesh(new THREE.PlaneGeometry(w-.006,h-.006),new THREE.MeshBasicMaterial({map:t,transparent:true,toneMapped:false}))}
 function aoStrip(len,hgt,x,y,z,ry,stops){const m=new THREE.Mesh(new THREE.PlaneGeometry(len,hgt),new THREE.MeshBasicMaterial({color:0,alphaMap:gradTex(stops),transparent:true,depthWrite:false}));m.position.set(x,y,z);m.rotation.y=ry;scene.add(m);return m}
 function dispose(){if(!scene)return;scene.traverse(o=>{if(o.geometry)o.geometry.dispose();if(o.material&&o.material.userData.own){if(o.material.map&&o.material.userData.ownMap)o.material.map.dispose();o.material.dispose()}})}
 function frameGeo(w,h,f){const s=new THREE.Shape();s.moveTo(-w/2-f,-h/2-f);s.lineTo(w/2+f,-h/2-f);s.lineTo(w/2+f,h/2+f);s.lineTo(-w/2-f,h/2+f);s.closePath();const p=new THREE.Path();p.moveTo(-w/2,-h/2);p.lineTo(-w/2,h/2);p.lineTo(w/2,h/2);p.lineTo(w/2,-h/2);p.closePath();s.holes.push(p);
  return new THREE.ExtrudeGeometry(s,{depth:.045,bevelEnabled:true,bevelThickness:Math.min(.03,f*.35),bevelSize:Math.min(.025,f*.3),bevelSegments:3,curveSegments:1})}
 // ---------- moulded frames ----------
 // profile points: [r (outward from the sight edge, in frame widths), z (height off the wall, in frame depths), ao]
 const GILT_P=[[-.1,.05,.2],[-.1,.2,.32],[0,.32,.45],[.06,.42,.7],[.1,.45,.75],[.115,.49,1],[.15,.5,1],[.185,.49,.95],[.2,.45,.6],[.24,.4,.28],[.3,.42,.3],[.37,.5,.45],[.44,.62,.65],[.5,.74,.85],[.55,.84,1],[.62,.9,1],[.69,.88,1],[.74,.8,.85],[.78,.7,.6],[.82,.58,.48],[.86,.5,.5],[.9,.44,.65],[.95,.36,.8],[.99,.22,.6],[1,0,.3]];
 const BLACK_P=[[-.08,.05,.5],[-.08,.6,.7],[0,.72,.9],[.06,1,1],[.94,1,1],[1,.9,.9],[1,0,.6]];
 const WOOD_P=[[-.08,.05,.4],[-.08,.4,.6],[0,.5,.8],[.12,.8,.95],[.3,.95,1],[.7,1,1],[.88,.9,.95],[.96,.7,.85],[1,.4,.7],[1,0,.5]];
 function profV(P){const v=[0];for(let i=1;i<P.length;i++)v.push(v[i-1]+Math.hypot(P[i][0]-P[i-1][0],(P[i][1]-P[i-1][1])*.8));const L=v[v.length-1];return v.map(x=>x/L)}
 const GILT_V=profV(GILT_P);
 function moulded(w,h,f,D,P){const V=profV(P),pos=[],nor=[],uv=[],col=[],ind=[];
  const n2=[];for(let i=0;i<P.length-1;i++){const dr=(P[i+1][0]-P[i][0])*f,dz=(P[i+1][1]-P[i][1])*D,l=Math.hypot(dr,dz)||1;n2.push([-dz/l,dr/l])}
  const sides=[[[0,-1],(r)=>[-w/2-r,-h/2-r],(r)=>[w/2+r,-h/2-r]],[[1,0],(r)=>[w/2+r,-h/2-r],(r)=>[w/2+r,h/2+r]],[[0,1],(r)=>[w/2+r,h/2+r],(r)=>[-w/2-r,h/2+r]],[[-1,0],(r)=>[-w/2-r,h/2+r],(r)=>[-w/2-r,-h/2-r]]];
  for(const [o,A,B] of sides){
   for(let i=0;i<P.length-1;i++){
    const nA=i>0&&(n2[i-1][0]*n2[i][0]+n2[i-1][1]*n2[i][1])>.55?[(n2[i-1][0]+n2[i][0])/2,(n2[i-1][1]+n2[i][1])/2]:n2[i];
    const nB=i<n2.length-1&&(n2[i+1][0]*n2[i][0]+n2[i+1][1]*n2[i][1])>.55?[(n2[i+1][0]+n2[i][0])/2,(n2[i+1][1]+n2[i][1])/2]:n2[i];
    const base=pos.length/3;
    for(const [j,nn] of [[i,nA],[i+1,nB]]){const r=P[j][0]*f,z=P[j][1]*D,a=A(r),b=B(r),L=Math.hypot(nn[0],nn[1])||1,nx=o[0]*nn[0]/L,ny=o[1]*nn[0]/L,nz=nn[1]/L;
     const ua=(a[0]*-o[1]+a[1]*o[0])/(f*2.4),ub=(b[0]*-o[1]+b[1]*o[0])/(f*2.4);
     pos.push(a[0],a[1],z,b[0],b[1],z);nor.push(nx,ny,nz,nx,ny,nz);uv.push(ua,V[j],ub,V[j]);const c=P[j][2];col.push(c,c,c,c,c,c)}
    ind.push(base,base+3,base+1,base,base+2,base+3)}}
  const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setAttribute("normal",new THREE.Float32BufferAttribute(nor,3));g.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));g.setAttribute("color",new THREE.Float32BufferAttribute(col,3));g.setIndex(ind);return g}
 function giltTex(){if(TX.gilt)return TX.gilt;
  const vb=(i)=>GILT_V[i]*512;
  const b=cnv(512,512),g=b.getContext("2d");g.fillStyle="#808080";g.fillRect(0,0,512,512);
  // pearl beading on the inner bead
  const b0=vb(4),b1=vb(8),bc=(b0+b1)/2,br=(b1-b0)/2;for(let x=0;x<=512;x+=32){const r=g.createRadialGradient(x,bc,0,x,bc,Math.max(6,br*1.1));r.addColorStop(0,"#e0e0e0");r.addColorStop(.7,"#909090");r.addColorStop(1,"#606060");g.fillStyle=r;g.beginPath();g.ellipse(x,bc,13,Math.max(6,br),0,0,7);g.fill()}
  // acanthus leaves on the top roll
  const t0=vb(13),t1=vb(18),tc=(t0+t1)/2,th=(t1-t0)/2;
  for(let x=-64;x<=576;x+=64){for(const [dx,s] of [[0,1],[32,-1]]){g.save();g.translate(x+dx,tc);g.rotate(s*.5);const r=g.createLinearGradient(-30,0,30,0);r.addColorStop(0,"#5a5a5a");r.addColorStop(.5,"#e8e8e8");r.addColorStop(1,"#5a5a5a");g.fillStyle=r;g.beginPath();g.ellipse(0,0,34,th*.7,0,0,7);g.fill();g.strokeStyle="#555";g.lineWidth=2;g.beginPath();g.moveTo(-30,0);g.lineTo(30,0);g.stroke();for(let k=-24;k<=24;k+=12){g.beginPath();g.moveTo(k,0);g.lineTo(k+8,-th*.55);g.moveTo(k,0);g.lineTo(k+8,th*.55);g.stroke()}g.restore()}}
  // fine reeding in the hollow, beads on the outer edge
  const h0=vb(9),h1=vb(12);g.strokeStyle="rgba(60,60,60,.6)";g.lineWidth=2;for(let y=h0+4;y<h1-2;y+=7){g.beginPath();g.moveTo(0,y);g.lineTo(512,y);g.stroke()}
  const o0=vb(20),o1=vb(22),oc=(o0+o1)/2;for(let x=8;x<=512;x+=16){const r=g.createRadialGradient(x,oc,0,x,oc,7);r.addColorStop(0,"#d8d8d8");r.addColorStop(1,"#808080");g.fillStyle=r;g.beginPath();g.arc(x,oc,6,0,7);g.fill()}
  noise(g,512,512,.12,25000);
  const bump=new THREE.CanvasTexture(b);bump.wrapS=THREE.RepeatWrapping;bump.wrapT=THREE.ClampToEdgeWrapping;bump.anisotropy=Math.min(8,aniso);
  // colour: gold leaf, rubbed through to red bole on the high points
  const c=cnv(512,512),k=c.getContext("2d");k.fillStyle="#c39a4e";k.fillRect(0,0,512,512);
  for(let i=0;i<900;i++){k.fillStyle=`rgba(${Math.random()<.5?"120,60,30":"255,236,180"},${rnd(.03,.12)})`;k.beginPath();k.ellipse(rnd(0,512),rnd(0,512),rnd(2,18),rnd(1,6),rnd(0,3),0,7);k.fill()}
  for(const [a0,a1] of [[t0,t1],[b0,b1]]){for(let i=0;i<160;i++){k.fillStyle=`rgba(140,55,30,${rnd(.08,.22)})`;k.beginPath();k.ellipse(rnd(0,512),rnd(a0,a1),rnd(2,7),rnd(1,3),0,0,7);k.fill()}}
  const ct=new THREE.CanvasTexture(c);ct.encoding=THREE.sRGBEncoding;ct.wrapS=THREE.RepeatWrapping;ct.wrapT=THREE.ClampToEdgeWrapping;ct.anisotropy=Math.min(8,aniso);
  return TX.gilt={bump,col:ct}}
 let FRM={};
 function frameMats(){if(FRM.gilt)return FRM;const t=giltTex();
  FRM.gilt=std({color:"#ffffff",map:t.col,bumpMap:t.bump,bumpScale:.02,metalness:1,roughness:.3,vertexColors:true,envMapIntensity:1.15});
  FRM.black=std({color:"#1a1816",metalness:.15,roughness:.45,vertexColors:true});
  FRM.white=std({color:"#f3f1ec",metalness:0,roughness:.5,vertexColors:true});
  FRM.wood=std({color:"#4a2f1c",map:panelTex(),metalness:0,roughness:.5,vertexColors:true});return FRM}
 // ---------- lit painting surface ----------
 function paintMat(w,h,f){const mat=std({color:"#262626",emissive:"#ffffff",emissiveIntensity:0,roughness:.38,metalness:0,envMapIntensity:.22,toneMapped:false});
  mat.userData.own=1;
  mat.onBeforeCompile=s=>{s.uniforms.uSize={value:new THREE.Vector2(w,h)};s.uniforms.uSh={value:Math.max(.035,f*.55)};
   s.fragmentShader="uniform vec2 uSize;uniform float uSh;\n"+s.fragmentShader.replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>
   #ifdef USE_EMISSIVEMAP
   vec2 pm=vUv*uSize;float tp=uSize.y-pm.y;
   float sh=mix(.42,1.,smoothstep(0.,uSh,tp))*mix(.78,1.,smoothstep(0.,uSh*.6,pm.x))*mix(.78,1.,smoothstep(0.,uSh*.6,uSize.x-pm.x))*mix(.86,1.,smoothstep(0.,uSh*.35,pm.y));
   vec2 dd=(vUv-vec2(.5,.66))*vec2(1.,1.15);float pool=1.-.32*dot(dd,dd);
   totalEmissiveRadiance*=sh*pool*mix(.9,1.04,vUv.y);
   #endif`)};
  mat.customProgramCacheKey=()=>"paint1";return mat}
 function poolTex(){const soft=ST.wall==="white",key=soft?"poolS":"pool";if(TX[key])return TX[key];const c=cnv(256,256),g=c.getContext("2d");g.fillStyle="rgb(128,128,128)";g.fillRect(0,0,256,256);
  // a ceiling spot makes a soft oval pool with a scalloped upper edge
  g.save();g.translate(128,128);g.scale(1,1.16);const r=g.createRadialGradient(0,-6,4,0,0,108);r.addColorStop(0,soft?"rgb(196,190,180)":"rgb(250,236,212)");r.addColorStop(.4,soft?"rgb(180,175,168)":"rgb(226,212,190)");r.addColorStop(.72,soft?"rgb(150,147,143)":"rgb(168,160,150)");r.addColorStop(1,"rgb(128,128,128)");g.fillStyle=r;g.beginPath();g.arc(0,0,109,0,7);g.fill();g.restore();
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return TX[key]=t}
 const poolM=()=>{const m=new THREE.MeshBasicMaterial({map:poolTex(),transparent:true,depthWrite:false,toneMapped:false,blending:THREE.CustomBlending,blendEquation:THREE.AddEquation,blendSrc:THREE.DstColorFactor,blendDst:THREE.SrcColorFactor});m.userData.own=1;return m};
 // ---------- painting ----------
 function hang(r,idx,pos,rotY,dm,cy,lab){
  const {w,h,f}=dm,m=dm.m||0,my=dm.my!==undefined?dm.my:m,ow=w+2*m+2*f,oh=h+2*my+2*f;
  const g=new THREE.Group();g.position.set(pos.x,cy,pos.z);g.rotation.y=rotY;scene.add(g);
  const thin=ST.frame==="black"||ST.frame==="white",D=thin?Math.max(.035,f*1.1):Math.min(.11,f*.7);
  // the spotlight pool on the wall
  if(roomHangNow!=="salon"&&!ST.even){const ws=new THREE.Mesh(new THREE.PlaneGeometry(Math.max(ow*1.45,ow+1),Math.max(oh*1.55,oh+1.2)),poolM());ws.position.set(0,.2,.003);ws.renderOrder=-1;g.add(ws)}
  // soft shadow cast below the frame
  const sh=new THREE.Mesh(new THREE.PlaneGeometry(ow+.12+D,oh+.1+D*1.5),new THREE.MeshBasicMaterial({map:blobTex(),transparent:true,depthWrite:false,opacity:.85}));sh.material.userData.own=1;sh.position.set(0,-.03-D*.6,.005);g.add(sh);
  const FM=frameMats(),fr=new THREE.Mesh(moulded(w+2*m,h+2*my,f,D,thin?BLACK_P:ST.frame==="wood"?WOOD_P:GILT_P),FM[ST.frame]||FM.gilt);fr.position.z=.002;g.add(fr);
  if(m>0){const mm=std({color:"#f2eee4",roughness:.95,envMapIntensity:.3});mm.userData.own=1;const mt=new THREE.Mesh(new THREE.PlaneGeometry(w+2*m,h+2*my),mm);mt.position.z=.006;g.add(mt);
   const bv=new THREE.Mesh(new THREE.PlaneGeometry(w+.012,h+.012),new THREE.MeshBasicMaterial({color:"#fbf9f3",toneMapped:false}));bv.material.userData.own=1;bv.position.z=.0068;g.add(bv)}
  const mat=paintMat(w,h,m>0?f*.25:f);
  const pic=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat);pic.position.z=.008;pic.userData.idx=idx;g.add(pic);arts.push(pic);
  const it={r,mat,big:false,w,h,f,m,my,ow,oh,g,lab,world:new THREE.Vector3(pos.x,cy,pos.z)};placed.push(it);
  const setT=t=>{t.encoding=THREE.sRGBEncoding;t.anisotropy=aniso;mat.map=t;mat.emissiveMap=t;mat.emissiveIntensity=.95;mat.needsUpdate=true};
  if(TH[r.id])loader.load(TH[r.id],t=>{if(!it.big)setT(t);prog()});else prog();
  it.setT=setT;
  const nt=NOTES[r.id];
  if(nt){const rg=new THREE.Group();rg.visible=false;const sz=Math.max(.035,Math.min(.075,Math.min(w,h)*.045));
   for(const sp of nt.spots){const m=new THREE.Mesh(new THREE.PlaneGeometry(sz,sz),ringM);m.position.set((sp.x-.5)*w,(.5-sp.y)*h,.02+D*.1);rg.add(m)}
   g.add(rg);it.rings=rg;ringGroups.push(it)}
  // the wall label, beside the frame at reading height
  const lh=LBL*.66,lx=ow/2+LGAP+LBL/2;let sy=(ST.dado?1.5:1.42)-cy;if(roomHangNow==="salon"||Math.abs(sy)>oh/2-lh/2)sy=-oh/2+lh/2;it.sy=sy;
  if(lab){
  const LC_=labelCols();const cm=std({color:LC_.bg,roughness:.8,envMapIntensity:.35});cm.userData.own=1;
  const card=new THREE.Mesh(new THREE.BoxGeometry(LBL,lh,.008),cm);card.position.set(lx,sy,.004);card.userData.sign=idx;g.add(card);signs.push(card);
  const lb=labelPlane(r,LBL,lh,LC_);
  lb.material.userData.own=1;lb.material.userData.ownMap=1;lb.position.set(lx,sy,.0085);lb.userData.sign=idx;g.add(lb);signs.push(lb);}
  it.k=roomK;stops[idx]=mkStop(idx,pos,rotY,ow,oh,cy);
 }
 // ---------- sculpture ----------
 const SGEO={},OBST=[];
 let SBP=null;function sculptBuf(id){const r=BY[id];if(r&&r.ip){SBP=SBP||fetch("ip/sb.json").then(x=>x.json());return SBP.then(p=>{const s=atob(p[id]),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);return a.buffer})}return fetch("sculpt/"+id+".bin").then(x=>x.arrayBuffer())}
 function sculptGeo(id){return SGEO[id]||(SGEO[id]=sculptBuf(id).then(b=>{const dv=new DataView(b),nV=dv.getUint32(4,true),nT=dv.getUint32(8,true),f=i=>dv.getFloat32(12+i*4,true),lo=[f(0),f(1),f(2)],sz=[f(3),f(4),f(5)];
  const q=new Uint16Array(b,36,nV*3),p=new Float32Array(nV*3);for(let i=0;i<nV*3;i++)p[i]=lo[i%3]+q[i]/65535*sz[i%3];
  const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.BufferAttribute(p,3));g.setIndex(new THREE.BufferAttribute(new Uint16Array(b.slice(36+nV*6,36+nV*6+nT*6)),1));g.computeVertexNormals();g.computeBoundingBox();return g}))}
 function sculpt(r,idx,pos){
  const hgt=(r.h||170)/100,bust=hgt<1.1,ph=bust?Math.max(.9,1.55-hgt*.55):.32,sx=r.sx||.7,szz=r.sz||.7,pw=Math.max(sx,szz)+.3;
  const g=new THREE.Group();g.position.set(pos.x,(ph+hgt)/2,pos.z);scene.add(g);
  const plm=std({color:ST.wall==="white"?"#f3f1ec":"#d9d3c7",roughness:.6,envMapIntensity:.4});plm.userData.own=1;
  const pl=new THREE.Mesh(new THREE.BoxGeometry(pw,ph,pw),plm);pl.position.y=ph/2-(ph+hgt)/2;pl.userData.idx=idx;g.add(pl);arts.push(pl);
  const sh=new THREE.Mesh(new THREE.PlaneGeometry(pw*2.2,pw*2.2),new THREE.MeshBasicMaterial({map:blobTex(),transparent:true,depthWrite:false,opacity:.9}));sh.material.userData.own=1;sh.rotation.x=-Math.PI/2;sh.position.set(pos.x,.006,pos.z);scene.add(sh);
  const bronze=r.m==="bronze",sm=std(bronze?{color:"#3d2817",metalness:.45,roughness:.45,envMapIntensity:.6}:{color:"#ece7dd",roughness:.5,envMapIntensity:.6});sm.userData.own=1;
  const H=ST.H,sp=new THREE.SpotLight(0xfff1dc,2.2,0,.42,.7,0);sp.position.set(pos.x,H-.15,pos.z+1.4);sp.target.position.set(pos.x,ph+hgt*.55,pos.z);scene.add(sp);scene.add(sp.target);
  const it={r,mat:sm,big:true,w:pw,h:ph+hgt,ow:pw,oh:ph+hgt,g,lab:false,world:new THREE.Vector3(pos.x,(ph+hgt)/2,pos.z),setT(){},sculpt:true};placed.push(it);it.k=roomK;
  OBST.push({x:pos.x,z:pos.z,r:pw/2+.45});
  sculptGeo(r.id).then(geo=>{const m=new THREE.Mesh(geo,sm);m.position.y=ph-(ph+hgt)/2;m.userData.idx=idx;g.add(m);arts.push(m);prog()}).catch(()=>prog());
  stops[idx]=mkStop(idx,pos,0,Math.max(pw,.9),ph+hgt,Math.max(1.3,ph+hgt*.6));stops[idx].dist=Math.max(stops[idx].dist,2.2);
  {const s=stops[idx];s.base.set(pos.x,EYE,pos.z+Math.max(2.2,hgt*1.25+.6));s.pos.copy(s.base)}}
 function mkStop(idx,pos,rotY,w,h,cy){const Y=new THREE.Vector3(0,1,0),n=new THREE.Vector3(0,0,1).applyAxisAngle(Y,rotY),rt=new THREE.Vector3(1,0,0).applyAxisAngle(Y,rotY);
  const dist=Math.min(4.3,Math.max(1.3,Math.max(w,h*.95)*1.2+.5));
  return{idx,n,wp:new THREE.Vector3(pos.x,0,pos.z),ow:w,oh:h,base:new THREE.Vector3(pos.x+n.x*dist,EYE,pos.z+n.z*dist),rt,shift:w*.22+.3,pos:new THREE.Vector3(pos.x+n.x*dist,EYE,pos.z+n.z*dist),yaw:Math.atan2(n.x,n.z),pitch:Math.atan2(cy-EYE,dist),cy,dist}}
 // screen rectangle of a hung painting (frame included), for placing panels beside it
 function screenRect(i){const it=placed[i];if(!it)return null;const v=new THREE.Vector3();let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,behind=0;
  for(const [sx,sy] of [[-1,-1],[1,-1],[1,1],[-1,1]]){v.set(sx*it.ow/2,sy*it.oh/2,0);it.g.localToWorld(v);v.project(cam);if(v.z>1)behind++;const X=(v.x+1)/2*innerWidth,Y=(1-v.y)/2*innerHeight;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}
  return behind?null:{left:x0,top:y0,right:x1,bottom:y1}}
 // ---------- mouldings ----------
 function mould(prof,len,x,y,z,ry,m){const s=new THREE.Shape();s.moveTo(0,prof[0][1]);for(const [a,b] of prof)s.lineTo(a,b);s.lineTo(0,prof[prof.length-1][1]);s.closePath();
  const g=new THREE.ExtrudeGeometry(s,{depth:len,bevelEnabled:false,curveSegments:2});g.translate(0,0,-len/2);const me=new THREE.Mesh(g,m);me.position.set(x,y,z);me.rotation.y=ry;scene.add(me);return me}
 const SKIRT=[[0,0],[.024,0],[.024,.15],[.02,.165],[.014,.172],[.014,.19],[.008,.2],[0,.2]];
 const CORN=[[0,-.36],[.012,-.36],[.012,-.32],[.03,-.3],[.03,-.26],[.05,-.24],[.07,-.2],[.09,-.15],[.1,-.12],[.13,-.1],[.15,-.07],[.18,-.05],[.2,-.03],[.22,0],[0,0]];
 function runAround(prof,y,m,z0,z1,first,last,doorGap){const D=z0-z1,cz=(z0+z1)/2;
  mould(prof,D,-WD/2,y,cz,0,m);mould(prof,D,WD/2,y,cz,Math.PI,m);
  for(const [zw,isDoor,ry] of [[z0-.2,!first,Math.PI/2],[z1+.2,!last,-Math.PI/2]]){
   if(isDoor&&doorGap){const l=WD/2-DOOR/2;for(const s of [-1,1])mould(prof,l,s*(DOOR/2+l/2),y,zw,ry,m)}else mould(prof,WD,0,y,zw,ry,m)}}

 let loaded=0,want=0;function prog(){loaded++;$("wProg").textContent=loaded<want?`Hanging the pictures… ${loaded} of ${want}`:`All ${want} paintings are on the walls.`}
 let roomHangNow="classic",roomK=0;
 // ---------- room architecture ----------
 function buildRoom(k,Rm,gal,col,lay){CURCOL=col;roomHangNow=lay.hang;roomK=k;ST=lay.ST;WD=lay.W;DOOR=ST.door;RW[k]=WD;RS[k]=ST;
  const H=ST.H,z0=bounds[k],z1=bounds[k+1],D=z0-z1,cz=(z0+z1)/2,last=k===roomsC.length-1,first=k===0;
  const wt=wallTex(ST.wall,col),wm=std({map:wt,roughness:ST.wall==="damask"?.78:.92,envMapIntensity:.55});wm.userData.own=1;
  wm.map=wt.clone();wm.map.needsUpdate=true;const tile=ST.wall==="damask"?.7:ST.wall==="fabric"?1.2:2;wm.map.repeat.set(1/tile,1/tile);
  for(const s of [-1,1]){const m=shapeWall(D,H,null,wm);if(s<0){m.rotation.y=Math.PI/2;m.position.set(-WD/2-.2,0,cz)}else{m.rotation.y=-Math.PI/2;m.position.set(WD/2+.2,0,cz)}scene.add(m);walls.push(m)}
  for(const [zw,hasDoor,front] of [[z0,!first,true],[z1,!last,false]]){const m=shapeWall(WD+.4,H,hasDoor?{w:DOOR,h:ST.doorH,arch:ST.arch}:null,wm);m.position.set(0,0,front?zw-.2:zw);scene.add(m);walls.push(m);
   if(hasDoor)decorateDoor(zw,front)}
  ceiling(cz,D,H,col);
  {const ft=floorTex(ST.floor).clone();ft.needsUpdate=true;const tile=ST.floor==="concrete"?4:ST.floor==="chevron"?2.4:3;ft.repeat.set(WD/tile,D/tile);ft.offset.set(0,-z0/tile);
   const fm=std({map:ft,roughness:ST.floor==="concrete"?.32:.36,metalness:0,envMapIntensity:ST.floor==="concrete"?.9:.8});fm.userData.own=1;
   const fl=new THREE.Mesh(new THREE.PlaneGeometry(WD,D+.02),fm);fl.rotation.x=-Math.PI/2;fl.position.set(0,0,cz);scene.add(fl);floors.push(fl)}
  // ambient occlusion where walls meet floor and ceiling
  for(const s of [-1,1]){aoStrip(D,.9,s*(WD/2-.003),.45,cz,-s*Math.PI/2,[[0,0],[1,.42]]);aoStrip(D,1.1,s*(WD/2-.003),H-.55,cz,-s*Math.PI/2,[[0,.38],[1,0]])}
  for(const [zw,dir] of [[z0-.203,Math.PI],[z1+.203,0]]){aoStrip(WD,.9,0,.45,zw,dir,[[0,0],[1,.4]]);aoStrip(WD,1.1,0,ST.H-.55,zw,dir,[[0,.34],[1,0]])}
  // vertical darkening into the room corners
  for(const s of [-1,1])for(const [zc,ry] of [[z0-.2,s<0?Math.PI/2:-Math.PI/2],[z1+.2,s<0?Math.PI/2:-Math.PI/2]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(.9,H),new THREE.MeshBasicMaterial({color:0,alphaMap:hgradTex(),transparent:true,depthWrite:false,opacity:.5}));m.material.userData.own=1;
   const into=zc===z0-.2?-1:1;m.position.set(s*(WD/2-.004),H/2,zc+into*.45);m.rotation.y=ry;m.scale.x=(s<0?1:-1)*(into<0?1:-1);scene.add(m)}
  const fs=new THREE.Mesh(new THREE.PlaneGeometry(WD,D),new THREE.MeshBasicMaterial({map:edgeTex(),transparent:true,depthWrite:false}));fs.material.userData.own=1;fs.rotation.x=-Math.PI/2;fs.position.set(0,.004,cz);scene.add(fs);
  // skirting, cornice, rails
  const white=ST.wall==="white";
  const skM=white?std({color:"#e9e7e2",roughness:.6}):ST.dado?darkWood:std({color:shade(col,-.62),roughness:.42,envMapIntensity:.6});if(!white&&!ST.dado)skM.userData.own=1;
  if(white){for(const s of [-1,1])box(.012,.02,D,blackM,s*(WD/2-.006),.07,cz)}else runAround(SKIRT,0,skM,z0,z1,first,last,true);
  if(!white&&ST.ceil!=="cove")runAround(CORN,H,ST.ceil==="flat"?paintedWood:corniceM,z0,z1,first,last,false);
  if(ST.dado){const pm=std({map:panelTex(),roughness:.5});pm.userData.own=1;pm.map=panelTex().clone();pm.map.needsUpdate=true;pm.map.repeat.set(D/2.4,1);
   for(const s of [-1,1]){box(.04,1.1,D,pm,s*(WD/2-.02),.55,cz);box(.07,.06,D,darkWood,s*(WD/2-.035),1.12,cz)}
   for(const [zw0,dz] of [[z0,-1],[z1,1]]){const zw=zw0+dz*.2;const hasDoor=(dz<0&&!first)||(dz>0&&!last);const segs=hasDoor?[[-(WD/2+DOOR/2)/2,WD/2-DOOR/2-.2],[(WD/2+DOOR/2)/2,WD/2-DOOR/2-.2]]:[[0,WD]];
    for(const [x,l] of segs){const pm2=std({map:panelTex().clone(),roughness:.5});pm2.userData.own=1;pm2.map.needsUpdate=true;pm2.map.repeat.set(l/2.4,1);box(l,1.1,.04,pm2,x,.55,zw+dz*.02);box(l,.06,.07,darkWood,x,1.12,zw+dz*.035)}}}
  if(!white)for(const s of [-1,1])box(.035,.05,D,ST.frame==="gilt"?giltM:darkWood,s*(WD/2-.018),H-.62,cz);
  if(ST.rug&&D>=8){const rm=std({map:rugTex(),roughness:1});rm.userData.own=1;const rug=add(new THREE.PlaneGeometry(3.2,Math.min(5.5,D-3)),rm,0,.006,cz);rug.rotation.x=-Math.PI/2}
  if(D>=8&&!(lay.floor&&lay.floor.length))bench(cz);
  if(THREE.RectAreaLightUniformsLib){const lw=ST.ceil==="vault"?2.6:ST.ceil==="cove"?WD*.55:WD*.6,ll=D*.75;const L=new THREE.RectAreaLight(ST.ceil==="track"?0xfff6ea:0xfff1dc,(ST.ceil==="flat"?3.4:ST.ceil==="track"?4.2:5)*ST.amb,lw,ll);L.position.set(0,ST.ceil==="vault"?H+WD/2-.6:H+(ST.ceil==="cove"?.85:0)-.05,cz);L.lookAt(0,0,cz);scene.add(L)}
  else{const L=new THREE.PointLight(0xfff1dc,1.2,18,2);L.position.set(0,H-.4,cz);scene.add(L)}
  // paintings, in walking order
  let idx=placed.length;
  for(const x of lay.items){const pos=x.wall==="L"?new THREE.Vector3(-WD/2+.002,0,z0-x.u):x.wall==="R"?new THREE.Vector3(WD/2-.002,0,z0-x.u):x.wall==="F"?new THREE.Vector3(WD/2-x.u,0,z0-.202):new THREE.Vector3(x.u-WD/2,0,z1+.202);
   hang(x.r,idx++,pos,x.wall==="L"?Math.PI/2:x.wall==="R"?-Math.PI/2:x.wall==="F"?Math.PI:0,x.dm,x.y,lay.lab)}
  for(const f of lay.floor||[])sculpt(f.r,idx++,new THREE.Vector3(f.x,0,z0-f.u));
  // the room introduction panel, on the right as you come in
  const intro=lay.intro&&roomIntro(Rm);
  if(intro){const I=lay.intro,g=new THREE.Group();g.position.set(WD/2-.002,I.y,z0-I.u);g.rotation.y=-Math.PI/2;scene.add(g);
   const lightW=ST.wall==="white"||lum(col)>.5,bm=std({color:lightW?"#f4f1ea":"#efe9dd",roughness:.85,envMapIntensity:.4});bm.userData.own=1;
   const bd=new THREE.Mesh(new THREE.BoxGeometry(I.w,I.h,.012),bm);bd.position.z=.006;bd.userData.intro=k;g.add(bd);signs.push(bd);
   const words=intro.text.split(/\s+/).length,fs=words>95?38:words>75?41:44;
   const tp=textPlane([[intro.title,60,"600","#1d1710"],[intro.text,fs+3,"400","#2f271c"]],I.w-.02,I.h-.02,1000);tp.material.userData.own=1;tp.material.userData.ownMap=1;tp.position.z=.0125;tp.userData.intro=k;g.add(tp);signs.push(tp);
   const ws=new THREE.Mesh(new THREE.PlaneGeometry(I.w+1.1,I.h+1.2),poolM());ws.position.set(0,.15,.003);ws.renderOrder=-1;g.add(ws);
   introAt[k]={g,intro}}
  const c=Rm.items.filter(id=>BY[id]).length;
  const lightW=white||lum(col)>.5,ink=lightW?"#1d1710":"#f2eee6",sub=lightW?"#3b3125":"#e2d9c8",acc=lightW?"#7a5a1c":"#d4ab55";
  const ns=Rm.items.filter(id=>BY[id]&&BY[id].k==="s").length,np=c-ns,cnt=[np?`${np} painting${np>1?"s":""}`:"",ns?`${ns} sculpture${ns>1?"s":""}`:""].filter(Boolean).join(" · ");
  const wt2=textPlane([[`Room ${k+1}`,62,"600",acc],[Rm.name||`Room ${k+1}`,118,"600",ink]],2.5,.75,400);wt2.material.userData.own=1;wt2.material.userData.ownMap=1;
  {const eT=lay.items.filter(x=>x.wall==="E").reduce((a,x)=>Math.max(a,x.y+OH(x.dm)/2),0);
   if(!last){wt2.scale.setScalar(.5);wt2.position.set(0,Math.min(H-.22,(ST.doorH+.35+H)/2),z1+.212)}
   else if(!eT){wt2.scale.setScalar(.7);wt2.position.set(0,2.2,z1+.212)}
   else if(eT+.65<H-.1){wt2.scale.setScalar(.5);wt2.position.set(0,Math.min(H-.35,eT+.4),z1+.212)}
   else{wt2.scale.setScalar(.5);wt2.position.set(WD/2-1.1,2.2,z1+.212)}}
  scene.add(wt2);
  if(first){const ded=[gal.title||"A gallery",gal.forN?`For ${gal.forN}`:"",gal.fromN?`From ${gal.fromN}`:""].filter(Boolean);
   const dt=textPlane([[ded[0],96,"600",ink],...ded.slice(1).map(t=>[t,60,"400",acc])],3.2,1.6,400);dt.material.userData.own=1;dt.material.userData.ownMap=1;dt.scale.setScalar(.7);dt.position.set(0,Math.min(H-.7,2.3),z0-.212);dt.rotation.y=Math.PI;scene.add(dt)}
 }
 function hgradTex(){if(TX.hg)return TX.hg;const c=cnv(128,4),g=c.getContext("2d"),r=g.createLinearGradient(0,0,128,0);r.addColorStop(0,"#fff");r.addColorStop(1,"#000");g.fillStyle=r;g.fillRect(0,0,128,4);return TX.hg=new THREE.CanvasTexture(c)}

 function edgeTex(){if(TX.edge)return TX.edge;const c=cnv(256,256),g=c.getContext("2d");for(let i=0;i<4;i++){g.save();g.translate(128,128);g.rotate(i*Math.PI/2);const r=g.createLinearGradient(0,-128,0,-110);r.addColorStop(0,"rgba(0,0,0,.42)");r.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=r;g.fillRect(-128,-128,256,18);g.restore()}const t=new THREE.CanvasTexture(c);return TX.edge=t}
 function decorateDoor(zw,front){const inw=front?-1:1,face=front?zw-.2:zw+.2;
  const m=ST.doorcase==="wood"?darkWood:paintedWood;
  for(const side of [-1,1]){
   if(ST.doorcase)box(.18,ST.doorH+.1,.05,m,side*(DOOR/2+.09),(ST.doorH+.1)/2,face+inw*.025);
   if(ST.columns){const zc=face+inw*.5,xc=side*(DOOR/2+.6);add(new THREE.CylinderGeometry(.2,.23,ST.doorH+.1,28),marble,xc,(ST.doorH+.1)/2+.12,zc);box(.56,.16,.56,marble,xc,ST.doorH+.3,zc);box(.56,.12,.56,marble,xc,.06,zc)}}
  if(ST.doorcase){box(DOOR+.54,.2,.06,m,0,ST.doorH+.2,face+inw*.03);if(ST.wall==="damask")box(DOOR+.9,.1,.12,m,0,ST.doorH+.35,face+inw*.06)}
  if(ST.arch){const a=new THREE.Mesh(new THREE.TorusGeometry(DOOR/2+.08,.08,8,32,Math.PI),marble);a.position.set(0,ST.doorH-DOOR/2,face+inw*.04);scene.add(a)}
  const th=std({color:ST.floor==="concrete"?"#9a9894":"#d9d2c4",roughness:.3});th.userData.own=1;box(DOOR,.012,.4,th,0,.006,zw)}
 function ceiling(cz,D,H,col){
  const cm=std({color:ST.wall==="white"?"#eceae6":"#ddd5c4",roughness:.95,side:THREE.DoubleSide,envMapIntensity:.4});cm.userData.own=1;
  if(ST.ceil==="vault"){const r=WD/2+.2,g=new THREE.CylinderGeometry(r,r,D,48,1,true,Math.PI/2,Math.PI);const v=new THREE.Mesh(g,cm);v.rotation.x=Math.PI/2;v.position.set(0,H,cz);scene.add(v);for(const [zz,ry] of [[cz-D/2+.01,0],[cz+D/2-.01,Math.PI]]){const lu=new THREE.Mesh(new THREE.CircleGeometry(r,48,0,Math.PI),cm);lu.position.set(0,H,zz);lu.rotation.y=ry;scene.add(lu)}
   const sg=new THREE.CylinderGeometry(r-.03,r-.03,D*.82,16,1,true,Math.PI-.24,.48),sm=new THREE.MeshBasicMaterial({map:gridTex().clone(),side:THREE.DoubleSide,color:"#fff6e6"});sm.userData.own=1;sm.map.needsUpdate=true;sm.map.wrapS=sm.map.wrapT=THREE.RepeatWrapping;sm.map.repeat.set(3,D*.82/1.2);const sk=new THREE.Mesh(sg,sm);sk.rotation.x=Math.PI/2;sk.position.set(0,H,cz);scene.add(sk);
   for(const s of [-1,1])box(.12,.18,D,giltM,s*(WD/2-.04),H+.02,cz)}
  else if(ST.ceil==="cove"){const r=.9;for(const s of [-1,1]){const p=add(new THREE.PlaneGeometry(r*Math.SQRT2,D),cm,s*(WD/2-r/2),H+r/2,cz);p.rotation.set(Math.PI/2,0,0);p.rotateOnWorldAxis(new THREE.Vector3(0,0,1),-s*Math.PI/4)}
    for(const [zz,s] of [[cz-D/2+.01,1],[cz+D/2-.01,-1]]){const p=add(new THREE.PlaneGeometry(WD,r*Math.SQRT2),cm,0,H+r/2,zz+s*r/2);p.rotation.set(-s*Math.PI/4,0,0)}
   const top=add(new THREE.PlaneGeometry(WD+.4-2*r,D),cm,0,H+r,cz);top.rotation.x=Math.PI/2;
   const lm=new THREE.MeshBasicMaterial({map:gridTex().clone(),color:"#fff8ec"});lm.userData.own=1;lm.map.needsUpdate=true;lm.map.wrapS=lm.map.wrapT=THREE.RepeatWrapping;lm.map.repeat.set(WD*.55/1.2,D*.72/1.2);const ll=add(new THREE.PlaneGeometry(WD*.55,D*.72),lm,0,H+r-.01,cz);ll.rotation.x=Math.PI/2;
   for(const s of [-1,1])box(.1,.1,D,giltM,s*(WD/2+.2-.06),H-.02,cz)}
  else{const top=add(new THREE.PlaneGeometry(WD+.4,D),cm,0,H,cz);top.rotation.x=Math.PI/2;
   if(ST.ceil==="flat"){for(const s of [-1,1])box(.16,.16,D,paintedWood,s*(WD/2-.06),H-.08,cz);
    const ch=new THREE.Group();ch.position.set(0,H-.7,cz);scene.add(ch);const gm=giltM;ch.add(new THREE.Mesh(new THREE.TorusGeometry(.45,.025,8,32),gm));ch.children[0].rotation.x=Math.PI/2;
    for(let i=0;i<8;i++){const a=i/8*Math.PI*2,b=new THREE.Mesh(new THREE.SphereGeometry(.05,12,8),new THREE.MeshBasicMaterial({color:"#fff3d6"}));b.position.set(Math.cos(a)*.45,.08,Math.sin(a)*.45);ch.add(b)}
    const rod=new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,.9,6),gm);rod.position.y=.45;ch.add(rod)}
   else{for(const s of [-1,1]){box(.05,.05,D,blackM,s*Math.max(1.2,WD/2-1.2),H-.05,cz);for(let z=z0f(cz,D)+1;z<z0f(cz,D)+D-.5;z+=1.8){const fx=new THREE.Mesh(new THREE.CylinderGeometry(.05,.06,.18,12),blackM);fx.position.set(s*Math.max(1.2,WD/2-1.2),H-.18,z);fx.rotation.z=s*.7;scene.add(fx)}}}}
 }
 const z0f=(cz,D)=>cz-D/2;
 function bench(cz){const kind=ST.bench;
  if(kind==="slab"){box(2.4,.08,.5,std({color:"#8a6440",roughness:.5,envMapIntensity:.5}),0,.44,cz);box(.08,.4,.42,blackM,-1,.2,cz);box(.08,.4,.42,blackM,1,.2,cz)}
  else{const lm=std({color:kind==="settee"?"#3a2213":"#4a1414",roughness:.85,envMapIntensity:.3});lm.userData.own=1;
   box(2.2,.16,.62,lm,0,.42,cz);box(2.24,.04,.66,darkWood,0,.33,cz);for(const x of [-1,1])for(const z of [-.26,.26])box(.06,.31,.06,darkWood,x,.155,cz+z);
   if(kind==="settee")box(2.2,.45,.1,lm,0,.72,cz-.28)}
  const s=new THREE.Mesh(new THREE.PlaneGeometry(3,1.4),new THREE.MeshBasicMaterial({map:blobTex(),transparent:true,depthWrite:false,opacity:.8}));s.material.userData.own=1;s.rotation.x=-Math.PI/2;s.position.set(0,.007,cz);scene.add(s)}
 const lum=hex=>{const n=parseInt(hex.slice(1),16);return(.299*(n>>16&255)+.587*(n>>8&255)+.114*(n&255))/255};

 let plans=[];
 let introAt=[],lastGal=null;
 function build(rooms,gal,keep){const kp=keep&&scene?{k:roomOf(cam.position.z),x:cam.position.x,f:(bounds[roomOf(cam.position.z)]-cam.position.z)/(bounds[roomOf(cam.position.z)]-bounds[roomOf(cam.position.z)+1]),yaw,pitch}:null;lastGal=gal;
  dispose();ST=STY[gal.style]||STY.ng;DOOR=ST.door;R.toneMappingExposure=ST.expo;
  scene=new THREE.Scene();scene.background=new THREE.Color("#100c08");scene.environment=ENV;scene.fog=new THREE.Fog("#100c08",30,80);
  scene.add(new THREE.HemisphereLight(0xfff4e6,0x3a2a1a,(ENV?.25:.6)*ST.amb));
  arts=[];signs=[];walls=[];stops=[];placed=[];OBST.length=0;bounds=[0];roomsC=rooms;ringGroups=[];loaded=0;want=rooms.reduce((a,R)=>a+R.items.length,0);$("wProg").textContent=`Hanging the pictures… 0 of ${want}`;
  plans=rooms.map((Rm,k)=>layoutRoom(Rm,gal,k===rooms.length-1));plans.forEach(p=>bounds.push(bounds[bounds.length-1]-p.D));introAt=[];
  floors=[];RW.length=0;RS.length=0;
  rooms.forEach((Rm,k)=>buildRoom(k,Rm,gal,roomColour(Rm),plans[k]));floor=floors[0];
  yaw=0;pitch=0;zoomK=1;zoomT=1;cam.position.set(0,EYE,-.5);path=null;cur=-1;cardFor=-1;shownRoom=-1;setNow();hideCard();
  if(kp&&kp.k<rooms.length){const k=kp.k;cam.position.set(kp.x,EYE,bounds[k]-kp.f*(bounds[k]-bounds[k+1]));yaw=kp.yaw;pitch=kp.pitch;let t=0;while(!ok(cam.position.x,cam.position.z)&&t++<20)cam.position.x*=.8}
  else $("wRoom").style.visibility="hidden";resize();start()}

 function labelRect(i){const it=placed[i];if(!it)return null;const v=new THREE.Vector3(),lx=it.ow/2+LGAP,ly=it.sy,lh=LBL*.66;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  for(const [sx,sy] of [[0,-1],[1,-1],[1,1],[0,1]]){v.set(lx+sx*LBL,ly+sy*lh/2,0);it.g.localToWorld(v);v.project(cam);const X=(v.x+1)/2*innerWidth,Y=(1-v.y)/2*innerHeight;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}return{left:x0,top:y0,right:x1,bottom:y1}}
 const roomOf=z=>{for(let k=0;k<bounds.length-1;k++)if(z<=bounds[k]&&z>bounds[k+1])return k;return Math.max(0,bounds.length-2)};
 const ok=(x,z)=>{const kk=roomOf(z),ww=RW[kk]||WD;if(Math.abs(x)>ww/2-.5||z>-.5||z<bounds[bounds.length-1]+.5)return false;for(const o of OBST)if((x-o.x)**2+(z-o.z)**2<o.r*o.r)return false;for(let k=1;k<bounds.length-1;k++)if(Math.abs(z-bounds[k])<.75&&Math.abs(x)>DOOR/2-.35)return false;return true};
 // walking routes go around sculpture plinths
 function detour(a,b,out){let hit=null,ht=1;const dx=b.x-a.x,dz=b.z-a.z,L2=dx*dx+dz*dz||1e-9;
  for(const o of OBST){const t=Math.max(0,Math.min(1,((o.x-a.x)*dx+(o.z-a.z)*dz)/L2)),px=a.x+dx*t-o.x,pz=a.z+dz*t-o.z;if(px*px+pz*pz<o.r*o.r&&t>0&&t<1&&t<ht){ht=t;hit=o}}
  if(!hit){out.push(b);return}
  const side=(b.x+a.x)/2>=hit.x?1:-1,kk=roomOf(hit.z),ww=RW[kk]||WD,x=hit.x+side*Math.min(hit.r+.2,ww/2-.55),dirz=Math.sign(dz)||-1;
  const w1=new THREE.Vector3(x,EYE,hit.z-dirz*hit.r),w2=new THREE.Vector3(x,EYE,hit.z+dirz*hit.r);
  out.push(w1);out.push(w2);detour(w2,b,out)}
 function goIntro(k){const a=introAt[k];if(!a)return;const g=a.g,I=plans[k]&&plans[k].intro;const s=mkStop(-1,new THREE.Vector3(g.position.x,0,g.position.z),-Math.PI/2,I?I.w:1.1,I?I.h:1.3,g.position.y);
  let d=fitDist(s.ow*1.15,s.oh*1.15),p=new THREE.Vector3();for(let j=0;j<30;j++){p.copy(s.wp).addScaledVector(s.n,d);p.y=EYE;if(ok(p.x,p.z))break;d+=.05}s.pos.copy(p);s.noCard=true;eyeT=Math.max(EYE,Math.min(roomH()-.4,g.position.y));if(window.onEyeChange)onEyeChange(eyeT);travel(s.pos,s)}
 // --- 6: doorways: a click through an open doorway walks you into that room
 function doorAt(e,hd){const r=cv.getBoundingClientRect();ndc.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);ray.setFromCamera(ndc,cam);const o=ray.ray.origin,d=ray.ray.direction;let best=null;
  for(let k=1;k<bounds.length-1;k++){if(Math.abs(d.z)<1e-4)continue;const t=(bounds[k]-o.z)/d.z;if(t<=.2||(hd!==undefined&&t>hd+.25))continue;const p=o.clone().addScaledVector(d,t),S=RS[k]||ST;if(Math.abs(p.x)<S.door/2-.05&&p.y>0&&p.y<S.doorH-.05&&(!best||t<best.t))best={k,t}}return best}
 function goDoor(k){const fwd=cam.position.z>bounds[k],S=fwd?bounds[k]-Math.min(3,(bounds[k]-bounds[k+1])/2):bounds[k]+Math.min(3,(bounds[k-1]-bounds[k])/2);path=null;zoomT=1;travel(new THREE.Vector3(0,EYE,S),{yaw:fwd?0:Math.PI,noCard:true})}
 function travel(dest,stop){zoomT=1;const raw=[],a=roomOf(cam.position.z),b=roomOf(dest.z);const pts=raw;
  if(a!==b){const s=b>a?1:-1;for(let k=a;k!==b;k+=s){const zb=bounds[s>0?k+1:k];pts.push(new THREE.Vector3(0,EYE,zb+1.3*s),new THREE.Vector3(0,EYE,zb-1.3*s))}}
  pts.push(dest.clone());const route=[];let prev=cam.position.clone();for(const p of pts){detour(prev,p,route);prev=p}path={pts:route,stop};hideCard()}
 function fitDist(ow,oh){const tv=Math.tan(baseFov*Math.PI/360),th=tv*cam.aspect;return Math.max(.6,oh/2/tv/.86,ow/2/th/.86)}
 function closeBase(s){if(placed[s.idx]&&placed[s.idx].sculpt)return;let d=fitDist(s.ow,s.oh);const p=new THREE.Vector3();for(let k=0;k<40;k++){p.copy(s.wp).addScaledVector(s.n,d);p.y=EYE;if(ok(p.x,p.z))break;d=d>1.2?d-.1:d+.05}s.base.copy(p)}
 function go(i,direct){if(!stops.length)return;cur=(i+stops.length)%stops.length;const s=stops[cur],wide=false;closeBase(s);s.pos.copy(s.base);{const it=placed[cur],H=it&&RS[it.k]?RS[it.k].H:ST.H;eyeT=Math.max(EYE,Math.min(H-.4,s.cy));if(window.onEyeChange)onEyeChange(eyeT)}let k=0;while(!ok(s.pos.x,s.pos.z)&&k++<10)s.pos.addScaledVector(s.rt,-s.shift/10);travel(s.pos,s);setNow()}
 const angD=(a,b)=>{let d=b-a;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;return d};
 function setNow(){const el=$("wNow");if(cur<0){el.textContent="Start the tour →";return}el.innerHTML=`${cur+1} / ${stops.length} · <b></b>`;el.querySelector("b").textContent=placed[cur].r.t}
 function showCard(i,open,si=-1){const r=placed[i].r,n=NOTES[r.id];const sr=screenRect(i),c0=$("wCard");c0.classList.toggle("left",!!sr&&innerWidth>700&&(sr.left+sr.right)/2>innerWidth*.55);$("wDet").innerHTML=(si>=0&&n?`<div class="spotbox"><b>✦ ${esc(n.spots[si].t)}</b>${esc(n.spots[si].d)}</div>`:"")+detailsHTML(r,true)+`<button class="more" id="wMore">Show details</button>`;const lg=$("wDet").querySelector("[data-lcgo]");if(lg&&si>=0)lg.dataset.spot=si;const c=$("wCard");c.classList.toggle("min",!open&&innerWidth<=700);c.classList.add("show");cardFor=i;$("wMore").onclick=()=>c.classList.remove("min")}
 function showIntroCard(k){const a=introAt[k];if(!a)return;$("wDet").innerHTML=`<h3>${esc(a.intro.title)}</h3><div class="about">${a.intro.text.split("\n").map(p=>`<p>${esc(p)}</p>`).join("")}</div>`;const c=$("wCard");c.classList.remove("min","left");c.classList.add("show");cardFor=-2}
 // a short summary (about 50–75 words) for the pop-up on the wall label
 function summaryOf(r){const n=NOTES[r.id];if(n&&n.about){const ps=n.about.split("\n").map(x=>x.trim()).filter(Boolean),sent=ps.join(" ").split(/(?<=[.!?])\s+(?=[A-Z"'(‘“])/);let out="",w=0;
   for(const x of sent){const k=x.trim().split(/\s+/).length;if(w>=40&&w+k>80)break;out+=(out?" ":"")+x.trim();w+=k;if(w>=75)break}return out}
  const bits=[];const who=r.a&&r.a!=="Unknown artist"?r.a:"an unknown artist";bits.push(`${r.k==="s"?"A sculpture":"A work"} by ${who}${r.d?`, made in ${r.d}`:""}.`);
  if(r.ab||r.ad)bits.push(`${r.a} lived from ${r.ab||"?"} to ${r.ad||"?"}.`);if((r.mv||[]).length)bits.push(`It belongs to ${r.mv.slice(0,2).join(" and ")}.`);else if(r.p)bits.push(`It comes from the ${r.p.replace(/^the /i,"")}.`);
  if((r.g||[]).length)bits.push(`Its genre is ${r.g.slice(0,2).join(" and ")}.`);const c=(r.c||[]).filter(x=>!/\(\d{4}/.test(x));if(c.length)bits.push(`It is in the collection of the ${c[c.length-1].replace(/^the /i,"")}.`);
  return bits.join(" ")}
 function showSum(i){const it=placed[i];if(!it)return;const r=it.r,life=(r.ab||r.ad)?` (${esc(r.ab||"?")}–${esc(r.ad||"?")})`:"";const sr=screenRect(i),c=$("wCard");c.classList.toggle("left",!!sr&&innerWidth>700&&(sr.left+sr.right)/2>innerWidth*.55);
  $("wDet").innerHTML=`<h3>${esc(r.t)}${r.d?` <span class="dt">(${esc(r.d)})</span>`:""}</h3><div class="who">${esc(r.a||"Unknown artist")}${life}</div><div class="about sum"><p>${esc(summaryOf(r))}</p></div><div class="sumb">${it.sculpt?"":`<button class="lcgo" id="wSumMag">🔍 Magnify</button>`}<button class="lcgo" id="wSumFull">Full details</button></div>`;
  c.classList.remove("min");c.classList.add("show");cardFor=i;$("wSumFull").onclick=()=>showCard(i,true);const mg=$("wSumMag");if(mg)mg.onclick=()=>setMag(true)}
 function hideCard(){$("wCard").classList.remove("show");cardFor=-1}
 $("wCardX").onclick=hideCard;$("wNext").onclick=()=>go(cur+1);$("wPrev").onclick=()=>go(cur<0?stops.length-1:cur-1);
 const ray=new THREE.Raycaster(),ndc=new THREE.Vector2();let down=null;
 function spotAt(h){if(!SPOTS||!h||h.object.userData.idx===undefined||!h.uv||h.distance>7)return -1;const it=placed[h.object.userData.idx],n=NOTES[it.r.id];if(!n)return -1;
  const u=h.uv.x,v=1-h.uv.y,m=Math.min(it.w,it.h);let best=-1,bd=1e9;n.spots.forEach((sp,i)=>{const d=Math.hypot((u-sp.x)*it.w,(v-sp.y)*it.h);if(d<Math.max(sp.r*m,.06)&&d<bd){bd=d;best=i}});return best}
 function pick(e){const r=cv.getBoundingClientRect();ndc.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);ray.setFromCamera(ndc,cam);return ray.intersectObjects([...signs,...arts,...walls,...floors])[0]}

 let arranging=false,adrag=null,eyeT=EYE;
 function roomH(){const k=roomOf(cam.position.z);return RS[k]?RS[k].H:ST.H}
 function setEyeT(v){eyeT=Math.max(.9,Math.min(roomH()-.35,v));if(window.onEyeChange)onEyeChange(eyeT)}
 function eyeFor(s){return eyeT}
 function dragTo(e){const it=placed[adrag.i],k=it.k,z0=bounds[k],z1=bounds[k+1],H=RS[k].H,WD=RW[k],r=cv.getBoundingClientRect();ndc.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);ray.setFromCamera(ndc,cam);
  const o=ray.ray.origin,d=ray.ray.direction;let best=null;
  const tryP=(wall,t)=>{if(!(t>0))return;const p=o.clone().addScaledVector(d,t);if(p.y<0||p.y>H)return;if(wall==="E"||wall==="F"){if(Math.abs(p.x)>WD/2)return}else if(p.z>z0-.2||p.z<z1+.2)return;if(!best||t<best.t)best={wall,t,p}};
  if(d.x<0)tryP("L",(-WD/2-o.x)/d.x);if(d.x>0)tryP("R",(WD/2-o.x)/d.x);if(d.z<0)tryP("E",(z1+.2-o.z)/d.z);if(d.z>0)tryP("F",(z0-.2-o.z)/d.z);
  if(!best)return;const hw=it.ow/2+.05,hh=it.oh/2+.05,cl=(v,a,b)=>Math.max(a,Math.min(b,v)),snap=v=>Math.round(v/.05)*.05,p=best.p,y=snap(cl(p.y-adrag.dy,hh,H-hh));
  if(best.wall==="E"){it.g.position.set(snap(cl(p.x,-WD/2+hw,WD/2-hw)),y,z1+.202);it.g.rotation.y=0}
  else if(best.wall==="F"){it.g.position.set(snap(cl(p.x,-WD/2+hw,WD/2-hw)),y,z0-.202);it.g.rotation.y=Math.PI}
  else{const s=best.wall==="L"?-1:1;it.g.position.set(s*(WD/2-.002),y,snap(cl(p.z,z1+.2+hw,z0-.2-hw)));it.g.rotation.y=-s*Math.PI/2}
  it.wall=best.wall;adrag.moved=true}
 function dropDrag(){const i=adrag.i,it=placed[i],moved=adrag.moved;adrag=null;cv.classList.remove("drag");if(!moved||!it.wall)return;
  const k=it.k,R=roomsC[k],P=plans[k];if(!R.pos){R.pos={};for(const x of P.items)R.pos[x.r.id]=posOf(x,P.ST);R.len=+P.D.toFixed(2)}
  const g=it.g,u=it.wall==="E"?g.position.x+RW[k]/2:it.wall==="F"?RW[k]/2-g.position.x:bounds[k]-g.position.z;{const old=R.pos[it.r.id];R.pos[it.r.id]=[it.wall,+u.toFixed(3),+g.position.y.toFixed(3)].concat(old&&old[3]?[old[3]]:[])}
  it.world.copy(g.position);stops[i]=mkStop(i,new THREE.Vector3(g.position.x,0,g.position.z),g.rotation.y,it.ow,it.oh,g.position.y);it.wall=null;if(window.onArranged)onArranged(k)}
 const pts=new Map();let pinch=null,lastTap={t:0,i:-1};
 const MAG={on:false,z:3,id:null,el:null,img:null};
 function setMag(v){MAG.on=v;const b=$("wMag");if(b){b.setAttribute("aria-pressed",v);b.classList.toggle("on",v)}cv.classList.toggle("mag",v);if(!MAG.el){MAG.el=document.createElement("div");MAG.el.id="wLoupe";MAG.img=document.createElement("img");MAG.img.alt="";MAG.img.referrerPolicy="no-referrer";MAG.el.appendChild(MAG.img);$("walk").appendChild(MAG.el)}
  MAG.el.classList.remove("show");if(v){hideTip();const t=$("wMagHint");if(t){t.classList.add("show");clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove("show"),3200)}if(innerWidth<=700)hideCard();const cx=innerWidth/2,cy=innerHeight/2;loupeAt(cx,cy,coarse)}}
 function loupeAt(x,y,touch){const r=cv.getBoundingClientRect();ndc.set((x-r.left)/r.width*2-1,-(y-r.top)/r.height*2+1);ray.setFromCamera(ndc,cam);const h=ray.intersectObjects(arts)[0],L=MAG.el;
  if(!h||!h.uv||!placed[h.object.userData.idx]||placed[h.object.userData.idx].sculpt||h.object.geometry.type!=="PlaneGeometry"){L.classList.remove("show");return}
  const it=placed[h.object.userData.idx],m=h.object,P=(a,b)=>{const v=new THREE.Vector3(a,b,0);m.localToWorld(v);v.project(cam);return[(v.x+1)/2*r.width,(1-v.y)/2*r.height]};
  const [lx,ly]=P(-it.w/2,0),[rx,ry]=P(it.w/2,0),[tx,ty]=P(0,it.h/2),[bx,by]=P(0,-it.h/2),pw=Math.hypot(rx-lx,ry-ly),ph=Math.hypot(bx-tx,by-ty);
  if(MAG.id!==it.r.id){MAG.id=it.r.id;const id=it.r.id,rr=it.r;MAG.img.src=TH[id]||"";imgURL(id).then(u=>{if(u&&MAG.id===id)MAG.img.src=u;if(rr.f&&typeof hiURL==="function"){const hi=new Image();hi.referrerPolicy="no-referrer";hi.onload=()=>{if(MAG.id===id&&hi.naturalWidth>1500)MAG.img.src=hi.src};hi.src=hiURL(rr)}})}
  const R=L.offsetWidth/2||120,Z=MAG.z,u=h.uv.x,v=1-h.uv.y;MAG.img.style.width=pw*Z+"px";MAG.img.style.height=ph*Z+"px";MAG.img.style.left=(R-u*pw*Z)+"px";MAG.img.style.top=(R-v*ph*Z)+"px";
  L.style.left=(x+r.left-R)+"px";L.style.top=(y+r.top-R-(touch?R+30:0))+"px";L.classList.add("show")}
 cv.addEventListener("pointerdown",e=>{if(MAG.on){e.preventDefault();cv.setPointerCapture(e.pointerId);down={lx:e.clientX,ly:e.clientY,moved:99};loupeAt(e.clientX,e.clientY,e.pointerType!=="mouse");return}pts.set(e.pointerId,{x:e.clientX,y:e.clientY});cv.setPointerCapture(e.pointerId);hideTip();if(pts.size===2){const [a,b]=[...pts.values()];pinch={d:Math.hypot(a.x-b.x,a.y-b.y)};down=null;adrag=null;return}
  if(arranging){const h=pick(e);if(h&&h.object.userData.idx!==undefined){const it=placed[h.object.userData.idx];adrag={i:h.object.userData.idx,dy:h.point.y-it.g.position.y,moved:false};cv.classList.add("drag");hideCard();down=null;return}}down={lx:e.clientX,ly:e.clientY,moved:0}});
 cv.addEventListener("pointermove",e=>{
  if(MAG.on){if(e.pointerType==="mouse"||down)loupeAt(e.clientX,e.clientY,e.pointerType!=="mouse");return}
  if(pts.has(e.pointerId))pts.set(e.pointerId,{x:e.clientX,y:e.clientY});
  if(adrag){dragTo(e);return}
  if(pinch&&pts.size===2){const [a,b]=[...pts.values()],d=Math.hypot(a.x-b.x,a.y-b.y);zoomT=Math.max(1,Math.min(6,zoomT*d/pinch.d));zoomK=zoomT;pinch.d=d;return}
  if(down){const dx=e.clientX-down.lx,dy=e.clientY-down.ly;down.lx=e.clientX;down.ly=e.clientY;down.moved+=Math.abs(dx)+Math.abs(dy);
   if(down.moved>6){cv.classList.add("drag");path=null;const s=e.pointerType==="touch"?.006:.0035;yaw+=dx*s/zoomK;pitch=0}return}
  if(e.pointerType!=="mouse")return;const h=pick(e);
  if(arranging){cv.classList.toggle("hot",!!(h&&h.object.userData.idx!==undefined));hideTip();return}
  const sg=h&&(h.object.userData.sign!==undefined||h.object.userData.intro!==undefined),pt=h&&h.object.userData.idx!==undefined,si=pt?spotAt(h):-1;
  cv.classList.toggle("hot",!!(sg||pt||(h&&!sg&&!pt&&doorAt(e,h.distance))));if(!h){hideTip();return}
  if(si>=0){const it=placed[h.object.userData.idx];showSpotTip(it.r,NOTES[it.r.id].spots[si],e.clientX,e.clientY,screenRect(h.object.userData.idx))}
  else if(pt&&!placed[h.object.userData.idx].lab&&h.distance<9){const i=h.object.userData.idx;showTip(placed[i].r,e.clientX,e.clientY,screenRect(i))}
  else if(h.object.userData.intro!==undefined){hideTip()}
  else hideTip()});
 cv.addEventListener("pointerleave",()=>{hideTip();if(MAG.on&&MAG.el)MAG.el.classList.remove("show")});{const b=$("wMag");if(b)b.onclick=()=>setMag(!MAG.on)}
 const lift=e=>{pts.delete(e.pointerId);if(pts.size<2)pinch=null};cv.addEventListener("pointercancel",e=>{lift(e);down=null;if(adrag)dropDrag()});
 cv.addEventListener("pointerup",e=>{lift(e);if(adrag){dropDrag();return}cv.classList.remove("drag");if(!down)return;const quick=down.moved<8;down=null;if(!quick)return;if(MAG.on)return;const h=pick(e);if(!h){const dh=doorAt(e);if(dh)goDoor(dh.k);return}
  if(h.object.userData.intro!==undefined){goIntro(h.object.userData.intro);return}
  if(h.object.userData.sign!==undefined){const si=h.object.userData.sign;if(cam.position.distanceTo(stops[si].pos)<.8&&!path){showSum(si);return}go(si,true);return}
  if(h.object.userData.idx!==undefined){const pi=h.object.userData.idx,now=performance.now();if(lastTap.i===pi&&now-lastTap.t<420){lastTap={t:0,i:-1};path=null;hideCard();openLC(placed[pi].r.id,-1);return}lastTap={t:now,i:pi};const si=spotAt(h);if(si>=0){hideTip();showCard(h.object.userData.idx,true,si);return}if(cur===pi&&!path&&cam.position.distanceTo(stops[pi].pos)<.6){showSum(pi);return}go(pi,true);return}
  {const dh=doorAt(e,h.distance);if(dh){goDoor(dh.k);return}}
  if(floors.includes(h.object)){const ww=RW[roomOf(h.point.z)]||WD;let x=Math.max(-ww/2+.6,Math.min(ww/2-.6,h.point.x)),z=Math.max(bounds[bounds.length-1]+.6,Math.min(-.6,h.point.z));
   for(let k=1;k<bounds.length-1;k++)if(Math.abs(z-bounds[k])<.85&&Math.abs(x)>DOOR/2-.35)z=bounds[k]+(z>bounds[k]?.95:-.95);
   travel(new THREE.Vector3(x,EYE,z),null)}});
 cv.addEventListener("wheel",e=>{e.preventDefault();if(MAG.on){MAG.z=Math.max(1.5,Math.min(10,MAG.z*Math.exp(-e.deltaY*.003)));loupeAt(e.clientX,e.clientY,false);return}if(e.ctrlKey||e.altKey||zoomT>1.01&&e.shiftKey){zoomT=Math.max(1,Math.min(6,zoomT*Math.exp(-e.deltaY*.01)));return}path=null;if(zoomT>1.01){zoomT=Math.max(1,zoomT*Math.exp(-e.deltaY*.004));return}move(0,-Math.sign(e.deltaY)*.6)},{passive:false});
 addEventListener("keydown",e=>{if(!running||LC.id||e.target.tagName==="INPUT")return;if(e.target.tagName==="BUTTON"&&(e.key===" "||e.key==="Enter"))return;keys[e.key.toLowerCase()]=true;
  if(e.key==="Escape"){if(MAG.on)setMag(false);else if(zoomT>1.01)zoomT=1;else hideCard()}if(e.key==="+"||e.key==="=")zoomT=Math.min(6,zoomT*1.35);if(e.key==="-"||e.key==="_")zoomT=Math.max(1,zoomT/1.35);if(e.key==="n"||e.key==="]")go(cur+1);if(e.key==="p"||e.key==="[")go(cur<0?stops.length-1:cur-1);
  if(["arrowup","arrowdown","arrowleft","arrowright"," "].includes(e.key.toLowerCase()))e.preventDefault()});
 addEventListener("keyup",e=>{keys[e.key.toLowerCase()]=false});
 function move(st,fw){const sx=Math.sin(yaw),cz=Math.cos(yaw),dx=-sx*fw+cz*st,dz=-cz*fw-sx*st,p=cam.position;if(ok(p.x+dx,p.z+dz)){p.x+=dx;p.z+=dz}else if(ok(p.x+dx,p.z))p.x+=dx;else if(ok(p.x,p.z+dz))p.z+=dz}
 let baseFov=65;function resize(){const w=innerWidth,h=innerHeight;R.setSize(w,h,false);cam.aspect=w/h;baseFov=w<h?78:65;cam.fov=baseFov/zoomK;cam.updateProjectionMatrix()}
 addEventListener("resize",resize);
 let last=0,chk=0;
 function start(){running=true;last=performance.now();R.setAnimationLoop(tick)}
 function stop(){running=false;R.setAnimationLoop(null);if(MAG.on)setMag(false)}
 function upgrade(){const p=cam.position;for(const it of ringGroups)it.rings.visible=SPOTS&&p.distanceTo(it.world)<6.5;
  for(const it of placed){if(it.big)continue;if(p.distanceTo(it.world)<15){it.big=true;imgURL(it.r.id).then(u=>loader.load(u,t=>{const old=it.mat.map;it.setT(t);if(old&&old!==t)old.dispose()}))}}}
 function tick(now){const dt=Math.min(.05,(now-last)/1000);last=now;
  const ev=(keys.arrowup?1:0)-(keys.arrowdown?1:0);if(ev)setEyeT(eyeT+ev*1.1*dt);const f=(keys.w?1:0)-(keys.s?1:0),st=(keys.d?1:0)-(keys.a?1:0),tr=(keys.arrowright?1:0)-(keys.arrowleft?1:0);
  if(Math.abs(zoomT-zoomK)>.001){zoomK+=(zoomT-zoomK)*Math.min(1,dt*8);if(Math.abs(zoomT-zoomK)<.002)zoomK=zoomT;cam.fov=baseFov/zoomK;cam.updateProjectionMatrix();$("wZoom").classList.toggle("show",zoomK>1.05);$("wZoomV").textContent="×"+zoomK.toFixed(1)}
  if(f||st||tr){path=null;zoomT=1;yaw-=tr*1.8*dt;move(st*3*dt,f*3.2*dt)}
  if(path){const tgt=path.pts[0],p=cam.position,v=new THREE.Vector3(tgt.x-p.x,0,tgt.z-p.z),d=v.length(),fin=path.pts.length===1,sp=Math.min(6,1+d*2.2)*dt;
   let wy=yaw,wp=0;if(fin&&path.stop){wy=path.stop.yaw}else if(d>.3)wy=Math.atan2(-v.x,-v.z);
   yaw+=angD(yaw,wy)*Math.min(1,dt*(fin?3.2:5));pitch+=(wp-pitch)*Math.min(1,dt*3);
   if(d<=sp){p.x=tgt.x;p.z=tgt.z;if(!fin)path.pts.shift();else if(Math.abs(angD(yaw,wy))<.02){if(path.stop&&!path.stop.noCard)showSum(path.stop.idx);path=null}}else{p.x+=v.x/d*sp;p.z+=v.z/d*sp}
   for(const o of OBST){const dx=p.x-o.x,dz=p.z-o.z,dd=Math.hypot(dx,dz);if(dd<o.r){const ux=dd>1e-3?dx/dd:(tgt.x>=o.x?1:-1)*(Math.abs(dz)<.05?1:0)+(dd>1e-3?0:0),uz=dd>1e-3?dz/dd:0,n=Math.hypot(ux,uz)||1;p.x=o.x+ux/n*o.r;p.z=o.z+uz/n*o.r;const sx=(p.x>=o.x?1:-1);p.x+=sx*sp*.6}}}
  if(cardFor>=0&&stops[cardFor]&&cam.position.distanceTo(stops[cardFor].pos)>3.2)hideCard();
  if(cardFor>=0&&innerWidth>700&&(chk>.38)){const sr=screenRect(cardFor);if(sr){const c=$("wCard"),lf=(sr.left+sr.right)/2>innerWidth*.55;if(c.classList.contains("left")!==lf)c.classList.toggle("left",lf)}}
  if(inside){const k=roomOf(cam.position.z);if(k!==shownRoom){shownRoom=k;$("wRoomNo").textContent=`Room ${k+1} of ${roomsC.length}`;$("wRoomName").textContent=roomsC[k].name||`Room ${k+1}`;$("wRoom").style.visibility="visible";if(window.onRoomChange)onRoomChange(k)}}
  if((chk+=dt)>.4){chk=0;upgrade()}
  ringM.opacity=.75+.25*Math.sin(now/380);
  {const ty=Math.min(eyeT,roomH()-.35);cam.position.y+=(ty-cam.position.y)*Math.min(1,dt*3)}
  cam.rotation.set(pitch,yaw,0);R.render(scene,cam)}
 return{build,stop,eye(v){setEyeT(v===undefined?EYE:v)},eyeBy(d){setEyeT(eyeT+d)},eyeH(){return eyeT},magOff(){if(MAG.on)setMag(false)},dbg(x,y){const e={clientX:x,clientY:y};const h=pick(e);return{x:cam.position.x,yaw,pts:path&&path.pts.map(p=>[+p.x.toFixed(2),+p.z.toFixed(2)]),intro:h&&h.object.userData.intro,z:cam.position.z,b:bounds.slice(),h:h&&{d:h.distance,o:h.object.type,w:walls.includes(h.object),f:floors.includes(h.object)},door:doorAt(e,h&&h.distance),path:!!path}},arrange(v){if(MAG.on)setMag(false);arranging=v;adrag=null;hideTip();hideCard();path=null},room(){return roomOf(cam.position.z)},zoom(v){if(MAG.on){MAG.z=v<0?3:Math.max(1.5,Math.min(10,MAG.z*v));return}zoomT=v<0?1:Math.max(1,Math.min(6,zoomT*v))},entered(){inside=true;shownRoom=-1},refreshSpots(){upgrade()}}
}
