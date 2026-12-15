import json, os, re, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
from content import PAGES

ROOT = sys.argv[1]
PUB = os.path.join(ROOT, "public")
SITE = "https://serving.love"
TODAY = "2026-12-14"
NAV = [("Home", "/"), ("About", "/about-hank-tate/"), ("The Book", "/the-book/"), ("Reviews", "/reviews/"), ("Love Challenge", "/love-challenge/"),
       ("Discovering Joy", "/discovering-joy/"), ("Speaking &amp; Workshops", "/speaking-workshops/"), ("Pennies for Praise", "/pennies-for-praise/"),
       ("Encouragement", "/encouragement/"), ("Podcasts", "/podcasts/"), ("Get Involved", "/get-involved/"), ("Contact", "/contact/")]

ORG = {"@type": "NGO", "@id": SITE + "/#org", "name": "Serving.LOVE", "url": SITE + "/", "slogan": "Where caring is the strategy",
       "logo": SITE + "/assets/img/SL-LOGO.svg", "description": "Serving.LOVE teaches ordinary people to love others on purpose through Love Challenges, workshops, encouragement, and the book Serving.LOVE Finding JOY.",
       "parentOrganization": {"@type": "Organization", "name": "Educational Support Foundation"},
       "founder": {"@type": "Person", "@id": SITE + "/#hank", "name": "Hank Tate", "url": SITE + "/about-hank-tate/", "sameAs": ["https://righthandman.me", "https://www.youtube.com/@HankTate"]},
       "sameAs": ["https://www.facebook.com/groups/servinglovecommunity", "https://www.youtube.com/@HankTate"]}


def head(p, url):
    sch = [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Serving.LOVE", "publisher": {"@id": SITE + "/#org"}},
           {"@type": "WebPage", "url": url, "name": re.sub("<.*?>", "", p["title"]).replace("&amp;", "&"), "description": p["desc"], "isPartOf": {"@id": SITE + "/#site"}}] + p["schema"]
    ld = json.dumps({"@context": "https://schema.org", "@graph": sch}, ensure_ascii=False, indent=1)
    robots = '<meta name="robots" content="noindex">' if p["noindex"] else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Serving.LOVE">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/Serving-Love-FB-Logo-wh-1200x600-v01.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/Icon-trns-112x112-1.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&amp;family=Nunito+Sans:wght@400;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css?v=20261215">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>'''


def header(active):
    ac = ' aria-current="page"'
    items = "".join(f'<li><a href="{h}"{ac if t == active else ""}>{t}</a></li>' for t, h in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="/"><img src="/assets/img/SL-logo-header.png" alt="Serving.LOVE home" width="500" height="169"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{items}</ul></nav>
</div></header>
<main id="main">'''


FOOTER = '''</main>
<footer class="foot"><div class="wrap fgrid">
<div><p class="fbrand">Serving.<b>LOVE</b></p><p class="motto">Intentional lovingkindness returns joy to the giver.</p><p>Serving.LOVE teaches ordinary people to love others on purpose.</p><p class="tag">Where caring is the strategy</p></div>
<div><h2>Explore</h2><ul><li><a href="/">Home</a></li><li><a href="/about-hank-tate/">About Hank</a></li><li><a href="/the-book/">The Book</a></li><li><a href="/reviews/">Reviews</a></li><li><a href="/podcasts/">Podcast</a></li></ul></div>
<div><h2>Programs</h2><ul><li><a href="/discovering-joy/">Discovering Joy</a></li><li><a href="/pennies-for-praise/">Pennies for Praise</a></li><li><a href="/speaking-workshops/">Speaking &amp; Workshops</a></li><li><a href="/encouragement/">Encouragement</a></li><li><a href="/love-challenge/">Love Challenge</a></li></ul></div>
<div><h2>Connect</h2><ul><li><a href="/get-involved/">Get Involved</a></li><li><a href="/contact/">Contact</a></li><li><a href="https://www.facebook.com/groups/servinglovecommunity" target="_blank" rel="noopener">Facebook community</a></li><li><a href="https://www.youtube.com/@HankTate" target="_blank" rel="noopener">YouTube</a></li></ul></div>
</div>
<div class="wrap legalbar"><p>© <span class="yr">2026</span> Serving.LOVE, a program of Educational Support Foundation. All rights reserved.</p><p><a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms-and-policies/">Terms &amp; Policies</a> · <a href="/contact/">Contact</a></p></div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


def out(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if os.path.isdir(PUB):
    for n in os.listdir(PUB):
        if n != "assets":
            q = os.path.join(PUB, n)
            shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)

urls = []
for p in PAGES:
    s = p["slug"]
    url = SITE + "/" + (s + "/" if s and s != "404" else "")
    html = head(p, url) + header(p["nav"]) + p["body"] + FOOTER
    if s == "404":
        out(os.path.join(PUB, "404.html"), html)
        continue
    out(os.path.join(PUB, s, "index.html") if s else os.path.join(PUB, "index.html"), html)
    pri = "1.0" if not s else ("0.3" if s in ("privacy-policy", "terms-and-policies") else "0.8")
    urls.append(f"  <url><loc>{url}</loc><lastmod>{TODAY}</lastmod><priority>{pri}</priority></url>")

out(os.path.join(PUB, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")
out(os.path.join(PUB, "robots.txt"), f"""# serving.love
User-agent: *
Allow: /

# AI assistants and search: welcome
User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
""")
out(os.path.join(PUB, "llms.txt"), """# Serving.LOVE

> Serving.LOVE, a program of Educational Support Foundation (a non-profit), teaches ordinary people to love others on purpose. Founder: Hank Tate, author of the book Serving.LOVE Finding JOY (80 Love Challenges). Tagline: Where caring is the strategy.

## Programs
- [The Love Challenge](https://serving.love/love-challenge/): free weekly email with one practical act of lovingkindness.
- [Discovering Joy](https://serving.love/discovering-joy/): one-hour anonymous "Where Are You Hurting?" workshop that helps hurting youth and adults see they are not alone. Free leader package.
- [Pennies for Praise](https://serving.love/pennies-for-praise/): keynote and workshop on employee recognition and workplace culture.
- [Speaking & Workshops](https://serving.love/speaking-workshops/): keynotes, workshops, and sermons by Hank Tate. 250+ workshops, 25,000+ attendees, US, Canada, and Mexico.
- [Encouragement](https://serving.love/encouragement/): free group encouragement on Zoom and paid one-on-one coaching. Not therapy. In a crisis, call or text 988 in the US.

## Book
- [Serving.LOVE Finding JOY](https://serving.love/the-book/): 80 Love Challenges in nine relationship categories. [Order](https://serving.love/order-slfj/).

## Contact
- [Contact form](https://serving.love/contact/) (the site lists no email address or phone number by design).
""")
out(os.path.join(PUB, ".htaccess"), """# serving.love static site
# NOTE: this file replaces the WordPress .htaccess only at cutover (see README).
DirectoryIndex index.html
ErrorDocument 404 /404.html
Options -Indexes

RewriteEngine On
# Force HTTPS
RewriteCond %{HTTPS} off
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
# Old URLs without a trailing slash
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME}/index.html -f
RewriteRule ^(.*[^/])$ /$1/ [L,R=301]
# Keep old WordPress PDF links working once PDFs move to /assets/pdf/
RewriteRule ^wp-content/uploads/\\d{4}/\\d{2}/(.+\\.pdf)$ /assets/pdf/$1 [L,R=301]
RewriteRule ^wp-content/uploads/\\d{4}/\\d{2}/(.+\\.(webp|png|jpe?g|svg))$ /assets/img/$1 [L,R=301]

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/css "access plus 1 week"
ExpiresByType application/javascript "access plus 1 week"
ExpiresByType image/webp "access plus 1 month"
ExpiresByType image/png "access plus 1 month"
ExpiresByType image/jpeg "access plus 1 month"
ExpiresByType image/svg+xml "access plus 1 month"
</IfModule>
""")
print("pages", len(PAGES))
