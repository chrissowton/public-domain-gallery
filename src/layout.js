// ---------- room layout (shared by the 3D gallery and the wall editor) ----------
const STY={
 ng:{H:3.6,door:1.8,doorH:2.6,arch:false,floor:"boards",wall:"damask",ceil:"cove",frame:"gilt",bench:"ottoman",doorcase:"wood",wash:.2,expo:.8,amb:.55},
 louvre:{H:4.2,door:2.4,doorH:3.2,arch:true,floor:"chevron",wall:"plaster",ceil:"vault",frame:"gilt",bench:"ottoman",columns:true,wash:.16,expo:.82,amb:.58},
 frick:{H:3.4,door:1.6,doorH:2.4,arch:false,floor:"darkboards",wall:"fabric",dado:true,ceil:"flat",frame:"gilt",bench:"settee",doorcase:"wood",rug:true,wash:.24,expo:.78,amb:.62},
 modern:{H:3.6,door:2.2,doorH:2.8,arch:false,floor:"concrete",wall:"white",ceil:"track",frame:"black",bench:"slab",wash:.2,expo:.74,amb:.75}
};
const WD=6,LBL=.5,LGAP=.1,GAP=.85,ENDM=1.3,D0=9,D0S=8,LMIN=4.5,INTRO_W=1.1,INTRO_H=1.3;
const HANG_LIST=[["classic","Classic line","One row at eye level, a label beside each painting."],["centre","Centre line","Every painting's centre at the same height (1.45 m), as in most museums."],["symmetric","Symmetrical","The largest work in the middle of each wall, matching pairs mirrored either side."],["grid","Grid","Equal rows and columns with identical gaps. Ideal for prints and series."],["cluster","Gallery-wall cluster","One tight, homely group in the middle of each wall."],["salon","Salon picture wall","Packed several rows high, frame to frame, like a 19th-century exhibition."]];
const HANG_NAME=Object.fromEntries(HANG_LIST.map(([k,t])=>[k,t]));
const NOLAB=new Set(["salon","grid","cluster"]);
const roomHang=(R,gal)=>R.hang||gal.hang||"classic";
const roomLabels=(R,gal)=>R.lab!==undefined?!!R.lab:!NOLAB.has(roomHang(R,gal));
const introOn=R=>R.intro!==false;
const OW=dm=>dm.w+2*(dm.m||0)+2*dm.f,OH=dm=>dm.h+2*(dm.my!==undefined?dm.my:(dm.m||0))+2*dm.f;
const roomColour=R=>typeof R.c==="string"?R.c:(COLORS[R.c]||COLORS[0])[1];
// the building's style, adjusted by this room's own size and frame choices
function roomST(R,gal){const B=STY[gal.style]||STY.ng,S=Object.assign({},B);
 if(R.ht)S.H=Math.max(B.doorH+.9,Math.min(9,R.ht));if(R.fr&&R.fr!=="auto")S.frame=R.fr;S.mount=!!R.mt;S.even=R.lt==="even";S.WD=Math.max(B.door+1.6,Math.min(18,R.wd||WD));return S}
function dims(r,ST){const ar=r.ar||.75;const SH=r.h||(r.sz&&r.sz[0]),SW=r.w||(r.sz&&r.sz[1]);let h=(SH&&SW)?Math.sqrt(SH*SW/ar)/100:(ar<1?1.2:1.2/ar),w=h*ar;
 const s=Math.max(1,.55/Math.max(w,h));w*=s;h*=s;const maxH=ST.dado?ST.H-1.95:ST.H-1.15;if(h>maxH){w*=maxH/h;h=maxH}if(w>6.2){h*=6.2/w;w=6.2}
 const thin=ST.frame==="black"||ST.frame==="white";
 const f=thin?Math.max(.028,Math.min(.05,Math.max(w,h)*.022)):ST.frame==="wood"?Math.min(.12,Math.max(.05,Math.max(w,h)*.05)):Math.min(.2,Math.max(.08,Math.max(w,h)*.075));
 const m=ST.mount?Math.max(.05,Math.min(.14,Math.min(w,h)*.17)):0;
 return{w,h,f,m}}
const scaleDm=(dm,k)=>({w:dm.w*k,h:dm.h*k,f:dm.f*Math.max(.6,Math.min(1,k)),m:(dm.m||0)*k});
const fitW=(dm,maxW,lab)=>{const extra=lab?LGAP+LBL:0;if(OW(dm)+extra<=maxW)return dm;return scaleDm(dm,Math.max(.2,(maxW-extra)/OW(dm)))};
const hangY=(dm,ST)=>ST.dado?Math.min(ST.H-.55-OH(dm)/2,Math.max(1.85,OH(dm)/2+1.2)):Math.max(1.6,OH(dm)/2+.45);
const centreY=(dm,ST)=>ST.dado?Math.max(1.9,OH(dm)/2+1.2):Math.max(1.45,OH(dm)/2+.3);
// Lay out one room. Positions: wall "L"|"R"|"E"; u = metres along the wall from the entrance end (for E: from the left corner); y = centre height.
function layoutRoom(R,gal,last){
 const sc=R.items.filter(id=>BY[id]&&BY[id].k==="s");
 if(!sc.length)return Object.assign(layoutRoom0(R,gal,last),{floor:[]});
 const need=sc.length*2.8+2.4,R2=Object.assign({},R,{items:R.items.filter(id=>!sc.includes(id)),len:Math.max(R.len||(R.items.length>sc.length?D0:8),need)});
 const L=layoutRoom0(R2,gal,last),n=sc.length;
 L.floor=sc.map((id,i)=>({r:BY[id],u:L.D*(i+1)/(n+1),x:0}));return L}
function layoutRoom0(R,gal,last){
 const ST=roomST(R,gal),W=ST.WD,DOOR=ST.door,hang=roomHang(R,gal),lab=roomLabels(R,gal),items=R.items.map(id=>BY[id]).filter(Boolean);
 const intro=introOn(R)?{wall:"R",u:.45+INTRO_W/2,y:ST.dado?1.8:1.6,w:INTRO_W,h:INTRO_H}:null;
 const sL=ENDM,sR=intro?.45+INTRO_W+.45:ENDM,LW=lab?LGAP+LBL:0;
 const out=[];let D;
 const endRoom=()=>{const inner=DOOR/2+(ST.columns?.85:.35);return{inner,room:W/2-inner-.25}};
 if(R.pos){
  let ext={L:sL,R:sR,E:0};
  for(const r of items){const p=R.pos[r.id];if(!p)continue;let dm=dims(r,ST);if(p[3])dm=scaleDm(dm,p[3]);out.push({r,dm,wall:p[0],u:p[1],y:p[2]});if(p[0]==="L"||p[0]==="R")ext[p[0]]=Math.max(ext[p[0]],p[1]+OW(dm)/2+LW)}
  for(const r of items){if(R.pos[r.id])continue;const dm=dims(r,ST),wl=ext.L<=ext.R?"L":"R",u=ext[wl]+GAP+OW(dm)/2+(wl==="R"?LW:0);out.push({r,dm,wall:wl,u,y:hangY(dm,ST)});ext[wl]=u+OW(dm)/2+LW}
  D=Math.max(R.len||0,ext.L+ENDM,ext.R+ENDM,R.len?LMIN:D0S)}
 else if(hang==="salon"||hang==="cluster"){
  const cl=hang==="cluster",ylo=cl?(ST.dado?1.3:.8):(ST.dado?1.28:.45),yhi=cl?Math.min(ST.H-.5,ylo+2.3):ST.H-.5,maxS=yhi-ylo,g=cl?.08:.12,cg=cl?.1:.16,cols=[];let cur=null;
  for(const r of items){let dm=dims(r,ST);if(OH(dm)>maxS)dm=scaleDm(dm,maxS/OH(dm));
   const Wd=OW(dm)+LW,H=OH(dm);
   if(cur&&cur.n<4&&cur.h+g+H<=maxS&&Wd<=cur.w*2.6&&Wd>=cur.w*.35){cur.list.push({r,dm,W:Wd,H});cur.h+=g+H;cur.w=Math.max(cur.w,Wd);cur.n++}
   else{cur={list:[{r,dm,W:Wd,H}],h:H,w:Wd,n:1};cols.push(cur)}}
  if(cl){// one cluster per wall: columns butt together, all centred on one line
   const side={L:[],R:[]},tw={L:0,R:sR-sL};for(const c of cols){const s=tw.L<=tw.R?"L":"R";side[s].push(c);tw[s]+=c.w+cg}
   const need=s=>side[s].reduce((a,c)=>a+c.w,0)+cg*Math.max(0,side[s].length-1);
   D=Math.max(R.len?LMIN:12,R.len||0,need("L")+sL+ENDM,need("R")+sR+ENDM);const mid=ST.dado?2.15:1.65;
   for(const s of ["L","R"]){const cs=side[s];const start=s==="L"?sL:sR,avail=D-start-ENDM;let u=start+(avail-need(s))/2;
    for(const c of cs){let top=Math.min(yhi,Math.max(ylo+c.h,mid+c.h/2));for(const it of c.list){const y=top-it.H/2;top-=it.H+g;const cx=u+c.w/2;out.push({r:it.r,dm:it.dm,wall:s,u:s==="L"?cx-LW/2:cx+LW/2,y})}u+=c.w+cg}}}
  else{
  const side={L:[],R:[]},tw={L:0,R:0};for(const c of cols){const s=tw.L<=tw.R?"L":"R";side[s].push(c);tw[s]+=c.w+cg}
  D=Math.max(R.len?LMIN:11,R.len||0,tw.L-cg+sL+ENDM,tw.R-cg+sR+ENDM);
  for(const s of ["L","R"]){const cs=side[s];if(!cs.length)continue;const start=s==="L"?sL:sR,avail=D-start-ENDM,sum=cs.reduce((a,c)=>a+c.w,0);
   const gap=cs.length>1?Math.min(.45,Math.max(cg,(avail-sum)/(cs.length-1))):0,tot=sum+gap*(cs.length-1);let u=start+(avail-tot)/2;
   for(const c of cs){const mid=Math.max(ylo+c.h/2,Math.min(yhi-c.h/2,ST.dado?2.45:2.2));let top=mid+c.h/2;
    for(const it of c.list){const y=top-it.H/2;top-=it.H+g;const cx=u+c.w/2,pu=s==="L"?cx-LW/2:cx+LW/2;out.push({r:it.r,dm:it.dm,wall:s,u:pu,y})}
    u+=c.w+gap}}}}
 else if(hang==="grid"){
  // same-size cells; with "same-size frames" every work gets an identical frame and mount
  const ylo=ST.dado?1.3:.6,yhi=ST.H-.55,uni=!!R.uni;let ds=items.map(r=>({r,dm:dims(r,ST)}));
  if(uni){const ws=ds.map(x=>x.dm.w).sort((a,b)=>a-b),hs=ds.map(x=>x.dm.h).sort((a,b)=>a-b),cw=Math.min(1.4,ws[ws.length>>1]),chh=Math.min(1.6,hs[hs.length>>1]),f=Math.min(.07,Math.max(.035,Math.max(cw,chh)*.045)),m=Math.max(.06,Math.min(.14,Math.min(cw,chh)*.16));
   ds=ds.map(x=>{const k=Math.min(cw/x.dm.w,chh/x.dm.h),w=x.dm.w*k,h=x.dm.h*k;return{r:x.r,dm:{w,h,f,m:(cw-w)/2+m,my:(chh-h)/2+m}}})}
  const cellW=Math.max(...ds.map(x=>OW(x.dm)))+LW,cellH=Math.max(...ds.map(x=>OH(x.dm))),g=Math.max(.08,Math.min(.3,cellH*.14));
  const maxRows=Math.max(1,Math.floor((yhi-ylo+g)/(cellH+g))),rows=Math.max(1,Math.min(maxRows,R.gr||Math.min(3,Math.ceil(Math.sqrt(Math.max(1,ds.length/2)/1.6)))));
  const half=Math.ceil(ds.length/2),walls=[["L",ds.slice(0,half),sL],["R",ds.slice(half),sR]];
  const colsN=Math.max(...walls.map(([,l])=>Math.ceil(l.length/rows)));
  D=Math.max(R.len?LMIN:12,R.len||0,colsN*cellW+(colsN-1)*g+Math.max(sL,sR)+ENDM);
  const mid=ST.dado?2.2:Math.max(1.6,ylo+(rows*cellH+(rows-1)*g)/2);
  for(const [s,list,start] of walls){if(!list.length)continue;const nc=Math.ceil(list.length/rows),gw=nc*cellW+(nc-1)*g,u0=start+(D-start-ENDM-gw)/2,top=mid+(rows*cellH+(rows-1)*g)/2;
   list.forEach((x,i)=>{const col=Math.floor(i/rows),row=i%rows,cx=u0+col*(cellW+g)+cellW/2,y=top-row*(cellH+g)-cellH/2;
    out.push({r:x.r,dm:x.dm,wall:s,u:s==="L"?cx-LW/2:cx+LW/2,y})})}}
 else if(hang==="symmetric"){
  // biggest works in the middle of each wall, pairs of similar size mirrored either side
  const ds=items.map(r=>({r,dm:dims(r,ST)})).sort((a,b)=>OW(b.dm)*OH(b.dm)-OW(a.dm)*OH(a.dm));
  const wl={L:[],R:[]};ds.forEach((x,i)=>{const s=[["L","R","R","L"][i%4]];wl[s].push(x)});
  const lay=list=>{if(!list.length)return{w:0,seq:[]};const centre=list[0],rest=list.slice(1),seq=[centre];let l=[],r=[];rest.forEach((x,i)=>(i%2?r:l).push(x));
   // mirror: each pair gets the wider footprint of the two, so both sides match
   const pairs=[];for(let i=0;i<Math.max(l.length,r.length);i++)pairs.push([l[i],r[i]]);
   return{centre,pairs}};
  let need={L:0,R:0};const plans={};
  for(const s of ["L","R"]){const p=lay(wl[s]);plans[s]=p;if(!p.centre)continue;let w=OW(p.centre.dm)+LW;for(const [a,b] of p.pairs)w+=2*(Math.max(a?OW(a.dm)+LW:0,b?OW(b.dm)+LW:0)+GAP*.8);need[s]=w}
  D=Math.max(R.len?LMIN:D0,R.len||0,need.L+sL+ENDM,need.R+sR+ENDM);
  for(const s of ["L","R"]){const p=plans[s];if(!p.centre)continue;const start=s==="L"?sL:sR,c=start+(D-start-ENDM)/2,cw=OW(p.centre.dm)+LW;
   const put=(x,cx)=>{out.push({r:x.r,dm:x.dm,wall:s,u:s==="L"?cx-LW/2:cx+LW/2,y:centreY(x.dm,ST)})};
   put(p.centre,c);let off=cw/2;
   for(const [a,b] of p.pairs){const pw=Math.max(a?OW(a.dm)+LW:0,b?OW(b.dm)+LW:0),g=GAP*.8;off+=g+pw/2;if(a)put(a,c-off);if(b)put(b,c+off);off+=pw/2}}}
 else{
  const yfn=hang==="centre"?centreY:hangY;
  // the end wall: one work if the count is odd, two (either side of the door, or side by side) in fuller rooms
  const c=items.length;let endItem=null,endPair=null,rest=items;
  const roomBy=last?W/2-.8:endRoom().room;
  if(roomBy>=1.3){if(c>=6&&c%2===0){endPair=items.slice(-2);rest=items.slice(0,-2)}else if(c%2===1&&c>1){endItem=items[c-1];rest=items.slice(0,-1)}}
  const L=[],Rr=[];let lw=0,rw=sR-sL;
  for(const r of rest){const dm=dims(r,ST),fw=OW(dm)+LW;if(lw<=rw){L.push({r,dm,fw});lw+=fw+GAP}else{Rr.push({r,dm,fw});rw+=fw+GAP}}
  const need=a=>a.reduce((s,x)=>s+x.fw,0)+GAP*Math.max(0,a.length-1);
  D=Math.max(R.len?LMIN:D0,R.len||0,need(L)+sL+ENDM,need(Rr)+sR+ENDM);
  for(const [list,s,start] of [[L,"L",sL],[Rr,"R",sR]]){const n=list.length;if(!n)continue;const sum=list.reduce((a,x)=>a+x.fw,0),avail=D-start-ENDM;
   const g=n>1?Math.min(1.7,Math.max(GAP,(avail-sum)/(n-1))):0,tot=sum+g*(n-1);let u=start+(avail-tot)/2;
   for(const x of list){const pw=OW(x.dm),pu=s==="L"?u+pw/2:u+LW+pw/2;out.push({r:x.r,dm:x.dm,wall:s,u:pu,y:yfn(x.dm,ST)});u+=x.fw+g}}
  if(endItem){let dm=dims(endItem,ST);if(last){dm=fitW(dm,W-1.2,lab);out.push({r:endItem,dm,wall:"E",u:W/2-LW/2,y:yfn(dm,ST)})}
   else{const {inner,room}=endRoom();dm=fitW(dm,room,lab);out.push({r:endItem,dm,wall:"E",u:W/2-(inner+room/2+.1)-LW/2,y:yfn(dm,ST)})}}
  if(endPair){const {inner,room}=last?{inner:.3,room:W/2-.3-.5}:endRoom();endPair.forEach((r,i)=>{const s=i?1:-1,dm=fitW(dims(r,ST),room,lab);out.push({r,dm,wall:"E",u:W/2+s*(inner+room/2)-LW/2,y:yfn(dm,ST)})})}}
 // walking order: along the room, alternating sides, then the far wall
 const WO={L:0,R:0,E:1,F:2};out.sort((a,b)=>(WO[a.wall]||0)-(WO[b.wall]||0)||a.u-b.u||b.y-a.y);
 return{D,W,items:out,intro,lab,hang,ST}}
// ---------- room introductions ----------
let INTROS={artists:{},movements:{},periods:{},alias:{}};
function autoIntro(R){const items=R.items.map(id=>BY[id]).filter(Boolean),n=items.length;if(!n)return null;
 const top=(f)=>{const c={};for(const r of items)for(const k of [].concat(f(r)||[])){if(k)c[k]=(c[k]||0)+1}let b=null,m=0;for(const k in c)if(c[k]>m){m=c[k];b=k}return[b,m/n]};
 const [art,as]=top(r=>r.a);const A=art&&BY_ARTIST[art];
 if(art&&as>=.6&&INTROS.artists[art]){return{title:`${art}${A&&(A.ab||A.ad)?` (${A.ab||"?"}–${A.ad||"?"})`:""}`,text:INTROS.artists[art],kind:"artist"}}
 const [mv,ms]=top(r=>(r.mv||[]).map(m=>INTROS.alias[m]||m).filter(m=>INTROS.movements[m]));
 if(mv&&ms>=.6){const [t,x]=INTROS.movements[mv];return{title:t,text:x,kind:"movement"}}
 const [pd,ps]=top(r=>r.p);
 if(pd&&ps>=.6&&INTROS.periods[pd])return{title:pd,text:INTROS.periods[pd],kind:"period"};
 const PO=["Medieval and early Renaissance","Renaissance","Baroque and Golden Age","Rococo and Enlightenment","Romantic era","Impressionist era and after"],PN=["late Middle Ages","Renaissance","Baroque","eighteenth century","Romantic era","Impressionist era"];
 const ys=items.map(r=>+r.y).filter(Boolean).sort((a,b)=>a-b),arts=[...new Set(items.map(r=>r.a).filter(Boolean))],per=[...new Set(items.map(r=>r.p).filter(Boolean))].sort((a,b)=>PO.indexOf(a)-PO.indexOf(b)).map(p=>PN[PO.indexOf(p)]||p);
 const names=arts.length<=3?arts.join(arts.length===3?", ":" and ").replace(/, ([^,]*)$/,", and $1"):arts.slice(0,3).join(", ")+` and ${arts.length-3} other${arts.length-3>1?"s":""}`;
 let t=`This room brings together ${n} painting${n>1?"s":""}`+(ys.length?(ys[0]===ys[ys.length-1]?` from ${ys[0]}`:` made between ${ys[0]} and ${ys[ys.length-1]}`):"")+(arts.length?`, by ${names}`:"")+".";
 if(per.length>1)t+=` Together they span ${per.length} chapters of European art history, from the ${per[0]} to the ${per[per.length-1]}, so look out for how ideas about light, space and the human figure change from one picture to the next.`;
 else t+=` Look out for what these works share, and for what each artist does differently.`;
 return{title:R.name||"This room",text:t,kind:"mix"}}
function roomIntro(R){if(!introOn(R))return null;if(typeof R.intro==="string"&&R.intro.trim())return{title:R.name||"Introduction",text:R.intro.trim(),kind:"own"};return autoIntro(R)}
