# Visitor statistics and link previews: setup

## 1. Visitor statistics (about 10 minutes)

The site counts visits with a cookie-free service, so no cookie banner is needed. It is **off until you fill in `app/analytics-config.js`**; while the settings are blank nothing is loaded and nothing is sent, and no page breaks. The privacy notice is written so it stays correct whichever service you pick.

**Recommended: Cloudflare Web Analytics.** Free, cookie-free, and you only paste one code. You do not have to move your domain or change DNS. It shows page views, visitors, countries and devices, but **not the button events** (Share, Join and so on). If you want those later, switch to Umami (below).

### Cloudflare Web Analytics, click by click
1. Go to cloudflare.com and choose **Sign up**. Use your email and a password, then confirm the email Cloudflare sends you. The free plan is all you need.
2. When it asks you to add a site, you can skip that. In the left menu choose **Analytics & Logs**, then **Web Analytics** (if you cannot see it, search "Web Analytics" at the top).
3. Press **Add a site**. In **Hostname** type `makeyourown.gallery`. If it offers a choice, pick the option that says you are **not** using Cloudflare to host the site, then press **Done**.
4. Cloudflare shows a snippet starting `<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "...` . Do **not** paste it into the site. Copy only the long code between the quotes after `"token": "` (letters and numbers, around 32 characters).
5. Open `app/analytics-config.js` on GitHub (or ask me to), press the pencil icon, and change the last line to: `window.GM_ANALYTICS = { provider: "cloudflare", id: "PASTE-YOUR-CODE-HERE", src: "" };`
6. Commit it to a branch and merge. Then run **Deploy to Hostinger** (GitHub > Actions > Deploy to Hostinger > Run workflow).
7. Open makeyourown.gallery in a normal browser window (not private, and with ad blockers off), then in Cloudflare open Web Analytics > your site. Your visit shows within a few minutes. Ad blockers hide some visitors, so the numbers are a little low; that is normal.

### Alternative: Umami Cloud (free tier, also cookie-free, includes button events)
1. Sign up at cloud.umami.is. 2. Settings > Websites > Add website, name it, domain `makeyourown.gallery`. 3. Open the website's settings and copy the **Website ID**. 4. Set `provider: "umami", id: "<Website ID>"` in `app/analytics-config.js`, merge and deploy. The events appear under Events with these names: `Share click`, `Share pass offered`, `Join clicked`, `Join checkout`, `Code redeemed`, `Gallery link copied`.

(Plausible also works: `provider: "plausible", id: "makeyourown.gallery"`, paid after a 30-day trial, goals added under Site settings > Goals.)

Notes: browsers that send "Do Not Track" are not counted. Events carry only a fixed name, never a gallery name, link name or email. Pages covered: the home page and designer, shared gallery links (they open the home page), About, Membership, Privacy and Upload terms.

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
