# serving.love

Hand-coded static website for Serving.LOVE. No WordPress, no Divi, no plugins.

## Layout
- `public/` is the website. Every page is a plain `index.html` in its own folder, so URLs stay the same as the old site (`/about-hank-tate/`, `/contact/` ...).
- `public/assets/css/site.css`, `public/assets/js/site.js`: one stylesheet, one tiny script (mobile menu).
- `public/assets/img/`, `public/assets/pdf/`: photos, logos and downloads. See `ASSETS-NEEDED.md`.
- `public/sitemap.xml`, `robots.txt` (allows GPTBot, ClaudeBot and other AI crawlers), `llms.txt`, `.htaccess`, `404.html`.
- `_build/` holds the generator Claude used for the first version. After launch, edit the HTML in `public/` directly.

## Forms (PubFunnels / HighLevel)
Inline embeds from `link.pfnls.com`, loaded with `https://link.pfnls.com/js/form_embed.js`:

| Page | Form ID |
|---|---|
| /contact/ | CpTsujZefwf3zVDimdDe |
| /love-challenge-signup/ | 8e1kEAET9ibHI8xi0Xgo |
| /speaking-request/ | CN9Q95mpXgRaZ7M7yfXh |
| /discovering-joy-request/ | 0tVXUK8wKO6EilqbjQMJ |
| /podcasts/ | WqHYg1GNgnURHewO8MIL (PODCAST GUEST Request) |
| /order-slfj/ | K49mQOmYyi09cPTCEMbf (redirect to books.by/hank-tate is set inside PubFunnels) |

Known bug: `form_embed.js` hides any other iframe whose URL contains `/form`, `/booking`, `/survey`, `/quiz`, `/group` and similar. Rule for this site: no other iframes on a page that loads `form_embed.js`. Video stays as links (YouTube), not embeds.

## Rules
- Never put an email address or phone number on the site. Forms only.
- No em dashes in copy.

## Deploy
Every push to `main` runs `.github/workflows/deploy.yml`, which uploads `public/` to HostArmada by FTP.
Secrets (Settings > Secrets and variables > Actions): `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`.
Variables: `DEPLOY_ENABLED` (set to `false` to pause deploys), `FTP_SERVER_DIR` (default `./static-preview/`, a staging folder), `FTP_PROTOCOL` (default `ftps`; set to `ftp` if HostArmada refuses FTPS).

### Cutover (later, together)
1. Staging: in cPanel, create a subdomain (for example `preview.serving.love`) whose document root is the staging folder, so root-relative links like `/assets/...` work. This adds one record inside HostArmada's own DNS zone; nothing moves and mail records are untouched. Check the site there.
2. Back up the WordPress site in cPanel.
3. Move WordPress files out of the web root (keep `wp-content/uploads` until images are confirmed).
4. Set `FTP_SERVER_DIR` to the web root and re-run the workflow.
DNS and email are not touched at any step.

## Stories (/stories/)
Approved stories live in `public/stories/stories.json`, an array of objects:
`{"approved": true, "featured": false, "date": "YYYY-MM-DD", "name": "First name or Anonymous", "town": "Town, ST", "title": "...", "story": "...", "credit": "optional, replaces the Shared by line (used for stories found online)"}`.
Only entries with `"approved": true` are shown, and only stories whose sender chose to share them. `/stories/` shows up to 6 (featured first, then newest); the "See all stories" button and `/stories/all/` page appear once there are 10 approved stories. New stories arrive by the PubFunnels form SHARE A STORY (AHrPETm3ZoocX1e8KceI) and its workflow "SHARE A STORY Review", which emails Hank for review.
