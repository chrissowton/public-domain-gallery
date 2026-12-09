# Homepage feedback (Dec 2026): chip borders, click a picture to see it large, portrait blueprint,
# compact settings, a searchable ready-made set picker, moving pictures between rooms,
# and the wall arranger brought into the room pane with all four walls.
CSS2 = '''
#chips .chip{border:1.5px solid rgba(255,255,255,.55)}
#chips .chip:hover{border-color:#fff}
#grid .tile .add{opacity:1;width:34px;height:34px;border:1.5px solid rgba(255,255,255,.6);cursor:pointer;font-weight:600}
#grid .tile .add:hover{background:var(--gilt);color:#1a140c;border-color:var(--gilt)}
#grid .tile.on .add{background:#1a140c;border-color:var(--gilt);color:var(--gilt)}
#grid .tile .im{cursor:zoom-in}
#lcAdd{min-height:44px;padding:0 14px;border-radius:10px;border:1px solid var(--gilt);background:rgba(20,17,13,.85);color:var(--gilt);font-size:14px;font-weight:600}
#lcAdd.on{background:var(--gilt);color:#1a140c}
#gsetIn{gap:10px}#gsetIn .field>label{margin-bottom:4px}
.starters{gap:5px}.starters button{min-height:30px;padding:0 10px;font-size:13px;border-style:solid;border-color:var(--line)}
.tiles{gap:5px}.tiles button{min-height:32px;padding:0 10px;font-size:13px;border-radius:999px}
.tdesc{margin:4px 0 0}
#rp{gap:12px}
#rp .sec{display:grid;gap:8px}
#rp .sech{display:flex;align-items:baseline;justify-content:space-between;gap:8px;flex-wrap:wrap}
#rp .sech h3{font-size:15px;margin:0}
.rwalls{border:1px solid var(--gilt);border-radius:12px;padding:12px;background:linear-gradient(180deg,#2a2418,#1c1813);display:grid;gap:10px}
.rwalls .sech h3{font-size:17px;color:var(--gilt)}
.rwalls .rst{font-size:12.5px;color:var(--mute)}
.rwrow{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:start}
.rplan{display:block;touch-action:manipulation}
.rplan [data-pw]{cursor:pointer}
.rplan [data-pw] .hit{stroke:transparent;stroke-width:16}
.rplan [data-pw]:hover .ln,.rplan [data-pw].hov .ln{stroke:#ffd88a}
.rwside{display:grid;gap:6px;font-size:13px}
.rwside b{font-size:15px}.rwside small{color:var(--mute);line-height:1.35}
.dims{display:grid;gap:4px}.dims div{display:flex;align-items:center;gap:6px;font-size:13px}
.dims span{min-width:52px;color:var(--mute)}.dims b{min-width:54px;text-align:center;font-weight:600}
.dims button{width:32px;height:32px;border-radius:8px;border:1px solid var(--line);background:none;font-size:17px;line-height:1}
.dims button:hover{border-color:var(--gilt)}
.welev{overflow-x:auto;padding-top:2px}
.welev .wv{margin:0 auto}
.rwbtns{display:flex;gap:8px;flex-wrap:wrap}
.rwbtns button{min-height:38px;padding:0 12px;border-radius:8px;border:1px solid var(--line);background:none;font-size:13.5px}
.rwbtns button:hover{border-color:var(--gilt)}
.rwalls .bad{font-size:12.5px;color:#e8a07a;margin:0}
.thumbs .t{cursor:grab}
.thumbs .t .c button[data-mvr]{font-size:13px}
.mvmenu{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:13px;padding:10px;border:1px solid var(--gilt);border-radius:10px;background:var(--bg2)}
.mvmenu button{min-height:34px;padding:0 10px;border-radius:999px;border:1px solid var(--line);background:none;font-size:13px}
.mvmenu button:hover{border-color:var(--gilt)}
.setbtn{min-height:34px;padding:0 12px;border-radius:999px;border:1px solid var(--line);background:none;font-size:13px}
.setbtn[aria-expanded=true]{border-color:var(--gilt);color:var(--gilt)}
.sets{border:1px solid var(--line);border-radius:10px;background:var(--bg2);padding:8px;display:grid;gap:6px}
.sets input{min-height:38px;border-radius:8px;border:1px solid var(--line);background:var(--bg);padding:0 10px;font-size:14px;color:var(--ink)}
.sets .sl{max-height:330px;overflow:auto;display:grid;gap:2px}
.sets .sg{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--mute);padding:8px 4px 2px}
.sets .si{display:grid;grid-template-columns:78px 1fr auto;gap:8px;align-items:center;padding:4px;border:0;border-radius:8px;background:none;text-align:left;font-size:13.5px;color:var(--ink)}
.sets .si:hover{background:#2a2418}
.sets .si .mi{display:flex;gap:2px}.sets .si .mi img{width:24px;height:24px;object-fit:cover;border-radius:3px}
.sets .si small{color:var(--mute)}
.sets .none{font-size:13px;color:var(--mute);padding:8px}
#bp{background:#16304f}
#bp .rm text{pointer-events:none}
#bp .rm.dropon rect.rr{fill:#e3b75a55}
'''
rep('.credit{', CSS2 + '.credit{')

# ---- 1b: click a picture to see it large; the + / − button hangs or takes it down ----
rep('<span class="add">${k>=0?"−":"+"}</span>', '<span class="add" data-add="1" role="button" title="${k>=0?"Take down":"Hang in the selected room"}">${k>=0?"−":"+"}</span>')
rep(''' if(e.target.closest("[data-inf]")){e.stopPropagation();const b=t.getBoundingClientRect();showTip(r,b.left,b.top+40);return}
 hideTip();toggle(r.id)});''',''' if(e.target.closest("[data-inf]")){e.stopPropagation();const b=t.getBoundingClientRect();showTip(r,b.left,b.top+40);return}
 if(e.target.closest("[data-add]")){hideTip();toggle(r.id);return}
 hideTip();openLC(r.id,-1)});''')
rep('<a id="lcFull" target="_blank"', '<button id="lcAdd" hidden></button><a id="lcFull" target="_blank"')
s = s.replace("\n// ---------- walk-through ----------", '''
function updLcAdd(){const b=$("lcAdd");if(!b)return;const id=LC.id,inWalk=$("walk").classList.contains("show");if(!id||inWalk){b.hidden=true;return}
 const k=roomOfItem(id),nm=i=>G.rooms[i]&&G.rooms[i].name?`“${G.rooms[i].name}”`:"room "+(i+1);b.hidden=false;b.classList.toggle("on",k>=0);b.textContent=k>=0?`− Take down from ${nm(k)}`:`+ Hang in ${nm(act)}`}
{const _o=openLC;openLC=function(id,spot){_o(id,spot);updLcAdd()}}
$("lcAdd").onclick=()=>{if(LC.id){toggle(LC.id);updLcAdd()}};
// ---------- walk-through ----------''', 1)
rep('Tap a room on the plan to work on it. Paintings you click in the library go into the selected room.',
    'Click a room to work on it. Use + on a picture in the library to hang it in the selected room, or click the picture to see it large. Drag a picture from the room list onto another room to move it.')

# ---- share links: the entrance wall ----
s = s.replace('"LRE".includes(w)', '"LREF".includes(w)', 1)

# ---- 4: shorter names for the ready-made galleries ----
rep('$("starters").innerHTML=STARTERS.map((s,i)=>`<button data-s="${i}">${esc(s.title)}</button>`).join("");',
    '$("starters").innerHTML=STARTERS.map((s,i)=>`<button data-s="${i}" title="${esc(s.title)}">${esc(s.title.replace(/^The /,""))}</button>`).join("");')

# ---- 3: the blueprint, portrait: rooms run down the page, names beside them ----
cut('function renderBP(){', '\n$("bp").addEventListener("click"', r'''function renderBP(){
 const svg=$("bp"),Wpx=Math.max(260,svg.clientWidth||340),n=G.rooms.length;
 const lays=G.rooms.map((R,k)=>{try{return layoutRoom(R,G,k===n-1)}catch(e){return{D:9,W:6,items:[],ST:STY.ng}}});
 const maxW=Math.max(...lays.map(l=>l.W)),sumD=lays.reduce((a,l)=>a+l.D,0),gap=12,top=30,x0=26;
 const colW=Math.min(Wpx*.36,140),availH=Math.max(200,Math.min(440,95*n+60));
 const sc=Math.min(colW/maxW,(availH-top-(n-1)*gap)/sumD,16),cw=maxW*sc,tx=x0+cw+16,chars=Math.max(8,Math.floor((Wpx-tx-8)/7.2));
 let h=`<defs><pattern id="bpg" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M12 0H0V12" fill="none" stroke="#ffffff12"/></pattern></defs><rect width="100%" height="100%" fill="url(#bpg)"/>`;
 h+=`<path d="M${x0+cw/2} 6 v${top-12} m-5 -5 l5 5 l5 -5" stroke="#cfe3ff" stroke-width="1.6" fill="none"/><text x="${x0+cw/2+10}" y="16" fill="#cfe3ff" font-size="10">IN</text>`;
 let y=top;
 lays.forEach((l,k)=>{const R=G.rooms[k],w=l.W*sc,hh=l.D*sc,x=x0+(cw-w)/2,on=k===act,last=k===n-1,door=Math.min(w*.5,(l.ST?l.ST.door:1.8)*sc),cx=x+w/2;
  h+=`<g class="rm" data-k="${k}"><rect x="${x0-6}" y="${y-4}" width="${Wpx-x0}" height="${hh+8}" fill="transparent"/>`;
  h+=`<rect class="rr" x="${x}" y="${y}" width="${w}" height="${hh}" fill="${on?"#e3b75a33":"#ffffff08"}" stroke="${on?"#e3b75a":"#cfe3ff"}" stroke-width="${on?2.2:1.4}"/>`;
  h+=`<line x1="${cx-door/2}" y1="${y}" x2="${cx+door/2}" y2="${y}" stroke="#16304f" stroke-width="3"/>`;
  if(!last)h+=`<line x1="${cx-door/2}" y1="${y+hh}" x2="${cx+door/2}" y2="${y+hh}" stroke="#16304f" stroke-width="3"/><line x1="${cx}" y1="${y+hh}" x2="${cx}" y2="${y+hh+gap}" stroke="#cfe3ff55" stroke-width="1" stroke-dasharray="2 2"/>`;
  const col=on?"#ffd88a":"#ffffffcc";
  for(const it of l.items||[]){if(!it.dm)continue;const pw=Math.max(2,OW(it.dm)*sc);
   if(it.wall==="L")h+=`<rect x="${x+1.5}" y="${y+it.u*sc-pw/2}" width="2.5" height="${pw}" fill="${col}"/>`;
   else if(it.wall==="R")h+=`<rect x="${x+w-4}" y="${y+it.u*sc-pw/2}" width="2.5" height="${pw}" fill="${col}"/>`;
   else if(it.wall==="E")h+=`<rect x="${x+it.u*sc-pw/2}" y="${y+hh-4}" width="${pw}" height="2.5" fill="${col}"/>`;
   else if(it.wall==="F")h+=`<rect x="${x+w-it.u*sc-pw/2}" y="${y+1.5}" width="${pw}" height="2.5" fill="${col}"/>`}
  const nm=R.name||"Room "+(k+1),cut=nm.length>chars?nm.slice(0,chars-1)+"…":nm,np=R.items.length;
  h+=`<text x="${tx}" y="${y+hh/2-2}" fill="${on?"#fff":"#e6eefc"}" font-size="13.5" font-weight="${on?700:600}">${k+1} · ${esc(cut)}</text>`;
  h+=`<text x="${tx}" y="${y+hh/2+15}" fill="${on?"#ffd88a":"#cfe3ffaa"}" font-size="12">${np} picture${np===1?"":"s"} · ${l.D.toFixed(0)} × ${l.W.toFixed(0)} m</text></g>`;
  y+=hh+gap});
 const Hpx=Math.round(y-gap+10);svg.setAttribute("viewBox",`0 0 ${Wpx} ${Hpx}`);svg.style.height=Hpx+"px";svg.innerHTML=h}
// drag a picture from the room list onto another room on the plan
$("bp").addEventListener("dragover",e=>{const g=e.target.closest&&e.target.closest(".rm");for(const x of $("bp").querySelectorAll(".rm"))x.classList.toggle("dropon",x===g);if(g)e.preventDefault()});
$("bp").addEventListener("dragleave",()=>{for(const x of $("bp").querySelectorAll(".rm"))x.classList.remove("dropon")});
$("bp").addEventListener("drop",e=>{const g=e.target.closest&&e.target.closest(".rm");for(const x of $("bp").querySelectorAll(".rm"))x.classList.remove("dropon");if(!g)return;e.preventDefault();const d=(e.dataTransfer.getData("text/plain")||"").split(":");if(d[0]!=="mv")return;moveItem(+d[1],d[2],+g.dataset.k)});
function moveItem(from,id,to){const A=G.rooms[from],B=G.rooms[to];if(!A||!B||from===to)return;if(B.items.length>=MAXP){toast("That room is full");return}const j=A.items.indexOf(id);if(j<0)return;A.items.splice(j,1);if(A.pos)delete A.pos[id];B.items.push(id);toast(`Moved to ${B.name?"“"+B.name+"”":"room "+(to+1)}`);changed()}
$("bp").addEventListener("click"''')

# ---- 5, 6, 7: the room pane: walls first and prominent, then the pictures ----
cut('function renderRoom(){', '\nfunction renderPlan(){', r'''const ARRI={wall:"L",s:40,mv:null,sets:false,q:""};
function roomPlanSVG(lay,R,last,first){const W=lay.W,D=lay.D,ps=Math.min(104/W,150/D),pw=W*ps,ph=D*ps,m=14,dw=Math.min(pw*.5,lay.ST.door*ps),sel=ARRI.wall;
 const seg=(id,x1,y1,x2,y2,door)=>{const on=id===sel,c=on?"#e3b75a":"#cfe3ff",sw=on?5:3;let ln="";
  if(door){const mx=(x1+x2)/2,my=(y1+y2)/2,hx=x1===x2?0:dw/2,hy=y1===y2?0:dw/2;ln=`<line class="ln" x1="${x1}" y1="${y1}" x2="${mx-hx}" y2="${my-hy}" stroke="${c}" stroke-width="${sw}"/><line class="ln" x1="${mx+hx}" y1="${my+hy}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${sw}"/>`}
  else ln=`<line class="ln" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${sw}"/>`;
  return `<g data-pw="${id}" role="button" aria-label="${WALL_NAME[id]}"><title>${WALL_NAME[id]}</title><line class="hit" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/>${ln}</g>`};
 let h=`<svg class="rplan" width="${pw+2*m}" height="${ph+2*m+14}" viewBox="0 0 ${pw+2*m} ${ph+2*m+14}" aria-label="Plan of this room: click a wall"><rect x="${m}" y="${m+12}" width="${pw}" height="${ph}" fill="#16304f" rx="2"/>`;
 h+=`<text x="${m+pw/2}" y="10" text-anchor="middle" fill="#cfe3ffaa" font-size="9.5">${first?"ENTRANCE":"FROM PREVIOUS ROOM"}</text>`;
 const y0=m+12,col="#ffffffcc";
 for(const it of lay.items){const p=Math.max(2,OW(it.dm)*ps);
  if(it.wall==="L")h+=`<rect x="${m+4}" y="${y0+it.u*ps-p/2}" width="3" height="${p}" fill="${col}"/>`;
  else if(it.wall==="R")h+=`<rect x="${m+pw-7}" y="${y0+it.u*ps-p/2}" width="3" height="${p}" fill="${col}"/>`;
  else if(it.wall==="E")h+=`<rect x="${m+it.u*ps-p/2}" y="${y0+ph-7}" width="${p}" height="3" fill="${col}"/>`;
  else if(it.wall==="F")h+=`<rect x="${m+pw-it.u*ps-p/2}" y="${y0+4}" width="${p}" height="3" fill="${col}"/>`}
 if(lay.intro)h+=`<rect x="${m+pw-7}" y="${y0+(lay.intro.u-lay.intro.w/2)*ps}" width="3" height="${lay.intro.w*ps}" fill="#e9e3d6aa"/>`;
 h+=seg("F",m,y0,m+pw,y0,true)+seg("R",m+pw,y0,m+pw,y0+ph)+seg("E",m+pw,y0+ph,m,y0+ph,!last)+seg("L",m,y0+ph,m,y0);
 const lab=(id,x,y,a)=>`<text x="${x}" y="${y}" text-anchor="${a}" fill="${id===sel?"#ffd88a":"#cfe3ffaa"}" font-size="10" font-weight="600" pointer-events="none">${id}</text>`;
 return h+lab("L",m+9,y0+ph/2+3,"start")+lab("R",m+pw-9,y0+ph/2+3,"end")+lab("E",m+pw/2,y0+ph-10,"middle")+lab("F",m+pw/2,y0+16,"middle")+`</svg>`}
const WALL_HINT=(w,first)=>({L:"Standing in the room, the entrance is on your left.",R:"The entrance is on your right.",E:"Facing you as you walk in.",F:first?"Behind you as you walk in, either side of the gallery name.":"Behind you as you walk in, either side of the door."})[w];
function renderRoom(){
 const k=act,R=G.rooms[k];if(!R){$("rp").innerHTML="";return}
 const last=R.items.length?isLastRoom(R):k===G.rooms.length-1,first=R.items.length?isFirstRoom(R):k===0,lay=layoutRoom(R,G,last);
 const wl=ARRI.wall,len=wallLen(lay,wl),inner=Math.max(240,($("rp").clientWidth||420)-26-26),s=Math.min(60,inner/len);ARRI.s=s;
 const pre=PRESETS(),q=ARRI.q.toLowerCase();
 let setsHTML="";if(ARRI.sets){const groups={};for(const p of pre){const g=p.label.replace(/^.*\((.*)\)$/,"$1");const txt=(p.R.name+" "+g+" "+p.R.items.map(id=>BY[id]?BY[id].a||"":"").join(" ")).toLowerCase();if(q&&!txt.includes(q))continue;(groups[g]=groups[g]||[]).push(p)}
  const gs=Object.keys(groups);setsHTML=`<div class="sets"><input data-setq placeholder="Search sets: artist, subject, gallery…" value="${esc(ARRI.q)}" aria-label="Search ready-made sets"><div class="sl">${gs.length?gs.map(g=>`<div class="sg">${esc(g.replace(/^The /,""))}</div>`+groups[g].map(p=>`<button class="si" data-set="${p.k}"><span class="mi">${p.R.items.filter(id=>BY[id]).slice(0,3).map(id=>`<img src="${th(id)}" alt="">`).join("")}</span><span>${esc(p.R.name)}</span><small>${p.R.items.filter(id=>BY[id]).length}</small></button>`).join("")).join(""):`<div class="none">No sets match “${esc(ARRI.q)}”.</div>`}</div></div>`}
 const mvTitle=ARRI.mv&&BY[ARRI.mv]?BY[ARRI.mv].t:"";
 $("rp").innerHTML=`<div class="top"><input value="${esc(R.name)}" data-name maxlength="40" aria-label="Room name" placeholder="Room ${k+1}">${G.rooms.length>1?`<button class="ic" data-del aria-label="Remove this room" title="Remove this room">🗑</button>`:""}</div>
  <section class="rwalls"><div class="sech"><h3>✥ Arrange the walls</h3><span class="rst">${R.pos?"Arranged by hand":"Arranged automatically"}</span></div>
   <div class="rwrow">${roomPlanSVG(lay,R,last,first)}<div class="rwside"><b>${WALL_NAME[wl]}</b><small>${WALL_HINT(wl,first)} Click a wall on the plan to see it.</small>
    <div class="dims"><div><span>Length</span><button data-dim="len:-1" aria-label="Shorter">−</button><b>${lay.D.toFixed(1)} m</b><button data-dim="len:1" aria-label="Longer">+</button></div>
     <div><span>Width</span><button data-dim="wd:-0.5" aria-label="Narrower">−</button><b>${lay.W.toFixed(1)} m</b><button data-dim="wd:0.5" aria-label="Wider">+</button></div>
     <div><span>Height</span><button data-dim="ht:-0.2" aria-label="Lower ceiling">−</button><b>${lay.ST.H.toFixed(1)} m</b><button data-dim="ht:0.2" aria-label="Higher ceiling">+</button></div></div></div></div>
   <div class="welev">${wallHTML(lay,R,wl,s,last,first)}</div>
   <p class="bad" hidden>Some paintings overlap each other, the door or a panel (outlined in red).</p>
   <p class="fnote">Drag a painting to move it along or up the wall. Drag it onto another wall on the plan to move it there. Arrow keys nudge a selected painting by 10 cm.</p>
   <div class="rwbtns">${R.pos?`<button data-auto>↺ Back to automatic</button>`:""}<button data-arr>Hanging style, frames, lighting, introduction · all walls…</button></div></section>
  <section class="sec"><div class="sech"><h3>Pictures <small style="font-weight:400;color:var(--mute)">${R.items.length} of ${MAXP}</small></h3><button class="setbtn" data-sets aria-expanded="${ARRI.sets}">Fill with a ready-made set ${ARRI.sets?"▴":"▾"}</button></div>${setsHTML}
   ${ARRI.mv&&R.items.includes(ARRI.mv)?`<div class="mvmenu"><span>Move “${esc(mvTitle.length>40?mvTitle.slice(0,39)+"…":mvTitle)}” to</span>${G.rooms.map((r,i)=>i===k?"":`<button data-mvto="${i}">${esc(r.name||"Room "+(i+1))}</button>`).join("")}${G.rooms.length<MAXR?`<button data-mvto="new">+ A new room</button>`:""}<button data-mvx>Cancel</button></div>`:""}
   <div class="thumbs">${R.items.length?R.items.map((id,j)=>{const r=BY[id];if(!r)return"";return `<div class="t" draggable="true" data-tid="${id}" title="${esc(r.t+" — "+(r.a||""))}"><img src="${th(id)}" alt="${esc(r.t)}" draggable="false"><div class="c"><button data-mv="${j}:-1" aria-label="Move earlier">‹</button><button data-mvr="${id}" aria-label="Move to another room" title="Move to another room">⇄</button><button data-rm="${j}" aria-label="Remove">×</button><button data-mv="${j}:1" aria-label="Move later">›</button></div></div>`}).join(""):`<div class="empty">Use + on pictures in the library to hang them here, or fill the room with a ready-made set.</div>`}</div></section>
  <section class="sec"><div><span class="lbl">How this room is hung</span><select data-hang><option value="">Same as the gallery (${HANG_NAME[G.hang||"classic"].toLowerCase()})</option>${HANG_LIST.map(([v,t])=>`<option value="${v}"${R.hang===v?" selected":""}>${t}</option>`).join("")}</select></div>
  <div><span class="lbl">Wall colour</span><div class="sw" role="group" aria-label="Wall colour">${COLORS.map(([nm,c],i)=>`<button style="background:${c}" aria-pressed="${R.c===i}" data-col="${i}" aria-label="${nm}" title="${nm}"></button>`).join("")}</div></div></section>`;
 const wb=$("rp").querySelector(".welev");if(wb&&markBad(wb))$("rp").querySelector(".rwalls .bad").hidden=false}
function stepDim(k,kind,dv){const R=G.rooms[k],st=STY[G.style]||STY.ng,lay=layoutRoom(R,G,isLastRoom(R)||k===G.rooms.length-1);
 if(kind==="wd"){R.wd=Math.max(Math.ceil((st.door+1.6)*2)/2,Math.min(18,Math.round(((R.wd||WD)+dv)*2)/2));if(R.wd===WD)delete R.wd}
 else if(kind==="ht"){R.ht=Math.max(st.doorH+.9,Math.min(9,Math.round(((R.ht||st.H)+dv)*10)/10));if(Math.abs(R.ht-st.H)<.01)delete R.ht}
 else{let min=R.pos?LMIN:layoutRoom(Object.assign({},R,{len:LMIN}),G,isLastRoom(R)).D;if(R.pos)for(const x of lay.items)if(x.wall==="L"||x.wall==="R")min=Math.max(min,x.u+OW(x.dm)/2+(lay.lab?LGAP+LBL:0)+.3);
  const want=Math.round((lay.D+dv)*2)/2;if(want<min-.01)toast(`${min.toFixed(1)} m is as short as this room can be with these pictures`);R.len=Math.max(min,Math.min(40,want))}
 save();renderBP();renderRoom()}
wallDrag($("rp"),()=>({k:act,s:ARRI.s,plan:$("rp").querySelector(".rplan"),redraw:w=>{if(w)ARRI.wall=w;renderBP();renderRoom()}}));
$("rp").addEventListener("click",e=>{const R=G.rooms[act];if(!R)return;let t;
 if(t=e.target.closest("[data-pw]")){ARRI.wall=t.dataset.pw;renderRoom();return}
 if(t=e.target.closest("[data-dim]")){const [kd,dv]=t.dataset.dim.split(":");stepDim(act,kd,+dv);return}
 if(t=e.target.closest("[data-auto]")){delete R.pos;delete R.len;save();renderBP();renderRoom();return}
 if(t=e.target.closest("[data-sets]")){ARRI.sets=!ARRI.sets;renderRoom();if(ARRI.sets){const i=$("rp").querySelector("[data-setq]");if(i)i.focus()}return}
 if(t=e.target.closest("[data-set]")){const p=PRESETS().find(x=>x.k===t.dataset.set);if(!p)return;const S=p.R,keep=new Set(G.rooms.flatMap((r,i)=>i===act?[]:r.items));
  const items=S.items.filter(id=>BY[id]&&!keep.has(id)).slice(0,MAXP);G.rooms[act]=Object.assign({},S,{items});ARRI.sets=false;ARRI.q="";changed();toast(`“${S.name}” hung in room ${act+1}`);return}
 if(t=e.target.closest("[data-mvr]")){ARRI.mv=t.dataset.mvr;renderRoom();return}
 if(t=e.target.closest("[data-mvx]")){ARRI.mv=null;renderRoom();return}
 if(t=e.target.closest("[data-mvto]")){const id=ARRI.mv;ARRI.mv=null;let to=t.dataset.mvto;if(to==="new"){addRoomQuiet();to=G.rooms.length-1}else to=+to;moveItem(act,id,to);return}},true);
function addRoomQuiet(){G.rooms.push({name:"Room "+["one","two","three","four","five","six","seven","eight"][G.rooms.length],c:G.rooms.length%COLORS.length,items:[]})}
$("rp").addEventListener("input",e=>{if(e.target.matches("[data-setq]")){ARRI.q=e.target.value;const pos=e.target.selectionStart;renderRoom();const i=$("rp").querySelector("[data-setq]");if(i){i.focus();i.setSelectionRange(pos,pos)}}});
$("rp").addEventListener("dragstart",e=>{const t=e.target.closest&&e.target.closest(".t[data-tid]");if(!t)return;e.dataTransfer.setData("text/plain","mv:"+act+":"+t.dataset.tid);e.dataTransfer.effectAllowed="move"});
function renderPlan(){''')
rep('$("bp").addEventListener("click",e=>{const g=e.target.closest(".rm");if(!g)return;act=+g.dataset.k;renderPlan()});',
    '$("bp").addEventListener("click",e=>{const g=e.target.closest(".rm");if(!g)return;if(act!==+g.dataset.k){ARRI.mv=null;ARRI.sets=false}act=+g.dataset.k;renderPlan()});')

rep("map(([id,[w,u,y]])=>`${enc36(id)}:${w}:${Math.round(u*100)}:${Math.round(y*100)}`)","map(([id,[w,u,y,k]])=>`${enc36(id)}:${w}:${Math.round(u*100)}:${Math.round(y*100)}${k?\":\"+Math.round(k*100):\"\"}`)")
rep('const [id,w,u,y]=e.split(":");if(BY[q(id)]&&"LREF".includes(w))R.pos[q(id)]=[w,+u/100,+y/100]','const [id,w,u,y,kk]=e.split(":");if(BY[q(id)]&&"LREF".includes(w)){R.pos[q(id)]=[w,+u/100,+y/100];if(kk)R.pos[q(id)].push(+kk/100)}')
# no details pop-up when hovering a library picture: the title and artist are already on the card
rep('''$("grid").addEventListener("pointerover",e=>{if(e.pointerType!=="mouse")return;const t=e.target.closest(".tile");clearTimeout(tipT);if(!t){hideTip();return}tipT=setTimeout(()=>{const b=t.getBoundingClientRect();showTip(BY[t.dataset.id],b.right-10,b.top)},380)});''','')
