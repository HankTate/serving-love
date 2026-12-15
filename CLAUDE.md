# serving.love: rules for Claude

- `public/` is the live web root. Edit the HTML there directly; keep header, nav and footer identical across pages.
- Never add an email address or phone number anywhere on the site. Contact happens through PubFunnels forms only.
- No em dashes in site copy. Use commas or periods.
- Keep the 988 Suicide & Crisis Lifeline notices on Encouragement, Contact and Love Challenge signup.
- Pages that load `form_embed.js` must not contain any other iframe (the script hides iframes whose URL contains /form, /booking, /survey, /quiz, /group).
- When adding or renaming a page: update the nav on every page, `sitemap.xml`, and give it a meta description, canonical, Open Graph tags and JSON-LD.
- Brand: #6B1212 to #8B1A1A hero gradient, gold #C9922A buttons, #F3EDE3 / #FAF7F2 backgrounds, #2A2A2A text, Fraunces headings, Nunito Sans body.
- Do not change DNS or anything about email. Hosting is HostArmada; deploy is FTP via `.github/workflows/deploy.yml`.
- After changing `site.css` or `site.js`, bump the `?v=` date on its link in every page so browsers fetch the new file.
- Every page carries the Google tag GT-KV6J4TKP in <head> (HANK chose to keep analytics). Copy it onto any new page.
