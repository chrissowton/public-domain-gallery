/* Visitor statistics. Off while "provider" is empty: no script is loaded and nothing is sent anywhere.
   Pick ONE provider and fill in "id" (see docs/analytics-setup.md for the exact steps):
     provider: "plausible"   id: the site name you added in Plausible, e.g. "makeyourown.gallery"
     provider: "umami"       id: the Website ID from Umami (a long code of letters, numbers and dashes)
     provider: "cloudflare"  id: the Web Analytics token from Cloudflare (page views only, no events)
   Optional "src": the script address, only for a self-hosted Plausible or Umami (leave "" for the hosted services).
   All three are cookie-free and collect no personal data, so no cookie banner is needed (the privacy notice says so). */
window.GM_ANALYTICS = { provider: "cloudflare", id: "7c9b25c3635e46eaa7beaf5748836cce", src: "" };
