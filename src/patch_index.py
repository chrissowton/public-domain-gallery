import re,json
p='site/index.html'; s=open('site_index_backup.html').read()
def rep(a,b,cnt=1):
    global s; assert s.count(a)==cnt,(a[:80],s.count(a)); s=s.replace(a,b)
# 1) engine
L=s.split('\n'); i=L.index('function engine(){'); j=i
while L[j]!='}': j+=1
s='\n'.join(L[:i])+'\n'+open('engine3.js').read().rstrip('\n')+'\n'+'\n'.join(L[j+1:])
# 2) tooltip placement that keeps clear of the painting
rep('''function showTip(r,x,y){tip.innerHTML=detailsHTML(r,false);tip.classList.add("show");const w=tip.offsetWidth,h=tip.offsetHeight;let L=x+18,T=y+18;if(L+w>innerWidth-10)L=x-w-18;if(L<10)L=10;if(T+h>innerHeight-10)T=Math.max(10,innerHeight-h-10);tip.style.left=L+"px";tip.style.top=T+"px"}''',
'''function placeTip(x,y,av,an){const w=tip.offsetWidth,h=tip.offsetHeight,W=innerWidth,H=innerHeight,m=10,c=[];
 if(an){const ax=an.left>(av?(av.left+av.right)/2:0);c.push(ax?[an.right+14,an.top-12]:[an.left-w-14,an.top-12],[an.left-(ax?0:w-(an.right-an.left)),an.bottom+12],[an.left-(ax?0:w-(an.right-an.left)),an.top-h-12],ax?[an.left-w-14,an.top]:[an.right+14,an.top])}
 else c.push([x+18,y+18],[x+18,y-h-18],[x-w-18,y+18],[x-w-18,y-h-18]);
 if(av)c.push([av.right+14,y-h/2],[av.left-w-14,y-h/2],[x-w/2,av.bottom+12],[x-w/2,av.top-h-12]);
 const ovl=(L,T,b)=>b?Math.max(0,Math.min(L+w,b.right)-Math.max(L,b.left))*Math.max(0,Math.min(T+h,b.bottom)-Math.max(T,b.top)):0;
 let best=null,bs=1e18;c.forEach(([L,T],k)=>{L=Math.max(m,Math.min(W-w-m,L));T=Math.max(m,Math.min(H-h-m,T));const sc=ovl(L,T,av)*10+ovl(L,T,an)*10+k;if(sc<bs){bs=sc;best=[L,T]}});
 tip.style.left=best[0]+"px";tip.style.top=best[1]+"px"}
function showTip(r,x,y,av,an){tip.innerHTML=detailsHTML(r,false);tip.classList.add("show");placeTip(x,y,av,an)}''')
rep('''function showSpotTip(r,sp,x,y){tip.innerHTML=`<h3>${esc(sp.t)}</h3><div class="about"><p>${esc(sp.d)}</p></div><div class="hasd">${esc(r.t)} · click to look closer</div>`;tip.classList.add("show");const w=tip.offsetWidth,h=tip.offsetHeight;let L=x+18,T=y+18;if(L+w>innerWidth-10)L=x-w-18;if(L<10)L=10;if(T+h>innerHeight-10)T=Math.max(10,innerHeight-h-10);tip.style.left=L+"px";tip.style.top=T+"px"}''',
'''function showSpotTip(r,sp,x,y,av){tip.innerHTML=`<h3>${esc(sp.t)}</h3><div class="about"><p>${esc(sp.d)}</p></div><div class="hasd">${esc(r.t)} · click to look closer</div>`;tip.classList.add("show");placeTip(x,y,av&&{left:x-60,right:x+60,top:y-60,bottom:y+60})}''')
# 3) details: full-resolution link
rep('''l.push(`<a href="https://www.wikidata.org/wiki/${esc(r.id)}" target="_blank" rel="noopener">Wikidata</a>`);''',
'''l.push(`<a href="https://www.wikidata.org/wiki/${esc(r.id)}" target="_blank" rel="noopener">Wikidata</a>`);if(r.f)l.unshift(`<a href="${fullURL(r)}" target="_blank" rel="noopener">Full-size image ↗</a>`);''')
rep('''else if(full)h+=`<button class="lcgo" data-lcgo="${esc(r.id)}">Look closer</button>`;''','''else if(full)h+=`<button class="lcgo" data-lcgo="${esc(r.id)}">🔍 Zoom in close</button>`;''')
rep('''// ---------- details block ----------''','''// ---------- details block ----------
const fullURL=r=>"https://commons.wikimedia.org/wiki/File:"+encodeURIComponent(r.f.replace(/ /g,"_"));
const hiURL=r=>"https://commons.wikimedia.org/wiki/Special:FilePath/"+encodeURIComponent(r.f.replace(/ /g,"_"))+"?width=3840";''')
# 4) look closer: deeper zoom, hi-res where the host allows, open full size
rep('''const lcZoom=(f,cx,cy)=>{const k2=Math.max(1,Math.min(8,LC.k*f));''','''const lcZoom=(f,cx,cy)=>{const k2=Math.max(1,Math.min(16,LC.k*f));''')
rep('''function lcApply(anim){const w=$("lcWrap");''','''function lcHi(){const r=BY[LC.id];if(LC.hi||!r||!r.f||LC.k<2.2)return;LC.hi=true;const id=LC.id,im=new Image();im.referrerPolicy="no-referrer";im.onload=()=>{if(LC.id===id&&im.naturalWidth>1900)$("lcImg").src=im.src};im.onerror=()=>{};try{im.src=hiURL(r)}catch(e){}}
function lcApply(anim){lcHi();const w=$("lcWrap");''')
rep('''function openLC(id,spot){const r=BY[id];if(!r)return;LC.id=id;''','''function openLC(id,spot){const r=BY[id];if(!r)return;LC.id=id;LC.hi=false;const fl=$("lcFull");if(r.f){fl.href=fullURL(r);fl.hidden=false}else fl.hidden=true;''')
rep('''<button id="lcSpots" aria-pressed="true" style="font-size:14px;padding:0 12px">✦ Markers on</button></div></div>''','''<button id="lcSpots" aria-pressed="true" style="font-size:14px;padding:0 12px">✦ Markers on</button><a id="lcFull" target="_blank" rel="noopener" title="Opens the original, full-resolution file on Wikimedia Commons">Full size ↗</a></div></div>''')
rep('''#lcTools button,#lcX{''','''#lcFull{display:inline-flex;align-items:center;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid var(--line);background:rgba(20,17,13,.85);font-size:14px;color:inherit;text-decoration:none}#lcFull[hidden]{display:none}
#lcTools button,#lcX{''')
rep('''<p class="lcnone">Close-up notes for this painting are coming. You can still zoom in with the mouse wheel, by pinching, or with the + button.</p>''','''<p class="lcnone">Zoom in with the mouse wheel, by pinching, or with the + button, and drag to move around. For the finest detail, “Full size ↗” opens the original photograph, often many thousands of pixels across.</p>''')
# 5) walk overlay: card on either side, zoom, photographic finish
rep('''#wCard.show{transform:translate(0,-50%)}''','''#wCard.show{transform:translate(0,-50%)}
#wCard.left{right:auto;left:14px;transform:translate(calc(-100% - 40px),-50%)}#wCard.left.show{transform:translate(0,-50%)}
#wFx{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 75% 70% at 50% 48%,rgba(0,0,0,0) 55%,rgba(8,5,2,.38) 100%)}
#wFx::after{content:"";position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='160' height='160' filter='url(%23n)'/></svg>")}
#wZoomG{display:flex;gap:0;overflow:hidden;padding:0}
#wZoomG button{min-height:44px;min-width:44px;border:0;background:transparent;font-size:20px;color:inherit}
#wZoomG button:hover{background:rgba(212,171,85,.15)}
#wZoom{position:absolute;left:50%;top:16px;transform:translate(-50%,-8px);padding:6px 6px 6px 14px;display:flex;align-items:center;gap:10px;font-size:14px;opacity:0;pointer-events:none;transition:.2s}
@media(max-width:700px){#wZoomG{display:none}}
#wZoom.show{opacity:1;transform:translate(-50%,0);pointer-events:auto}
#wZoom button{min-height:36px;padding:0 12px;border-radius:8px;border:1px solid var(--line);background:none;color:inherit}''')
rep('''<canvas id="cv"></canvas>''','''<canvas id="cv"></canvas>
 <div id="wFx"></div>
 <div id="wZoom" class="panel"><span>Zoom <b id="wZoomV">×1</b></span><button id="wZoomR">Reset</button></div>''')
rep('''<div id="wTop"><button id="wSpots"''','''<div id="wTop"><div id="wZoomG" class="panel" role="group" aria-label="Zoom"><button id="wZOut" aria-label="Zoom out" title="Zoom out (−)">−</button><button id="wZIn" aria-label="Zoom in" title="Zoom in (+)">+</button></div><button id="wSpots"''')
rep('''click a painting to step up to it · hover the ✦ markers and wall signs for details · arrow keys or WASD to stroll · ‹ › for the tour''','''click a painting to step up to it, double-click it to study it close up · + and − (or pinch) to zoom · hover the ✦ markers and wall signs for details · arrow keys or WASD to stroll · ‹ › for the tour''')
rep('''$("walk").classList.add("show");$("wIntro").classList.remove("gone");''','''$("walk").classList.add("show");$("wIntro").classList.remove("gone");$("wZIn").onclick=()=>W3&&W3.zoom(1.5);$("wZOut").onclick=()=>W3&&W3.zoom(1/1.5);$("wZoomR").onclick=()=>W3&&W3.zoom(-1);''')
rep('''$("wHint").textContent="Drag to look around · tap the floor to walk · tap a painting to step up to it · tap a wall sign for details · ‹ › for the tour"''','''$("wHint").textContent="Drag to look around · tap the floor to walk · tap a painting to step up to it, double-tap to study it close up · pinch to zoom · tap a wall sign for details · ‹ › for the tour"''')
# 6) museum names off the style descriptions
rep('''Damask walls, gilded frames, a skylit cove ceiling. Inspired by the National Gallery, London.''','''Damask walls, gilded frames and a skylit cove ceiling, like a great 19th-century picture gallery.''')
rep('''Marble columns, arched doorways, a vaulted skylight. Inspired by the Louvre's Grande Galerie.''','''Marble columns, arched doorways and a long vaulted skylight, like a palace gallery.''')
rep('''Wood panelling, rugs and a chandelier. Inspired by the Frick Collection, New York.''','''Wood panelling, rugs and a chandelier, like a private collector's house.''')
rep('''White walls, polished concrete, track lighting. Inspired by contemporary museums.''','''White walls, polished concrete and track lighting.''')
exec(open('patch_extra.py').read())
open(p,'w').write(s)
print('ok')
