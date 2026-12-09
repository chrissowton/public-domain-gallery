# ===== salon hanging, wall arranging, room introductions =====
L=s.split('\n'); i=L.index('function engine(){')
s='\n'.join(L[:i])+'\n'+open('layout.js').read()+'\n'+'\n'.join(L[i:])
rep('// ---------- walk-through ----------',open('arr.js').read()+'\n// ---------- walk-through ----------')
rep('const MAXR=8,MAXP=9;','const MAXR=8,MAXP=24;')
rep('Up to 9 paintings per room, 8 rooms. They are hung at their real sizes.','Up to 24 paintings per room and 8 rooms; each room grows to fit. Paintings are hung at their real sizes. Use “Arrange walls” on a room to drag paintings exactly where you want them.')
rep('Building styles are inspired by, not copies of, the galleries named.','Room introductions: written by Claude.')
rep('<div class="field"><label>Gallery building</label><div class="stys" id="stys"></div></div>','<div class="field"><label>Gallery building</label><div class="stys" id="stys"></div></div>\n    <div class="field"><label>How the pictures are hung</label><div class="stys" id="hangs"></div><span class="fnote">Each room can be changed separately below, or while you walk through.</span></div>')
rep('function renderStyles(){$("stys").innerHTML=', 'function renderStyles(){$("hangs").innerHTML=HANG_LIST.map(([k,t,d])=>`<button data-hg="${k}" aria-pressed="${(G.hang||"classic")===k}"><b>${t}</b><span>${d}</span></button>`).join("");$("stys").innerHTML=')
rep('$("stys").onclick=e=>', '$("hangs").onclick=e=>{const b=e.target.closest("[data-hg]");if(!b)return;G.hang=b.dataset.hg;for(const R of G.rooms){if(!R.hang){delete R.pos;delete R.lab}}save();renderPlan()};\n$("stys").onclick=e=>')
rep('aria-label="${nm}" title="${nm}"></button>`).join("")}</div>',
 'aria-label="${nm}" title="${nm}"></button>`).join("")}</div>\n  <div class="rset"><select data-hang="${k}" aria-label="How room ${k+1} is hung"><option value="">Hang: default (${HANG_NAME[G.hang||"classic"].toLowerCase()})</option>${HANG_LIST.map(([v,t])=>`<option value="${v}"${R.hang===v?" selected":""}>Hang: ${t.toLowerCase()}</option>`).join("")}</select><button class="sm" data-arr="${k}"${R.items.length?"":" disabled"}>✥ Arrange walls${R.pos?" (by hand)":""}</button></div>')
rep('if(t=e.target.closest("[data-col]")){', 'if(t=e.target.closest("[data-arr]")){act=k;openArr(k);return}\n if(t=e.target.closest("[data-col]")){')
rep('$("rooms").addEventListener("input",e=>{', '$("rooms").addEventListener("change",e=>{const t=e.target.closest("[data-hang]");if(!t)return;const R=G.rooms[+t.dataset.hang];if(t.value)R.hang=t.value;else delete R.hang;delete R.pos;delete R.len;delete R.lab;changed()});\n$("rooms").addEventListener("input",e=>{')
rep('function blank(){return{title:"",forN:"",fromN:"",style:"ng",', 'function blank(){return{title:"",forN:"",fromN:"",style:"ng",hang:"classic",')
rep('G={title:s.title,style:s.style||G.style||"ng",', 'G={title:s.title,style:s.style||G.style||"ng",hang:G.hang||"classic",')
# share links carry hanging, arrangement and introductions
rep('const o={v:1,s:G.style||"ng",t:G.title,f:G.forN,m:G.fromN,r:G.rooms.filter(R=>R.items.length).map(R=>[R.name,R.c,R.items.map(id=>(+id.slice(1)).toString(36)).join(".")])};',
 'const HC={classic:"c",salon:"s",grid:"g",centre:"m",symmetric:"y",cluster:"k"};\nconst ro=R=>{const o={};if(R.hang)o.h=HC[R.hang]||"c";if(R.wd)o.w=R.wd;if(R.ht)o.t=R.ht;if(R.fr)o.fr=R.fr;if(R.mt)o.mt=1;if(R.lt)o.lt=R.lt;if(R.gr)o.gr=R.gr;if(R.uni)o.u=1;if(R.lab!==undefined)o.l=R.lab?1:0;if(R.len)o.n=R.len;if(R.intro===false)o.i=0;else if(typeof R.intro==="string"&&R.intro.trim())o.i=R.intro.trim();\n  if(R.pos)o.p=Object.entries(R.pos).filter(([id])=>R.items.includes(id)).map(([id,[w,u,y]])=>`${(+id.slice(1)).toString(36)}:${w}:${Math.round(u*100)}:${Math.round(y*100)}`).join(",");return Object.keys(o).length?o:null};\n const o={v:2,s:G.style||"ng",h:G.hang&&G.hang!=="classic"?HC[G.hang]:undefined,t:G.title,f:G.forN,m:G.fromN,r:G.rooms.filter(R=>R.items.length).map(R=>{const a=[R.name,R.c,R.items.map(id=>(+id.slice(1)).toString(36)).join(".")],x=ro(R);if(x)a.push(x);return a})};')
rep('return{style:o.s||"ng",title:o.t||"",forN:o.f||"",fromN:o.m||"",rooms:(o.r||[]).map(([n,c,s])=>({name:n||"",c:+c||0,items:String(s).split(".").map(x=>"Q"+parseInt(x,36)).filter(id=>BY[id])})).filter(R=>R.items.length)}}',
 'const q=x=>"Q"+parseInt(x,36),HD={c:"classic",s:"salon",g:"grid",m:"centre",y:"symmetric",k:"cluster"};\n return{style:o.s||"ng",hang:HD[o.h]||"classic",title:o.t||"",forN:o.f||"",fromN:o.m||"",rooms:(o.r||[]).map(([n,c,s,x])=>{const R={name:n||"",c:typeof c==="string"&&/^#[0-9a-f]{6}$/i.test(c)?c:+c||0,items:String(s).split(".").map(q).filter(id=>BY[id])};\n  if(x){if(x.h)R.hang=HD[x.h]||"classic";if(x.w)R.wd=+x.w;if(x.t)R.ht=+x.t;if(x.fr)R.fr=String(x.fr);if(x.mt)R.mt=true;if(x.lt)R.lt=String(x.lt);if(x.gr)R.gr=+x.gr;if(x.u)R.uni=true;if(x.l!==undefined)R.lab=!!x.l;if(x.n)R.len=+x.n;if(x.i===0)R.intro=false;else if(typeof x.i==="string")R.intro=x.i;\n   if(x.p){R.pos={};for(const e of String(x.p).split(",")){const [id,w,u,y]=e.split(":");if(BY[q(id)]&&"LRE".includes(w))R.pos[q(id)]=[w,+u/100,+y/100]}}}\n  return R}).filter(R=>R.items.length)}}')
rep('try{NOTES=await (await fetch("notes.json")).json()}catch(e){NOTES={}}', 'try{NOTES=await (await fetch("notes.json")).json()}catch(e){NOTES={}}\n try{INTROS=await (await fetch("intros.json")).json()}catch(e){}')
rep('for(const r of LIB){BY[r.id]=r;', 'for(const r of LIB){BY[r.id]=r;if(r.a&&!BY_ARTIST[r.a])BY_ARTIST[r.a]={ab:r.ab,ad:r.ad};')
rep('let INTROS={artists:{},movements:{},periods:{},alias:{}};', 'let INTROS={artists:{},movements:{},periods:{},alias:{}};const BY_ARTIST={};')
# walk-through: change the room you are standing in
rep('<button id="wSpots" class="btn panel" aria-pressed="true">', '<button id="wHang" class="btn panel" hidden aria-haspopup="true"></button><button id="wLab" class="btn panel" hidden></button><button id="wSpots" class="btn panel" aria-pressed="true">')
rep('function openWalk(gal,visitor){\n const rooms=gal.rooms.filter(R=>R.items.length);if(!rooms.length)return;',
 'let WG=null,WR=null,WV=false;\nwindow.onRoomChange=k=>{const R=WR&&WR[k];if(!R)return;const hg=roomHang(R,WG),lab=roomLabels(R,WG);$("wHang").hidden=$("wLab").hidden=false;$("wHang").textContent="▦ "+HANG_NAME[hg]+" ▾";$("wHang").title="Rehang this room";$("wLab").textContent=lab?"Labels off":"Labels on";\n $("wHangM").innerHTML=HANG_LIST.map(([v,t,d])=>`<button data-wh="${v}" aria-pressed="${hg===v}"><b>${t}</b><span>${d}</span></button>`).join("")};\nfunction rehang(fn){if(!W3||!WR)return;const k=W3.room(),R=WR[k];if(!R)return;fn(R);if(!WV)save();W3.build(WR,WG,true);onRoomChange(k)}\n$("wHang").onclick=e=>{e.stopPropagation();$("wHangM").classList.toggle("show")};\n$("wHangM").onclick=e=>{const b=e.target.closest("[data-wh]");if(!b)return;$("wHangM").classList.remove("show");rehang(R=>{R.hang=b.dataset.wh;delete R.pos;delete R.lab})};\ndocument.addEventListener("pointerdown",e=>{if(!e.target.closest("#wHangM")&&!e.target.closest("#wHang"))$("wHangM").classList.remove("show")});\nconst EYES=[["stand","👁 Standing"],["raise","👁 On a stepladder"],["float","👁 Floating"]];let EYE_M=(()=>{try{return localStorage.getItem("gm-eye")||"stand"}catch(e){return"stand"}})();\nfunction setEye(m){EYE_M=m;try{localStorage.setItem("gm-eye",m)}catch(e){}const i=EYES.findIndex(x=>x[0]===m);$("wEye").textContent=EYES[i][1];$("wEye").title=m==="float"?"You rise to each painting so you see it straight on":m==="raise"?"Your eye is higher, as if on a stepladder":"Normal standing eye height";if(W3)W3.eye(m)}\n$("wEye").onclick=()=>{const i=EYES.findIndex(x=>x[0]===EYE_M);setEye(EYES[(i+1)%EYES.length][0]);toast($("wEye").title)};\n$("wLab").onclick=()=>rehang(R=>{R.lab=!roomLabels(R,WG)});\nfunction openWalk(gal,visitor){\n const rooms=gal.rooms.filter(R=>R.items.length);if(!rooms.length)return;WG=gal;WR=rooms;WV=visitor;$("wHang").hidden=$("wLab").hidden=true;')
rep('$("wExit").onclick=()=>{$("walk").classList.remove("show");', '$("wExit").onclick=()=>{$("walk").classList.remove("show");renderPlan();')
CSS='''.fnote{font-size:12px;color:var(--mute)}
.rset{display:flex;gap:8px;flex-wrap:wrap}
.rset select{flex:1;min-width:170px;min-height:40px;border-radius:8px;border:1px solid var(--line);background:var(--bg2);padding:0 8px;font-size:14px;color:var(--ink)}
.rset .sm{min-height:40px;padding:0 12px;border-radius:8px;border:1px solid var(--line);background:none;font-size:14px}
.rset .sm:hover:not(:disabled){border-color:var(--gilt)}.rset .sm:disabled{opacity:.45}
#arr .box{width:min(1100px,100%);max-height:calc(100vh - 32px);overflow:auto;gap:14px}
.arrhead{display:flex;align-items:center;gap:12px}.arrhead h2{flex:1}
.arrctl{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;font-size:14px}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:999px;overflow:hidden;justify-self:start}
.seg button{min-height:40px;padding:0 14px;border:0;background:none;font-size:14px;color:var(--mute)}
.seg button[aria-pressed=true]{background:var(--gilt);color:#1a140a;font-weight:600}
#arrLenBox,.stepper{display:inline-flex;align-items:center;gap:6px}#arrLenBox button,.stepper button{width:36px;height:36px;border-radius:8px;border:1px solid var(--line);background:none;font-size:18px}#arrLenBox b,.stepper b{min-width:52px;text-align:center}
.arrsec{display:grid;gap:10px;border-top:1px solid var(--line);padding-top:12px}.arrsec h3{font-size:16px}
.hangs{display:flex;flex-wrap:wrap;gap:6px}.hangs button{min-height:38px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:none;font-size:14px;color:var(--mute)}.hangs button[aria-pressed=true]{background:var(--gilt);color:#1a140a;border-color:var(--gilt);font-weight:600}
.arrctl select{min-height:38px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);padding:0 8px;font-size:14px;margin-left:6px}
.lblx{font-size:14px}.cpick{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:0 10px;border:1px dashed var(--line);border-radius:999px;font-size:13px;color:var(--mute);cursor:pointer}.cpick input{width:26px;height:26px;border:0;padding:0;background:none}
.pz .mnt{width:100%;height:100%;background:#f2eee4;box-sizing:border-box}.pz.fr-black{background:#1a1816}.pz.fr-white{background:#f3f1ec}.pz.fr-wood{background:linear-gradient(135deg,#6b4a2e,#3e2716)}
.arrctl label{display:inline-flex;gap:8px;align-items:center;min-height:40px}
.arrctl input[type=checkbox]{width:20px;height:20px;accent-color:var(--gilt)}
#arrState,#arrBad{font-size:13px;color:var(--mute);margin:0}#arrBad{color:#e8a07a}
#arrWalls{display:grid;gap:14px}
.wl .wt{font-size:13px;color:var(--ink);margin-bottom:4px}.wl .wt small{color:var(--mute);font-size:12px}
.wv{position:relative;background:#3a2f25;border-bottom:6px solid #6b5a44;box-shadow:inset 0 -30px 40px rgba(0,0,0,.18);border-radius:2px;touch-action:none}
.wv .dado{position:absolute;left:0;right:0;bottom:0;background:#4a2e1a;border-top:3px solid #2e1b10}
.wv .door{position:absolute;bottom:0;background:#0e0b08;border:1px solid #5a4a36;border-bottom:0;display:grid;place-items:center}
.wv .door span,.wv .ibox span{font-size:10px;color:var(--mute);text-align:center;padding:2px;line-height:1.2}
.wv .ibox{position:absolute;background:#e9e3d6;opacity:.75;border-radius:1px;display:grid;place-items:center}.wv .ibox span{color:#3b3125}
.pz{position:absolute;background:linear-gradient(135deg,#e6c27a,#9c7330 55%,#d9b466);box-shadow:0 2px 5px rgba(0,0,0,.5);cursor:grab;touch-action:none;user-select:none}
.pz img{width:100%;height:100%;object-fit:fill;display:block;pointer-events:none}
.pz .lbl{position:absolute;background:#efe9dd;opacity:.85;pointer-events:none}
.pz.drag{cursor:grabbing;z-index:5;box-shadow:0 10px 24px rgba(0,0,0,.6);opacity:.92}
.pz.bad{outline:2px solid #e8705a;outline-offset:1px}
.pz:focus-visible{outline:2px solid var(--gilt)}
.arrintro{display:grid;gap:8px;border-top:1px solid var(--line);padding-top:12px}
.arrintro h3{font-size:16px}
#arrIntroAuto{font-size:14px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:12px}#arrIntroAuto p{margin:6px 0}#arrIntroAuto small{color:var(--mute)}
#arrIntroOwn{min-height:130px;border-radius:10px;border:1px solid var(--line);background:var(--bg);padding:10px;font:inherit;font-size:15px;color:var(--ink);resize:vertical}
'''
rep('.stys button[aria-pressed=true]{', CSS+'.stys button[aria-pressed=true]{')
MODAL='''<div class="modal" id="arr" role="dialog" aria-modal="true" aria-labelledby="arrTitle">
 <div class="box">
  <div class="arrhead"><h2 id="arrTitle">Arrange room</h2><button class="btn main" id="arrX">Done</button></div>
  <div class="arrsec"><h3>Hanging</h3><div class="hangs" id="arrHang" role="group" aria-label="How this room is hung"></div><p class="fnote" id="arrHangD"></p>
   <div class="arrctl"><span id="arrGrid" hidden><label>Rows <select id="arrRows"><option value="">Automatic</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option></select></label> <label><input type="checkbox" id="arrUni"> Same-size frames and mounts</label></span>
   <label><input type="checkbox" id="arrLab"> Wall labels</label><button class="btn" id="arrReset">Undo my arranging</button></div></div>
  <div class="arrsec"><h3>Room design</h3>
   <div class="arrctl"><span class="lblx">Wall colour</span><div class="sw" id="arrCols" role="group" aria-label="Wall colour"></div></div>
   <div class="arrctl"><span id="arrLenBox">Length <button data-len="-1" aria-label="Shorter">−</button><b id="arrLen"></b><button data-len="1" aria-label="Longer">+</button></span>
    <span id="arrWidBox" class="stepper">Width <button data-wd="-1" aria-label="Narrower">−</button><b id="arrWid"></b><button data-wd="1" aria-label="Wider">+</button></span>
    <span id="arrHtBox" class="stepper">Ceiling <button data-ht="-0.5" aria-label="Lower ceiling">−</button><b id="arrHt"></b><button data-ht="0.5" aria-label="Higher ceiling">+</button></span></div>
   <div class="arrctl"><label>Frames <select id="arrFr"></select></label><label><input type="checkbox" id="arrMt"> White card mounts</label><label>Lighting <select id="arrLt"><option value="spot">Spotlight on each painting</option><option value="even">Even gallery light</option></select></label></div></div>
  <p id="arrState"></p>
  <p class="fnote">Drag a painting to move it, even onto another wall. Arrow keys nudge a selected painting by 10 cm. Each wall is shown flat, as you would see it standing in the middle of the room.</p>
  <div id="arrWalls"></div>
  <p id="arrBad" hidden>Some paintings overlap each other, the door or the introduction panel (outlined in red). That's allowed, but it may not look right.</p>
  <div class="arrintro"><h3>Room introduction</h3><div class="seg" id="arrIntroMode" role="group" aria-label="Room introduction"><button data-im="auto">Automatic</button><button data-im="own">Write my own</button><button data-im="none">None</button></div>
   <div id="arrIntroAuto"></div><textarea id="arrIntroOwn" maxlength="900" placeholder="Write a short introduction for this room. It appears on a panel by the entrance."></textarea></div>
 </div>
</div>
'''
rep('<div class="modal" id="shareM"', MODAL+'<div class="modal" id="shareM"')
# arranging inside the walk-through
rep('<button id="wHang" class="btn panel" hidden aria-haspopup="true"></button>','<button id="wEye" class="btn panel">👁 Standing</button><button id="wArr" class="btn panel" hidden aria-pressed="false">✥ Arrange</button><button id="wHang" class="btn panel" hidden aria-haspopup="true"></button>')
rep('$("wHang").hidden=$("wLab").hidden=false;','$("wHang").hidden=$("wLab").hidden=$("wArr").hidden=false;')
rep('WG=gal;WR=rooms;WV=visitor;$("wHang").hidden=$("wLab").hidden=true;','WG=gal;WR=rooms;WV=visitor;$("wHang").hidden=$("wLab").hidden=$("wArr").hidden=true;setArrMode(false);')
rep('$("wLab").onclick=','''function setArrMode(v){$("wArr").setAttribute("aria-pressed",v);$("wArr").textContent=v?"✓ Done arranging":"✥ Arrange";$("walk").classList.toggle("arranging",v);if(W3)W3.arrange(v);if(v)toast(matchMedia("(pointer:coarse)").matches?"Drag a painting to move it, even onto another wall. Drag the wall to look around.":"Drag a painting to move it along the wall, up or down, or onto another wall of this room.")}
$("wArr").onclick=()=>setArrMode($("wArr").getAttribute("aria-pressed")!=="true");
window.onArranged=k=>{if(!WV)save()};
$("wLab").onclick=''')
rep('$("wExit").onclick=()=>{$("walk").classList.remove("show");','$("wExit").onclick=()=>{setArrMode(false);$("walk").classList.remove("show");')
rep('#wZoom.show{opacity:1;','#walk.arranging #wArr{background:var(--gilt);color:#1a140a;border-color:var(--gilt)}\n#walk.arranging #cv.hot{cursor:grab}#walk.arranging #cv.drag{cursor:grabbing}\n#wZoom.show{opacity:1;')

rep('<div id="wZoom" class="panel">','<div id="wHangM" class="panel" role="menu"></div>\n <div id="wZoom" class="panel">')
rep('#walk.arranging #wArr{','#wHangM{position:absolute;right:14px;top:70px;z-index:4;width:min(360px,calc(100% - 28px));padding:6px;display:none;max-height:calc(100% - 160px);overflow:auto}#wHangM.show{display:grid;gap:4px}\n#wHangM button{text-align:left;border:0;background:none;border-radius:8px;padding:9px 12px;display:grid;gap:2px;color:inherit}#wHangM button:hover{background:rgba(212,171,85,.15)}#wHangM button[aria-pressed=true]{background:rgba(212,171,85,.25)}#wHangM b{font-size:14px;font-weight:600}#wHangM span{font-size:12px;color:var(--mute)}\n#walk.arranging #wArr{')
rep('if(!W3)W3=engine();setSpots(SPOTS);W3.build(rooms,gal);','if(!W3)W3=engine();setSpots(SPOTS);W3.build(rooms,gal);setEye(EYE_M);')
# phones: tuck the walk-through options behind one button
for idv in ['wEye','wArr','wHang','wLab','wSpots']:
    s=s.replace(f'<button id="{idv}" class="btn panel"',f'<button id="{idv}" class="btn panel opt"',1)
rep('<div id="wTop">','<div id="wTop"><button id="wOpts" class="btn panel" aria-expanded="false">☰ Options</button>')
rep('#wHangM{','#wOpts{display:none}#wTop .opt[hidden]{display:none!important}\n@media(max-width:700px){#wOpts{display:inline-flex;align-items:center}#wTop .opt{display:none}#wTop.open .opt{display:inline-flex;align-items:center}#wTop.open{flex-direction:column;align-items:flex-end}}\n#wHangM{')
rep('$("wArr").onclick=','$("wOpts").onclick=()=>{const t=$("wTop"),o=!t.classList.contains("open");t.classList.toggle("open",o);$("wOpts").setAttribute("aria-expanded",o);$("wOpts").textContent=o?"✕ Close options":"☰ Options"};\n$("wArr").onclick=')

# botanical prints
rep('"Impressionist era and after","In my gallery"];','"Impressionist era and after","Modern art to 1930","Botanical prints","In my gallery"];')
rep('"Romantic era","Impressionist era and after"],PN=["late Middle Ages","Renaissance","Baroque","eighteenth century","Romantic era","Impressionist era"];','"Romantic era","Impressionist era and after","Modern art to 1930","Botanical prints"],PN=["late Middle Ages","Renaissance","Baroque","eighteenth century","Romantic era","Impressionist era","early 20th century","botanical prints"];')
rep('hang:G.hang||"classic",forN:G.forN,fromN:G.fromN,rooms:s.rooms.map(R=>({name:R.name,c:R.c,items:R.items.filter(id=>BY[id])}))};','hang:s.hang||G.hang||"classic",forN:G.forN,fromN:G.fromN,rooms:s.rooms.map(R=>Object.assign({},R,{items:R.items.filter(id=>BY[id])}))};')
rep('l.push(`<a href="https://www.wikidata.org/wiki/${esc(r.id)}" target="_blank" rel="noopener">Wikidata</a>`);','if(/^Q\\d+$/.test(r.id))l.push(`<a href="https://www.wikidata.org/wiki/${esc(r.id)}" target="_blank" rel="noopener">Wikidata</a>`);')
rep('placeholder="Search 400 paintings: artist, title, subject…"','placeholder="Search 659 paintings and prints: artist, title, subject…"')

# images stored in packed JSON files (ip/*.json) for items whose record has "ip"
rep('const fullURL=r=>','const IPK={},IMU={};function imgURL(id){const r=BY[id];if(!r||!r.ip)return Promise.resolve("img/"+id+".jpg");if(IMU[id])return IMU[id];IMU[id]=(IPK[r.ip]||(IPK[r.ip]=fetch(r.ip).then(x=>x.json()))).then(pk=>{const b=pk[id];if(!b)return"";const bin=atob(b),a=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)a[i]=bin.charCodeAt(i);return URL.createObjectURL(new Blob([a],{type:"image/jpeg"}))}).catch(()=>"");return IMU[id]}\nconst fullURL=r=>')
rep('big.src="img/"+id+".jpg";','imgURL(id).then(u=>{if(u)big.src=u});')
exec(open('patch_home.py').read())
exec(open('patch_walk.py').read())
rep('const BASE_URL="https://claude.ai/artifact/HnuABCm3CprAYg5c5ZD8W7";','const BASE_URL="https://chrissowton.github.io/public-domain-gallery/";')
# share links: encode botanical (B…) ids as well as Wikidata (Q…) ids
s=s.replace('${(+id.slice(1)).toString(36)}:${w}','${enc36(id)}:${w}',1)
rep('R.items.map(id=>(+id.slice(1)).toString(36)).join(".")','R.items.map(enc36).join(".")')
rep('const q=x=>"Q"+parseInt(x,36),HD=','const q=x=>x[0]==="B"?"B"+parseInt(x.slice(1),36):"Q"+parseInt(x,36),HD=')
rep('async function unpack(h){','const enc36=id=>(id[0]==="B"?"B":"")+(+id.slice(1)).toString(36);\nasync function unpack(h){')
exec(open('patch_sculpt.py').read())
exec(open('patch_feedback.py').read())
exec(open('patch_home2.py').read())
