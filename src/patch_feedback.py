# Gallery feedback (Dec 2026): magnifier, summary pop-up, closer views, doorways
rep('<div id="wZoomG" class="panel" role="group" aria-label="Zoom">','<button id="wMag" class="btn panel" aria-pressed="false" title="Magnifying glass: move it over a painting to look closely. Scroll to change the strength.">🔍 Magnify</button><div id="wZoomG" class="panel" role="group" aria-label="Zoom">')
rep('<aside id="wCard" class="panel" aria-live="polite">','<div id="wMagHint" class="panel">Move the magnifying glass over a painting. Scroll (or use + −) to change the strength. Press 🔍 again or Esc to stop.</div>\n <aside id="wCard" class="panel" aria-live="polite">')
rep('#wHt{position:absolute;','''#wLoupe{position:fixed;z-index:30;width:250px;height:250px;border-radius:50%;overflow:hidden;pointer-events:none;border:3px solid #d4ab55;box-shadow:0 10px 34px rgba(0,0,0,.6),inset 0 0 0 2px rgba(0,0,0,.35);background:#1a1612;display:none}
#wLoupe.show{display:block}#wLoupe img{position:absolute;max-width:none;user-select:none}
@media(max-width:700px){#wLoupe{width:190px;height:190px}}
#cv.mag{cursor:none}#cv.mag.hot{cursor:none}
#wMag.on{background:#d4ab55;color:#1a140c}
#wMagHint{position:absolute;left:50%;top:70px;transform:translate(-50%,-10px);opacity:0;pointer-events:none;transition:opacity .3s,transform .3s;padding:10px 16px;font-size:14px;max-width:min(520px,90vw);text-align:center;z-index:7}
#wMagHint.show{opacity:1;transform:translate(-50%,0)}
#wCard .about.sum p{font-size:15.5px;line-height:1.55;margin:10px 0 4px}
#wCard h3 .dt{font-weight:400;opacity:.75;font-size:.8em}
#wCard .sumb{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}#wCard .sumb .lcgo{margin:0}
#wHt{position:absolute;''')
# the details links: full-size view opens inside the gallery, not a new window
rep('if(r.f)l.unshift(`<a href="${fullURL(r)}" target="_blank" rel="noopener">${r.k==="s"?"Original 3D scan ↗":"Full-size image ↗"}</a>`);','if(r.f&&r.k==="s")l.unshift(`<a href="${fullURL(r)}" target="_blank" rel="noopener">Original 3D scan ↗</a>`);')
rep('''function openLC(id,spot){const r=BY[id];if(!r)return;LC.id=id;LC.hi=false;const fl=$("lcFull");if(r.f){fl.href=fullURL(r);fl.hidden=false}else fl.hidden=true;''','''function openLC(id,spot){const r=BY[id];if(!r)return;LC.id=id;LC.hi=false;const fl=$("lcFull");if(r.f){fl.href="#";fl.removeAttribute("target");fl.textContent="Full resolution";fl.title="Load the sharpest version and zoom in";fl.onclick=e=>{e.preventDefault();let n=0;while(LC.k<2.4&&n++<6)$("lcIn").click();LC.hi=false;lcHi()};fl.hidden=false}else fl.hidden=true;''')
rep('if(!W3)W3=engine();setSpots(SPOTS);','if(!W3){W3=engine();window.__W3=W3}setSpots(SPOTS);')
rep('#wHt{position:absolute;','@media(max-width:700px){#walk:has(#wCard.show) #wHt{display:none}}\n#wHt{position:absolute;')
