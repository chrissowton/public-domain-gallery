// ---------- room settings and drag-and-drop wall arranging ----------
const ARR={k:-1};
const isLastRoom=R=>{const ne=G.rooms.filter(x=>x.items.length);return ne[ne.length-1]===R};
function openArr(k){if(!G.rooms[k]||!G.rooms[k].items.length){toast("Hang some paintings in this room first");return}ARR.k=k;$("arr").classList.add("show");renderArr();setTimeout(()=>$("arrX").focus(),30)}
function closeArr(){$("arr").classList.remove("show");ARR.k=-1;changed()}
function freeze(R,lay){if(R.pos)return;R.pos={};for(const x of lay.items)R.pos[x.r.id]=[x.wall,+x.u.toFixed(3),+x.y.toFixed(3)];R.len=+lay.D.toFixed(2)}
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
 const wallBg=ST.wall==="white"?"#ebe8e2":col,dk=ST.dado,fl=ST.floor==="concrete"?"#8d8b87":ST.floor==="darkboards"?"#3b271a":"#7a5534";
 const wall=(id,title,len)=>`<div class="wl"><div class="wt">${title}</div><div class="wv" data-wall="${id}" style="width:${len*s}px;height:${H*s}px;background:${wallBg};border-bottom-color:${fl}">`+
  (dk?`<div class="dado" style="height:${1.15*s}px"></div>`:"")+
  (id==="E"&&!last?`<div class="door" style="left:${(W/2-ST.door/2)*s}px;width:${ST.door*s}px;height:${ST.doorH*s}px"><span>Door to the next room</span></div>`:"")+
  (id==="R"&&lay.intro?`<div class="ibox" style="left:${(D-lay.intro.u-lay.intro.w/2)*s}px;bottom:${(lay.intro.y-lay.intro.h/2)*s}px;width:${lay.intro.w*s}px;height:${lay.intro.h*s}px"><span>Room introduction</span></div>`:"")+
  lay.items.filter(x=>x.wall===id).map(x=>{const ow=OW(x.dm),oh=OH(x.dm),sx=id==="R"?D-x.u:x.u,L=(sx-ow/2)*s,B=(x.y-oh/2)*s,fr=ST.frame,m=(x.dm.m||0),my=x.dm.my!==undefined?x.dm.my:m;
   const lb=lay.lab?`<i class="lbl" style="left:${(ow+LGAP)*s}px;bottom:${(labY(lay,x)-LBL*.33-(x.y-oh/2))*s}px;width:${LBL*s}px;height:${LBL*.66*s}px"></i>`:"";
   return `<div class="pz fr-${fr}" data-id="${x.r.id}" tabindex="0" aria-label="${esc(x.r.t)}" title="${esc(x.r.t)} · ${esc(x.r.a||"")}" style="left:${L}px;bottom:${B}px;width:${ow*s}px;height:${oh*s}px;padding:${Math.max(1.5,x.dm.f*s)}px"><div class="mnt" style="padding:${my*s}px ${m*s}px"><img src="${th(x.r.id)}" alt="" draggable="false"></div>${lb}</div>`}).join("")+`</div></div>`;
 box.innerHTML=wall("L","Left wall <small>· the entrance is on the left</small>",D)+wall("E",`Far wall${last?"":" <small>· with the door to the next room</small>"}`,W)+wall("R","Right wall <small>· the entrance is on the right</small>",D);
 const rects=[...box.querySelectorAll(".pz")].map(el=>({el,r:el.getBoundingClientRect()}));const blocks=[...box.querySelectorAll(".door,.ibox")].map(el=>el.getBoundingClientRect());
 const hit=(a,b)=>a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1;
 for(const a of rects)a.el.classList.toggle("bad",rects.some(b=>b!==a&&hit(a.r,b.r))||blocks.some(b=>hit(a.r,b)));
 $("arrBad").hidden=!box.querySelector(".pz.bad");
 for(const b of $("arrIntroMode").querySelectorAll("button"))b.setAttribute("aria-pressed",b.dataset.im===mode);
 $("arrIntroOwn").hidden=mode!=="own";$("arrIntroAuto").hidden=mode!=="auto";
 if(mode==="own"&&document.activeElement!==$("arrIntroOwn"))$("arrIntroOwn").value=R.intro;
 if(mode==="auto"){const a=autoIntro(R);$("arrIntroAuto").innerHTML=a?`<b>${esc(a.title)}</b><p>${esc(a.text)}</p><small>${a.kind==="mix"?"These paintings are a mix, so this is a general overview. You can write your own instead.":a.kind==="artist"?"Chosen because most paintings here are by this artist.":"Chosen because most paintings here share this "+(a.kind==="movement"?"movement":"period")+"."}</small>`:""}}
// dragging
{const box=$("arrWalls");let dr=null;
 box.addEventListener("pointerdown",e=>{const el=e.target.closest(".pz");if(!el)return;e.preventDefault();el.setPointerCapture(e.pointerId);dr={el,id:el.dataset.id,x0:e.clientX,y0:e.clientY,moved:0};el.classList.add("drag")});
 box.addEventListener("pointermove",e=>{if(!dr)return;const dx=e.clientX-dr.x0,dy=e.clientY-dr.y0;dr.moved=Math.max(dr.moved,Math.abs(dx)+Math.abs(dy));dr.el.style.transform=`translate(${dx}px,${dy}px)`});
 const end=e=>{if(!dr)return;const d=dr;dr=null;d.el.classList.remove("drag");if(d.moved<4){d.el.style.transform="";return}
  const r=d.el.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;let tw=null;
  for(const w of box.querySelectorAll(".wv")){const b=w.getBoundingClientRect();if(cx>=b.left-20&&cx<=b.right+20&&cy>=b.top-30&&cy<=b.bottom+30){tw=w;break}}
  const R=G.rooms[ARR.k],lay=ARR.lay,s=ARR.s,it=lay.items.find(x=>x.r.id===d.id);if(!tw||!it){renderArr();return}
  const wl=tw.dataset.wall,b=tw.getBoundingClientRect(),len=wl==="E"?lay.W:lay.D,hw=OW(it.dm)/2,hh=OH(it.dm)/2;
  let x=(cx-b.left)/s,y=(b.bottom-cy)/s;const snap=v=>Math.round(v/.05)*.05;
  x=Math.max(hw+.05,Math.min(len-hw-.05-(lay.lab?LGAP+LBL:0),snap(x)));y=Math.max(hh+.05,Math.min(lay.ST.H-hh-.05,snap(y)));
  freeze(R,lay);R.pos[d.id]=[wl,+(wl==="R"?lay.D-x:x).toFixed(3),+y.toFixed(3)];save();renderArr()};
 box.addEventListener("pointerup",end);box.addEventListener("pointercancel",end);
 box.addEventListener("keydown",e=>{const el=e.target.closest(".pz");if(!el)return;const m={ArrowLeft:[-.1,0],ArrowRight:[.1,0],ArrowUp:[0,.1],ArrowDown:[0,-.1]}[e.key];if(!m)return;e.preventDefault();
  const R=G.rooms[ARR.k],lay=ARR.lay,it=lay.items.find(x=>x.r.id===el.dataset.id);freeze(R,lay);const p=R.pos[it.r.id],dir=p[0]==="R"?-1:1;p[1]=+(p[1]+m[0]*dir).toFixed(3);p[2]=+(p[2]+m[1]).toFixed(3);save();renderArr();const n=$("arrWalls").querySelector(`.pz[data-id="${it.r.id}"]`);if(n)n.focus()})}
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
 if(R.pos)for(const x of lay.items)if(x.wall!=="E")min=Math.max(min,x.u+OW(x.dm)/2+(lay.lab?LGAP+LBL:0)+.3);
 const want=Math.round((lay.D+ +b.dataset.len)*2)/2;if(want<min-.01)toast(`${min.toFixed(1)} m is as short as this room can be with these pictures`);R.len=Math.max(min,Math.min(40,want));save();renderArr()};
$("arrReset").onclick=()=>{const R=G.rooms[ARR.k];delete R.pos;save();renderArr()};
$("arrIntroMode").onclick=e=>{const b=e.target.closest("[data-im]");if(!b)return;const R=G.rooms[ARR.k],m=b.dataset.im;
 if(m==="none")R.intro=false;else if(m==="auto")delete R.intro;else{if(typeof R.intro!=="string"){const a=autoIntro(R);R.intro=a&&a.kind!=="mix"?a.text:""}}save();renderArr();if(m==="own")$("arrIntroOwn").focus()};
$("arrIntroOwn").oninput=e=>{G.rooms[ARR.k].intro=e.target.value;save()};
addEventListener("resize",()=>{if(ARR.k>=0)renderArr()});
