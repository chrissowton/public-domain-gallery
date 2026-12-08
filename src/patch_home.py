# Home page redesign: 2/3 library + 1/3 builder, picture chips, compact settings,
# blueprint of rooms, one room at a time.
def cut(a, b, new):
    global s
    i = s.index(a); j = s.index(b, i) + len(b)
    s = s[:i] + new + s[j:]

# ---- layout + CSS ----
rep('main{display:grid;grid-template-columns:minmax(0,1fr) 400px;min-height:0}',
    'main{display:grid;grid-template-columns:minmax(0,2fr) minmax(360px,1fr);min-height:0}')
rep('#chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scrollbar-width:thin}',
    '#chips{display:flex;gap:8px;flex-wrap:wrap;padding-bottom:4px}')
CSS = '''
#chips .chip{position:relative;overflow:hidden;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--line);color:#fff;background:#2a251c center/cover no-repeat;font-weight:600;text-shadow:0 1px 3px #000c;isolation:isolate}
#chips .chip::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0009,#0006);z-index:-1;transition:background .2s}
#chips .chip:hover::before{background:linear-gradient(90deg,#0007,#0003)}
#chips .chip[aria-pressed=true]{border-color:var(--gilt);box-shadow:0 0 0 2px var(--gilt)}
#chips .chip[aria-pressed=true]::before{background:linear-gradient(90deg,#0005,#0002)}
#gset{border:1px solid var(--line);border-radius:12px;background:var(--bg)}
#gset>summary{list-style:none;cursor:pointer;padding:12px 14px;display:flex;justify-content:space-between;gap:10px;align-items:center;min-height:44px}
#gset>summary::-webkit-details-marker{display:none}
#gset>summary b{font-size:15px}#gset>summary span{font-size:13px;color:var(--mute);text-align:right}
#gset>summary::after{content:"▾";color:var(--mute);transition:transform .2s}#gset[open]>summary::after{transform:rotate(180deg)}
#gsetIn{padding:0 14px 14px;display:grid;gap:14px}
.tiles{display:flex;flex-wrap:wrap;gap:6px}
.tiles button{min-height:38px;padding:0 12px;border-radius:8px;border:1px solid var(--line);background:var(--bg2);font-size:14px;position:relative}
.tiles button[aria-pressed=true]{border-color:var(--gilt);box-shadow:0 0 0 1px var(--gilt);background:#2a2418}
.tiles button[data-tip]:hover::after,.tiles button[data-tip]:focus-visible::after{content:attr(data-tip);position:absolute;left:50%;transform:translateX(-50%);bottom:calc(100% + 6px);width:230px;padding:8px 10px;border-radius:8px;background:#000e;color:#eee;font-size:12.5px;line-height:1.4;z-index:20;pointer-events:none;text-align:left;font-weight:400}
.tdesc{font-size:12.5px;color:var(--mute);line-height:1.4;margin:6px 0 0}
#bpBox{display:grid;gap:8px}
#bpHead{display:flex;align-items:center;justify-content:space-between;gap:10px}
#bpHead h2{font-size:16px;margin:0}
.stepper{display:flex;align-items:center;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.stepper button{width:40px;height:38px;border:0;background:var(--bg2);font-size:18px}.stepper button:disabled{opacity:.35}
.stepper b{min-width:64px;text-align:center;font-size:14px;font-weight:600}
#bp{width:100%;display:block;border-radius:10px;background:#16304f;cursor:pointer;touch-action:manipulation}
#bp .rm{cursor:pointer}
#rp{border:1px solid var(--gilt);border-radius:12px;padding:12px;display:grid;gap:10px;background:var(--bg)}
#rp .top{display:flex;gap:8px;align-items:center}
#rp .top input{flex:1;min-height:40px;border-radius:8px;border:1px solid var(--line);background:var(--bg2);padding:0 10px;font-weight:600;font-size:15px}
#rp .ic{width:40px;height:40px;border-radius:8px;border:1px solid var(--line);background:none;flex:none}
#rp select{width:100%;min-height:40px;border-radius:8px;border:1px solid var(--line);background:var(--bg2);padding:0 8px;font-size:14px;color:var(--ink)}
#rp .lbl{font-size:12.5px;color:var(--mute);margin-bottom:4px;display:block}
.thumbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(72px,1fr));gap:6px}
.thumbs .t{position:relative;aspect-ratio:1;border-radius:6px;overflow:hidden;background:#000}
.thumbs .t img{width:100%;height:100%;object-fit:cover;display:block}
.thumbs .t .c{position:absolute;inset:auto 0 0 0;display:flex;justify-content:space-between;background:#000b;opacity:0;transition:opacity .15s}
.thumbs .t:hover .c,.thumbs .t:focus-within .c{opacity:1}
@media(hover:none){.thumbs .t .c{opacity:1}}
.thumbs .t .c button{flex:1;height:26px;border:0;background:none;color:#fff;font-size:14px;padding:0}
.thumbs .empty{grid-column:1/-1;font-size:13.5px;color:var(--mute);padding:14px;border:1px dashed var(--line);border-radius:8px;text-align:center}
'''
rep('.credit{', CSS + '.credit{')

# ---- HTML of the builder ----
cut('<div class="field"><label for="gTitle">Gallery name</label>',
    'Use “Arrange walls” on a room to drag paintings exactly where you want them.</p>',
'''<div class="field"><label for="gTitle">Gallery name</label><input id="gTitle" maxlength="70" placeholder="My gallery"></div>
    <details id="gset"><summary><b>Gallery settings</b><span id="gsum"></span></summary>
     <div id="gsetIn">
      <div class="two">
       <div class="field"><label for="gFor">For</label><input id="gFor" maxlength="40" placeholder="Optional"></div>
       <div class="field"><label for="gFrom">From</label><input id="gFrom" maxlength="40" placeholder="Optional"></div>
      </div>
      <div class="field"><label>Start from a ready-made gallery</label><div class="starters" id="starters"></div></div>
      <div class="field"><label>Gallery building</label><div class="tiles" id="stys"></div><p class="tdesc" id="styD"></p></div>
      <div class="field"><label>How the pictures are hung</label><div class="tiles" id="hangs"></div><p class="tdesc" id="hangD"></p></div>
     </div>
    </details>
    <div id="bpBox">
     <div id="bpHead"><h2>Your rooms</h2><div class="stepper" role="group" aria-label="Number of rooms"><button id="rMinus" aria-label="Remove the last room">−</button><b id="rN"></b><button id="rPlus" aria-label="Add a room">+</button></div></div>
     <svg id="bp" role="img" aria-label="Floor plan of your gallery"></svg>
     <p class="hintline">Tap a room on the plan to work on it. Paintings you click in the library go into the selected room.</p>
    </div>
    <div id="rp"></div>''')

# ---- chips with pictures ----
rep('$("chips").innerHTML=PERIODS.map(p=>`<button class="chip" aria-pressed="${p==="All"}" data-p="${p}">${p}</button>`).join("");',
'''const CHIP_IMG={"All":"Q45585","✦ With close-up details":"Q321303","Medieval and early Renaissance":"Q2016193","Renaissance":"Q12418","Baroque and Golden Age":"Q219831","Rococo and Enlightenment":"Q531329","Romantic era":"Q311243","Impressionist era and after":"Q328523","Modern art to 1930":"Q2990634","Botanical prints":"B21"};
function renderChips(){$("chips").innerHTML=PERIODS.map(p=>{const id=CHIP_IMG[p],u=id&&TH[id];return `<button class="chip" aria-pressed="${p===period}" data-p="${p}"${u?` style="background-image:url('${u}')"`:""}>${p}</button>`}).join("")}
renderChips();''')

# ---- builder logic ----
cut('function renderStyles(){', '$("addRoom").disabled=G.rooms.length>=MAXR}',
r'''function renderStyles(){
 const hg=G.hang||"classic",st=G.style||"ng";
 $("hangs").innerHTML=HANG_LIST.map(([k,t,d])=>`<button data-hg="${k}" data-tip="${esc(d)}" aria-pressed="${hg===k}">${t}</button>`).join("");
 $("stys").innerHTML=STYLES.map(([k,t,d])=>`<button data-sty="${k}" data-tip="${esc(d)}" aria-pressed="${st===k}">${t}</button>`).join("");
 const S=STYLES.find(x=>x[0]===st)||STYLES[0],H=HANG_LIST.find(x=>x[0]===hg)||HANG_LIST[0];
 $("styD").textContent=S[2];$("hangD").textContent=H[2]+" Each room can also be hung its own way.";
 $("gsum").textContent=S[1]+" · "+H[1]}
$("hangs").onclick=e=>{const b=e.target.closest("[data-hg]");if(!b)return;G.hang=b.dataset.hg;for(const R of G.rooms){if(!R.hang){delete R.pos;delete R.lab}}save();renderPlan()};
$("stys").onclick=e=>{const b=e.target.closest("[data-sty]");if(!b)return;G.style=b.dataset.sty;save();renderStyles()};
const PRESETS=()=>{const out=[];(STARTERS||[]).forEach((s,i)=>s.rooms.forEach((R,j)=>out.push({k:i+":"+j,label:R.name+" ("+s.title+")",R})));return out};
function renderBP(){
 const svg=$("bp"),Wpx=Math.max(240,svg.clientWidth||340),n=G.rooms.length;
 const lays=G.rooms.map((R,k)=>{try{return layoutRoom(R,G,k===n-1)}catch(e){return{D:12,W:9.6,items:[]}}});
 const maxW=Math.max(...lays.map(l=>l.W),9.6),pad=26,avail=Wpx-pad*2;
 // split rooms into rows so they stay a readable size
 let rows=[[0]];for(let k=1;k<n;k++)rows[rows.length-1].push(k);
 const rowD=r=>r.reduce((a,k)=>a+lays[k].D,0);
 for(let tries=0;tries<8;tries++){const longest=Math.max(...rows.map(rowD));if(avail/longest>=5.5||rows.every(r=>r.length===1))break;
  const per=Math.ceil(n/(rows.length+1));rows=[];for(let k=0;k<n;k+=per)rows.push([...Array(Math.min(per,n-k)).keys()].map(i=>i+k))}
 const sc=Math.min(9,avail/Math.max(...rows.map(rowD))),rowH=maxW*sc+44,Hpx=Math.round(rows.length*rowH+16);
 svg.setAttribute("viewBox",`0 0 ${Wpx} ${Hpx}`);svg.style.height=Hpx+"px";
 let h=`<defs><pattern id="bpg" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M12 0H0V12" fill="none" stroke="#ffffff12"/></pattern></defs><rect width="100%" height="100%" fill="url(#bpg)"/>`;
 rows.forEach((row,ri)=>{const cy=10+ri*rowH+maxW*sc/2+6;let x=pad;
  h+=ri===0?`<path d="M${pad-20} ${cy} h12 m-5 -5 l5 5 l-5 5" stroke="#cfe3ff" stroke-width="1.6" fill="none"/><text x="${pad-22}" y="${cy-10}" fill="#cfe3ff" font-size="10">IN</text>`:`<path d="M${pad-18} ${cy-rowH+maxW*sc/2+16} v${rowH-maxW*sc/2-16} h10 m-5 -5 l5 5 l-5 5" stroke="#cfe3ff88" stroke-width="1.4" fill="none" stroke-dasharray="3 3"/>`;
  row.forEach(k=>{const l=lays[k],R=G.rooms[k],w=l.D*sc,hh=l.W*sc,y0=cy-hh/2,on=k===act,door=Math.min(hh*.36,2.6*sc),last=k===n-1,rowEnd=k===row[row.length-1];
  h+=`<g class="rm" data-k="${k}"><rect x="${x}" y="${y0}" width="${w}" height="${hh}" fill="${on?"#e3b75a33":"#ffffff08"}" stroke="${on?"#e3b75a":"#cfe3ff"}" stroke-width="${on?2.2:1.4}"/>`;
  h+=`<line x1="${x}" y1="${cy-door/2}" x2="${x}" y2="${cy+door/2}" stroke="#16304f" stroke-width="3"/>`;
  if(!last)h+=`<line x1="${x+w}" y1="${cy-door/2}" x2="${x+w}" y2="${cy+door/2}" stroke="#16304f" stroke-width="3"/>`;
  for(const it of l.items||[]){if(!it.dm)continue;const pw=Math.max(2,OW(it.dm)*sc),col=on?"#ffd88a":"#ffffffcc";
   if(it.wall==="L")h+=`<rect x="${x+it.u*sc}" y="${y0+1.5}" width="${pw}" height="3" fill="${col}"/>`;
   else if(it.wall==="R")h+=`<rect x="${x+it.u*sc}" y="${y0+hh-4.5}" width="${pw}" height="3" fill="${col}"/>`;
   else if(it.wall==="E")h+=`<rect x="${x+w-4.5}" y="${y0+it.u*sc}" width="3" height="${pw}" fill="${col}"/>`}
  const nm=R.name||"Room "+(k+1),fit=Math.floor(w/6.6);
  if(fit>=4)h+=`<text x="${x+w/2}" y="${cy+4}" text-anchor="middle" fill="${on?"#fff":"#cfe3ffcc"}" font-size="11">${esc(nm.length>fit?nm.slice(0,fit-1)+"…":nm)}</text>`;
  h+=`<text x="${x+w/2}" y="${y0+hh+14}" text-anchor="middle" fill="${on?"#ffd88a":"#cfe3ff"}" font-size="11" font-weight="${on?700:500}">${k+1}${w>58?` · ${R.items.length} pic${R.items.length===1?"":"s"}`:""}</text></g>`;
  x+=w})});
 svg.innerHTML=h}
$("bp").addEventListener("click",e=>{const g=e.target.closest(".rm");if(!g)return;act=+g.dataset.k;renderPlan()});
function renderRoom(){
 const k=act,R=G.rooms[k];if(!R){$("rp").innerHTML="";return}
 const pre=PRESETS();
 $("rp").innerHTML=`<div class="top"><input value="${esc(R.name)}" data-name maxlength="40" aria-label="Room name" placeholder="Room ${k+1}">${G.rooms.length>1?`<button class="ic" data-del aria-label="Remove this room" title="Remove this room">🗑</button>`:""}</div>
  <div><span class="lbl">Fill this room with a ready-made set</span><select data-preset><option value="">Choose a set…</option>${pre.map(p=>`<option value="${p.k}">${esc(p.label)}</option>`).join("")}</select></div>
  <div><span class="lbl">How this room is hung</span><select data-hang><option value="">Same as the gallery (${HANG_NAME[G.hang||"classic"].toLowerCase()})</option>${HANG_LIST.map(([v,t])=>`<option value="${v}"${R.hang===v?" selected":""}>${t}</option>`).join("")}</select></div>
  <div><span class="lbl">Wall colour</span><div class="sw" role="group" aria-label="Wall colour">${COLORS.map(([nm,c],i)=>`<button style="background:${c}" aria-pressed="${R.c===i}" data-col="${i}" aria-label="${nm}" title="${nm}"></button>`).join("")}</div></div>
  <div class="rset"><button class="sm" data-arr${R.items.length?"":" disabled"}>✥ Arrange walls${R.pos?" (by hand)":""}</button></div>
  <div><span class="lbl">${R.items.length} of ${MAXP} pictures</span><div class="thumbs">${R.items.length?R.items.map((id,j)=>{const r=BY[id];if(!r)return"";return `<div class="t" title="${esc(r.t+" — "+(r.a||""))}"><img src="${th(id)}" alt="${esc(r.t)}"><div class="c"><button data-mv="${j}:-1" aria-label="Move earlier">‹</button><button data-rm="${j}" aria-label="Remove">×</button><button data-mv="${j}:1" aria-label="Move later">›</button></div></div>`}).join(""):`<div class="empty">Click pictures in the library to hang them here, or choose a ready-made set above.</div>`}</div></div>`}
function renderPlan(){
 const n=total();renderStyles();$("tCount").textContent=n?`(${n})`:"";
 $("walkBtn").disabled=$("shareBtn").disabled=n===0;
 if(act>=G.rooms.length)act=G.rooms.length-1;
 $("rN").textContent=G.rooms.length+(G.rooms.length>1?" rooms":" room");
 $("rMinus").disabled=G.rooms.length<=1;$("rPlus").disabled=G.rooms.length>=MAXR;
 renderBP();renderRoom()}
new ResizeObserver(()=>renderBP()).observe($("bp"));
function addRoom(){if(G.rooms.length>=MAXR)return;G.rooms.push({name:"Room "+["one","two","three","four","five","six","seven","eight"][G.rooms.length],c:G.rooms.length%COLORS.length,items:[]});act=G.rooms.length-1;changed()}
$("rPlus").onclick=addRoom;
$("rMinus").onclick=e=>{if(G.rooms.length<=1)return;const L=G.rooms[G.rooms.length-1];if(L.items.length&&!e.currentTarget.dataset.sure){const b=e.currentTarget;b.dataset.sure=1;toast(`The last room has ${L.items.length} picture${L.items.length>1?"s":""}. Press − again to remove it.`);setTimeout(()=>delete b.dataset.sure,3000);return}delete e.currentTarget.dataset.sure;G.rooms.pop();changed()};''')

# room pane events replace the old #rooms handlers
cut('$("rooms").addEventListener("click",e=>{', '$("addRoom").onclick=()=>{if(G.rooms.length>=MAXR)return;G.rooms.push({name:"Room "+["one","two","three","four","five","six","seven","eight"][G.rooms.length],c:G.rooms.length%COLORS.length,items:[]});act=G.rooms.length-1;changed()};',
r'''$("rp").addEventListener("click",e=>{
 const k=act,R=G.rooms[k];if(!R)return;let t;
 if(t=e.target.closest("[data-del]")){if(R.items.length&&!confirmInline(t))return;G.rooms.splice(k,1);act=Math.max(0,Math.min(act,G.rooms.length-1));changed();return}
 if(t=e.target.closest("[data-arr]")){openArr(k);return}
 if(t=e.target.closest("[data-col]")){R.c=+t.dataset.col;changed();return}
 if(t=e.target.closest("[data-mv]")){const [j,d]=t.dataset.mv.split(":").map(Number),a=R.items,n=j+d;if(n>=0&&n<a.length){[a[j],a[n]]=[a[n],a[j]];delete R.pos;changed()}return}
 if(t=e.target.closest("[data-rm]")){R.items.splice(+t.dataset.rm,1);changed();return}});
function confirmInline(b){if(b.dataset.sure){return true}b.dataset.sure=1;b.textContent="Sure?";b.style.width="auto";b.style.padding="0 8px";setTimeout(()=>{if(b.isConnected){delete b.dataset.sure;b.textContent="🗑";b.style.width="";b.style.padding=""}},2500);return false}
$("rp").addEventListener("change",e=>{const R=G.rooms[act];if(!R)return;const t=e.target;
 if(t.matches("[data-hang]")){if(t.value)R.hang=t.value;else delete R.hang;delete R.pos;delete R.len;delete R.lab;changed();return}
 if(t.matches("[data-preset]")&&t.value){const p=PRESETS().find(x=>x.k===t.value);if(!p)return;const S=p.R,keep=new Set(G.rooms.flatMap((r,i)=>i===act?[]:r.items));
  const items=S.items.filter(id=>BY[id]&&!keep.has(id)).slice(0,MAXP);G.rooms[act]=Object.assign({},S,{items});changed();toast(`“${S.name}” hung in room ${act+1}`)}});
$("rp").addEventListener("input",e=>{if(e.target.matches("[data-name]")){G.rooms[act].name=e.target.value;save();renderBP()}});''')

rep('  renderPlan()}).catch(()=>{}));', '  renderPlan();renderChips()}).catch(()=>{}));')
