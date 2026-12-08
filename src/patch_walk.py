# Walk-through: eye height control replaces standing / stepladder / floating
i=s.index('const EYES=');j=s.index('\n',s.index('$("wEye").onclick=',i))
s=s[:i]+'''let EYE_M=1.6;function setEye(){if(W3)W3.eye()}
window.onEyeChange=v=>{const e=$("wHtV");if(e)e.textContent=v.toFixed(1)+" m"};
$("wHtUp").onclick=()=>{if(W3)W3.eyeBy(.3)};$("wHtDn").onclick=()=>{if(W3)W3.eyeBy(-.3)};'''+s[j:]
rep('<div id="wZoom" class="panel">','<div id="wHt" class="panel" role="group" aria-label="Eye height"><button id="wHtUp" aria-label="Raise your view" title="Raise your view (↑)">▲</button><span id="wHtV">1.6 m</span><button id="wHtDn" aria-label="Lower your view" title="Lower your view (↓)">▼</button></div>\n <div id="wZoom" class="panel">')
rep('#wZoomG{display:flex;','#wHt{position:absolute;left:14px;bottom:20px;z-index:6;display:flex;flex-direction:row-reverse;align-items:center;padding:2px;gap:2px}@media(max-width:700px){#wHt{bottom:86px}}#wHt button{width:44px;height:44px;border:0;background:transparent;color:inherit;font-size:16px;border-radius:8px}#wHt button:hover{background:rgba(212,171,85,.15)}#wHt span{font-size:12px;opacity:.85;padding:0 2px;min-width:44px;text-align:center}#walk.arranging #wHt{display:none}\n#wZoomG{display:flex;')
s=s.replace('<button id="wEye" class="btn panel opt">','<button id="wEye" class="btn panel opt" hidden>',1)
rep('· pinch to zoom · tap a wall sign for details · ‹ › for the tour"','· pinch to zoom · ▲▼ or the ↑ ↓ keys raise or lower your view · ‹ › for the tour"')
