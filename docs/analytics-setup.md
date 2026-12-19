# Visitor statistics and link previews: setup

## 1. Visitor statistics (about 10 minutes)

The site counts visits with a cookie-free analytics service, so no cookie banner is needed. It is **off until you fill in `app/analytics-config.js`**; while the settings are blank nothing is loaded and nothing is sent, and no page breaks. The privacy notice already describes Plausible, so Plausible is the easiest choice. If you pick another service, change the "Visitor statistics" and "Who processes it" paragraphs in `app/privacy.html` to match.

### Plausible (recommended: simple, cookie-free, custom events included; paid after a 30-day trial)
1. Sign up at plausible.io and choose **Add a website**. Enter the domain `makeyourown.gallery`.
2. Open `app/analytics-config.js` and set: `window.GM_ANALYTICS = { provider: "plausible", id: "makeyourown.gallery", src: "" };`
3. Commit, then run **Deploy to Hostinger**. Open the live site; within a minute you are the first visitor on the Plausible dashboard.
4. Events (Site settings > Goals > Add goal > Custom event, one per name, exactly as written): `Share click`, `Share pass offered`, `Join clicked`, `Join checkout`, `Code redeemed`, `Gallery link copied`.

### Umami (free hosted tier, also cookie-free)
Create a website at cloud.umami.is, copy its Website ID and set `provider: "umami", id: "<Website ID>"`. Events appear under Events with the same names, with no goals to set up.

### Cloudflare Web Analytics (free; page views only, no events)
Cloudflare dashboard > Web Analytics > Add a site > choose "JavaScript snippet", copy the `token` from the snippet and set `provider: "cloudflare", id: "<token>"`.

Notes: browsers that send "Do Not Track" are not counted. Events carry only a fixed name, never a gallery name, link name or email. The pages covered are the home page and designer, shared gallery links (they open the home page), About, Membership, Privacy and Upload terms.

## 2. Link previews

| Link | What a pasted link shows |
|---|---|
| Home page | the existing makeyourown.gallery card (`img/og-home.jpg`) |
| About, Membership | their own title and description, home picture |
| Ready-made galleries: `makeyourown.gallery/gallery/<name>/` | that gallery's title, its blurb and a collage of four of its paintings. In the app open **Visit galleries**, open a gallery and press **Copy link** |
| Members' link names: `makeyourown.gallery/your-name` | a generic "A gallery made for you" card (`img/og-share.jpg`) |
| Long shared links with `#g-...` | the home page card. Everything after `#` stays in the browser and is never sent to the server, so a preview robot cannot see it |

How it works: `scripts/build_share_cards.py` (run by the Deploy workflow and by Validate) writes one small page and one image per ready-made gallery. `app/.htaccess` gives WhatsApp, iMessage, Facebook, X, Slack, Telegram, LinkedIn and Discord robots `share-card.html` for one-word paths; people get the gallery as before.

After deploying, check a card and clear the cache if an old one shows:
- Facebook: developers.facebook.com/tools/debug (paste a link, press Scrape Again). WhatsApp and Messenger use the same cache.
- X: paste the link into a post draft. LinkedIn: linkedin.com/post-inspector.
- Slack, WhatsApp and iMessage: paste the link into a chat with yourself (iMessage and WhatsApp cache by link, so use a link you have not sent before).
- Quick server check: `curl -A "facebookexternalhit/1.1" https://makeyourown.gallery/some-name` should return the "A gallery made for you" page, and `curl https://makeyourown.gallery/some-name` should still return the normal site.

Per-gallery cards for members' link names (their own title) would need a small server script or a database function that exposes the gallery title, plus a way to run it for robots; ask if you want that as a follow-up.
