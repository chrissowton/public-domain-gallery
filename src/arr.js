// ---------- room settings and drag-and-drop wall arranging ----------
const ARR={k:-1};
const isLastRoom=R=>{const ne=G.rooms.filter(x=>x.items.length);return ne[ne.length-1]===R};
const isFirstRoom=R=>{const ne=G.rooms.filter(x=>x.items.length);return ne[0]===R};
const WALL_NAME={L:"Left wall",E:"Far wall",R:"Right wall",F:"Entrance wall"};
const wallLen=(lay,id)=>id==="L"||id==="R"?lay.D:lay.W;
// one wall drawn flat, as seen standing in the room facing it
function wallHTML(lay,R,id,s,last,first){const ST=lay.ST,D=lay.D,W=lay.W,H=ST.H,col=roomColour(R),len=wallLen(lay,id);
 const wallBg=ST.wall==="white"?"#ebe8e2":col,dk=ST.dado,fl=ST.floor==="concrete"?"#8d8b87":ST.floor==="darkboards"?"#3b271a":"#7a5534";
 const dw=ST.door+.36;
 return `<div class="wv" data-wall="${id}" style="width:${len*s}px;height:${H*s}px;background:${wallBg};border-bottom-color:${fl}">`+
  (dk?`<div class="dado" style="height:${1.15*s}px"></div>`:"")+
  (id==="E"&&!last?`<div class="door" style="left:${(W/2-dw/2)*s}px;width:${dw*s}px;height:${(ST.doorH+.1)*s}px"><span>Door to the next room</span></div>`:"")+
  (id==="F"&&!first?`<div class="door" style="left:${(W/2-dw/2)*s}px;width:${dw*s}px;height:${(ST.doorH+.1)*s}px"><span>Door you came in by</span></div>`:"")+
  (id==="F"&&first?`<div class="ibox ded" style="left:${(W/2-1.12)*s}px;bottom:${(Math.min(H-.7,2.3)-.45)*s}px;width:${2.24*s}px;height:${.9*s}px"><span>Gallery name</span></div>`:"")+
  (id==="R"&&lay.intro?`<div class="ibox" style="left:${(D-lay.intro.u-lay.intro.w/2)*s}px;bottom:${(lay.intro.y-lay.intro.h/2)*s}px;width:${lay.intro.w*s}px;height:${lay.intro.h*s}px"><span>Room introduction</span></div>`:"")+
  lay.items.filter(x=>x.wall===id).map(x=>{const ow=OW(x.dm),oh=OH(x.dm),sx=id==="R"?D-x.u:x.u,L=(sx-ow/2)*s,B=(x.y-oh/2)*s,fr=ST.frame,m=(x.dm.m||0),my=x.dm.my!==undefined?x.dm.my:m;
   const lb=lay.lab?`<i class="lbl" style="left:${(ow+LGAP)*s}px;bottom:${(labY(lay,x)-LBL*.33-(x.y-oh/2))*s}px;width:${LBL*s}px;height:${LBL*.66*s}px"></i>`:"";
   return `<div class="pz fr-${fr}" data-id="${x.r.id}" tabindex="0" aria-label="${esc(x.r.t)}" title="${esc(x.r.t)} · ${esc(x.r.a||"")}" style="left:${L}px;bottom:${B}px;width:${ow*s}px;height:${oh*s}px;padding:${Math.max(1.5,x.dm.f*s)}px"><div class="mnt" style="padding:${my*s}px ${m*s}px"><img src="${th(x.r.id)}" alt="" draggable="false"></div>${lb}</div>`}).join("")+`</div>`}
function markBad(box){const rects=[...box.querySelectorAll(".pz")].map(el=>({el,r:el.getBoundingClientRect(),w:el.closest(".wv")}));const blocks=[...box.querySelectorAll(".door,.ibox")].map(el=>({r:el.getBoundingClientRect(),w:el.closest(".wv")}));
 const hit=(a,b)=>a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1;
 for(const a of rects)a.el.classList.toggle("bad",rects.some(b=>b!==a&&b.w===a.w&&hit(a.r,b.r))||blocks.some(b=>b.w===a.w&&hit(a.r,b.r)));return !!box.querySelector(".pz.bad")}
function placeOn(k,id,wl,x,y){const R=G.rooms[k],lay=layoutRoom(R,G,isLastRoom(R)),it=lay.items.find(i=>i.r.id===id);if(!it)return;const len=wallLen(lay,wl),hw=OW(it.dm)/2,hh=OH(it.dm)/2,LW=lay.lab?LGAP+LBL:0,snap=v=>Math.round(v/.05)*.05;
 // on the end walls, keep clear of the door or the gallery name, and shrink a work that is too wide for the space beside it
 const last=isLastRoom(R),first=isFirstRoom(R),blocked=(wl==="E"&&!last)?lay.ST.door+.36:wl==="F"?(first?2.24:lay.ST.door+.36):0,seg=blocked?(len-blocked)/2-.1:len-.2;
 let sk=it.dm.w/dims(it.r,lay.ST).w,dm=it.dm;if(OW(dm)+LW>seg){const f=Math.max(.2,(seg-LW)/OW(dm));sk*=f;dm=scaleDm(dm,f)}
 const hw2=OW(dm)/2,hh2=OH(dm)/2;
 if(x===null)x=blocked?seg/2+.05-LW/2:len/2-LW/2;if(y===null)y=hangY(dm,lay.ST);
 x=Math.max(hw2+.05,Math.min(len-hw2-.05-LW,snap(x)));y=Math.max(hh2+.05,Math.min(lay.ST.H-hh2-.05,snap(y)));
 freeze(R,lay);const p=[wl,+(wl==="R"?lay.D-x:x).toFixed(3),+y.toFixed(3)];if(Math.abs(sk-1)>.01)p.push(+sk.toFixed(3));R.pos[id]=p;save()}
function openArr(k){if(!G.rooms[k]||!G.rooms[k].items.length){toast("Hang some paintings in this room first");return}ARR.k=k;$("arr").classList.add("show");renderArr();setTimeout(()=>$("arrX").focus(),30)}
function closeArr(){$("arr").classList.remove("show");ARR.k=-1;changed()}
const posOf=(x,ST)=>{const p=[x.wall,+x.u.toFixed(3),+x.y.toFixed(3)],k=x.dm.w/dims(x.r,ST).w;if(Math.abs(k-1)>.01)p.push(+k.toFixed(3));return p};
function freeze(R,lay){if(R.pos)return;R.pos={};for(const x of lay.items)R.pos[x.r.id]=posOf(x,lay.ST);R.len=+lay.D.toFixed(2)}
const labY=(lay,x)=>{const oh=OH(x.dm),lh=LBL*.66;let y=lay.ST.dado?1.5:1.42;if(lay.hang==="salon"||Math.abs(y-x.y)>oh/2-lh/2)y=x.y-oh/2+lh/2;return y};
const FRAMES=[["auto","The building's own"],["gilt","Gilded"],["black","Slim black"],["white","Slim white"],["wood","Dark wood"]];
function renderArr(){
 const k=ARR.k,R=G.rooms[k];if(!R)return;const last=isLastRoom(R),lay=layoutRoom(R,G,last),ST=lay.ST,D=lay.D,W=lay.W,H=ST.H,col=roomColour(R);
 const box=$("arrWalls"),Wpx=Math.max(280,box.clientWidth||$("arr").clientWidth-60),s=Math.min(46,(Wpx-4)/Math.max(D,W));ARR.s=s;ARR.lay=lay;
 const hang=roomHang(R,G),mode=R.intro===false?"none":typeof R.intro==="string"?"own":"auto";
 $("arrTitle").textContent=`Arrange ${R.name?"“"+R.name+"”":"room "+(k+1)}`;
 $("arrHang").innerHTML=HANG_LIST.map(([v,t,d])=>`<button data-h="${v}" aria-pressed="${hang===v}" title="${esc(d)}">${t}</button>`).join("");
 $("arrHangD").textContent=(HANG_LIST.find(x=>x[0]===hang)||[])[2]||"";
 $("arrGrid").hidden=hang!=="grid";if(hang==="grid"){$("arrRows").value=R.gr||"";$("arrUni").checked=!!R.uni}
 $("arrLab").checked=lay.lab;
 $("arrLen").textContent=`${D.toFixed(1)} m${R.len?"":" (auto)"}`;$("arrWid").textContent=`${W.toFixed(1)} m`;$("arrHt").textContent=`${H.toFixed(1)} m`;
 $("arrCols").innerHTML=COLORS.map(([nm,c],i)=>`<button style="background:${c}" aria-pressed="${R.c===i}" data-ci="${i}" aria-label="${nm}" title="${nm}"></button>`).join("")+`<label class="cpick" title="Any colour"><input type="color" id="arrCol" value="${/^#[0-9a-f]{6}$/i.test(col)?col:"#6e2024"}" aria-label="Pick any wall colour"><span>${typeof R.c==="string"?"✓ ":""}Any colour…</span></label>`;
 $("arrFr").innerHTML=FRAMES.map(([v,t])=>`<option value="${v}"${(R.fr||"auto")===v?" selected":""}>${t}</option>`).join("");
 $("arrMt").checked=!!R.mt;$("arrLt").value=R.lt==="even"?"even":"spot";
 $("arrState").textContent=R.pos?"You have arranged this room by hand.":"Arranged automatically. Drag any painting to take over.";
 $("arrReset").hidden=!R.pos;
 const first=isFirstRoom(R);
 box.innerHTML=["L","E","R","F"].map(id=>`<div class="wl"><div class="wt">${WALL_NAME[id]} <small>· ${id==="L"?"the entrance is on the left":id==="R"?"the entrance is on the right":id==="E"?(last?"facing you as you come in":"with the door to the next room"):"behind you as you come in"}</small></div>${wallHTML(lay,R,id,s,last,first)}</div>`).join("");
 markBad(box);
 $("arrBad").hidden=!box.querySelector(".pz.bad");
 for(const b of $("arrIntroMode").querySelectorAll("button"))b.setAttribute("aria-pressed",b.dataset.im===mode);
 $("arrIntroOwn").hidden=mode!=="own";$("arrIntroAuto").hidden=mode!=="auto";
 if(mode==="own"&&document.activeElement!==$("arrIntroOwn"))$("arrIntroOwn").value=R.intro;
 if(mode==="auto"){const a=autoIntro(R);$("arrIntroAuto").innerHTML=a?`<b>${esc(a.title)}</b><p>${esc(a.text)}</p><small>${a.kind==="mix"?"These paintings are a mix, so this is a general overview. You can write your own instead.":a.kind==="artist"?"Chosen because most paintings here are by this artist.":"Chosen because most paintings here share this "+(a.kind==="movement"?"movement":"period")+"."}</small>`:""}}
// dragging: works for any container of walls; ctx() gives the room index, scale and how to redraw
function wallDrag(box,ctx){let dr=null;
 box.addEventListener("pointerdown",e=>{const el=e.target.closest(".pz");if(!el)return;e.preventDefault();el.setPointerCapture(e.pointerId);dr={el,id:el.dataset.id,x0:e.clientX,y0:e.clientY,moved:0};el.classList.add("drag")});
 box.addEventListener("pointermove",e=>{if(!dr)return;const dx=e.clientX-dr.x0,dy=e.clientY-dr.y0;dr.moved=Math.max(dr.moved,Math.abs(dx)+Math.abs(dy));dr.el.style.transform=`translate(${dx}px,${dy}px)`;
  const c=ctx();if(c.plan){dr.el.style.pointerEvents="none";const t=document.elementFromPoint(e.clientX,e.clientY),pw=t&&t.closest&&t.closest("[data-pw]");dr.el.style.pointerEvents="";for(const w of c.plan.querySelectorAll("[data-pw]"))w.classList.toggle("hov",w===pw)}});
 const end=e=>{if(!dr)return;const d=dr;dr=null;d.el.classList.remove("drag");if(d.moved<4){d.el.style.transform="";return}
  const c=ctx(),k=c.k,s=c.s,r=d.el.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;
  if(c.plan){d.el.style.pointerEvents="none";const t=document.elementFromPoint(e.clientX,e.clientY),pw=t&&t.closest&&t.closest("[data-pw]");d.el.style.pointerEvents="";for(const w of c.plan.querySelectorAll("[data-pw]"))w.classList.remove("hov");
   if(pw){placeOn(k,d.id,pw.dataset.pw,null,null);c.redraw(pw.dataset.pw);toast("Moved to the "+WALL_NAME[pw.dataset.pw].toLowerCase());return}}
  let tw=null;for(const w of box.querySelectorAll(".wv")){const b=w.getBoundingClientRect();if(cx>=b.left-20&&cx<=b.right+20&&cy>=b.top-30&&cy<=b.bottom+30){tw=w;break}}
  if(!tw){c.redraw();return}const b=tw.getBoundingClientRect();placeOn(k,d.id,tw.dataset.wall,(cx-b.left)/s,(b.bottom-cy)/s);c.redraw()};
 box.addEventListener("pointerup",end);box.addEventListener("pointercancel",end);
 box.addEventListener("keydown",e=>{const el=e.target.closest(".pz");if(!el)return;const m={ArrowLeft:[-.1,0],ArrowRight:[.1,0],ArrowUp:[0,.1],ArrowDown:[0,-.1]}[e.key];if(!m)return;e.preventDefault();
  const c=ctx(),R=G.rooms[c.k],lay=layoutRoom(R,G,isLastRoom(R)),it=lay.items.find(x=>x.r.id===el.dataset.id);freeze(R,lay);const p=R.pos[it.r.id],dir=p[0]==="R"?-1:1;p[1]=+(p[1]+m[0]*dir).toFixed(3);p[2]=+(p[2]+m[1]).toFixed(3);save();c.redraw();const n=box.querySelector(`.pz[data-id="${it.r.id}"]`);if(n)n.focus()})}
wallDrag($("arrWalls"),()=>({k:ARR.k,s:ARR.s,redraw:()=>renderArr()}));
$("arrX").onclick=closeArr;$("arr").addEventListener("click",e=>{if(e.target.id==="arr")closeArr()});
addEventListener("keydown",e=>{if(e.key==="Escape"&&ARR.k>=0)closeArr()});
$("arrHang").onclick=e=>{const b=e.target.closest("[data-h]");if(!b)return;const R=G.rooms[ARR.k];R.hang=b.dataset.h;delete R.pos;delete R.lab;save();renderArr()};
const arrSet=fn=>{const R=G.rooms[ARR.k];fn(R);save();renderArr()};
$("arrRows").onchange=e=>arrSet(R=>{if(e.target.value)R.gr=+e.target.value;else delete R.gr});
$("arrUni").onchange=e=>arrSet(R=>{R.uni=e.target.checked});
$("arrCols").addEventListener("click",e=>{const b=e.target.closest("[data-ci]");if(b)arrSet(R=>{R.c=+b.dataset.ci})});
$("arrCols").addEventListener("input",e=>{if(e.target.id==="arrCol"){const v=e.target.value;const R=G.rooms[ARR.k];R.c=v;save();clearTimeout(ARR.ct);ARR.ct=setTimeout(renderArr,60)}});
$("arrFr").onchange=e=>arrSet(R=>{if(e.target.value==="auto")delete R.fr;else R.fr=e.target.value});
$("arrMt").onchange=e=>arrSet(R=>{R.mt=e.target.checked});
$("arrLt").onchange=e=>arrSet(R=>{if(e.target.value==="even")R.lt="even";else delete R.lt});
$("arrWidBox").onclick=e=>{const b=e.target.closest("[data-wd]");if(b)arrSet(R=>{const st=STY[G.style]||STY.ng;R.wd=Math.max(Math.ceil((st.door+1.6)*2)/2,Math.min(18,Math.round(((R.wd||WD)+ +b.dataset.wd)*2)/2));if(R.wd===WD)delete R.wd})};
$("arrHtBox").onclick=e=>{const b=e.target.closest("[data-ht]");if(b)arrSet(R=>{const st=STY[G.style]||STY.ng;R.ht=Math.max(st.doorH+.9,Math.min(9,Math.round(((R.ht||st.H)+ +b.dataset.ht)*10)/10));if(R.ht===st.H)delete R.ht})};
$("arrLab").onchange=e=>{const R=G.rooms[ARR.k];R.lab=e.target.checked;save();renderArr()};
$("arrLenBox").onclick=e=>{const b=e.target.closest("[data-len]");if(!b)return;const R=G.rooms[ARR.k],lay=ARR.lay;let min=R.pos?LMIN:layoutRoom(Object.assign({},R,{len:LMIN}),G,isLastRoom(R)).D;
 if(R.pos)for(const x of lay.items)if(x.wall==="L"||x.wall==="R")min=Math.max(min,x.u+OW(x.dm)/2+(lay.lab?LGAP+LBL:0)+.3);
 const want=Math.round((lay.D+ +b.dataset.len)*2)/2;if(want<min-.01)toast(`${min.toFixed(1)} m is as short as this room can be with these pictures`);R.len=Math.max(min,Math.min(40,want));save();renderArr()};
$("arrReset").onclick=()=>{const R=G.rooms[ARR.k];delete R.pos;save();renderArr()};
$("arrIntroMode").onclick=e=>{const b=e.target.closest("[data-im]");if(!b)return;const R=G.rooms[ARR.k],m=b.dataset.im;
 if(m==="none")R.intro=false;else if(m==="auto")delete R.intro;else{if(typeof R.intro!=="string"){const a=autoIntro(R);R.intro=a&&a.kind!=="mix"?a.text:""}}save();renderArr();if(m==="own")$("arrIntroOwn").focus()};
$("arrIntroOwn").oninput=e=>{G.rooms[ARR.k].intro=e.target.value;save()};
addEventListener("resize",()=>{if(ARR.k>=0)renderArr()});
