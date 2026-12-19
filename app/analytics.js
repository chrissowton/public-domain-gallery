/* Privacy-friendly, cookie-free visitor statistics. Settings: analytics-config.js. Does nothing while they are blank.
   Provides window.gmTrack(name, props) for a few simple events; safe to call whether or not analytics is on. */
(function () {
  "use strict";
  var C = window.GM_ANALYTICS || {}, P = String(C.provider || "").toLowerCase(), ID = String(C.id || "").trim(), SRC = String(C.src || "").trim();
  var on = false;
  function dnt() { try { return navigator.doNotTrack === "1" || window.doNotTrack === "1"; } catch (e) { return false; } }
  /* Events never carry gallery names, link names, emails or any text the visitor typed: only a fixed event name and, at most, a short label. */
  window.gmTrack = function (name, props) {
    try {
      if (!on) return;
      if (P === "plausible" && window.plausible) window.plausible(name, props ? { props: props } : undefined);
      else if (P === "umami" && window.umami && window.umami.track) window.umami.track(name, props);
    } catch (e) {}
  };
  try {
    if (!P || !ID || dnt()) return;
    var s = document.createElement("script"); s.defer = true;
    if (P === "plausible") {
      s.src = SRC || "https://plausible.io/js/script.js"; s.setAttribute("data-domain", ID);
      window.plausible = window.plausible || function () { (window.plausible.q = window.plausible.q || []).push(arguments); };
    } else if (P === "umami") {
      s.src = SRC || "https://cloud.umami.is/script.js"; s.setAttribute("data-website-id", ID);
    } else if (P === "cloudflare") {
      s.src = SRC || "https://static.cloudflareinsights.com/beacon.min.js"; s.setAttribute("data-cf-beacon", JSON.stringify({ token: ID }));
    } else return;
    s.onerror = function () { on = false; };
    document.head.appendChild(s); on = true;
    /* The designer fires gm-share after its Share button builds the link. */
    window.addEventListener("gm-share", function () { window.gmTrack("Share click"); });
  } catch (e) {}
})();
