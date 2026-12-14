import os, re, sys
R = sys.argv[1]; PUB = R + "/public"; OUT = sys.argv[2]
css = open(PUB + "/assets/css/site.css", encoding="utf-8").read()
order = ["", "about-hank-tate", "the-book", "reviews", "love-challenge", "discovering-joy", "speaking-workshops", "pennies-for-praise", "encouragement",
         "podcasts", "get-involved", "contact", "love-challenge-signup", "speaking-request", "discovering-joy-request", "order-slfj", "privacy-policy", "terms-and-policies"]
first = open(PUB + "/index.html", encoding="utf-8").read()
header = re.search(r'<a class="skip".*?<main id="main">', first, re.S).group(0)
footer = re.search(r'</main>(.*?)<script src', first, re.S).group(1)


def fix(h):
    h = re.sub(r'href="/([a-z0-9-]+)/"', r'href="#\1"', h)
    h = h.replace('href="/"', 'href="#home"')
    h = re.sub(r' aria-current="page"', '', h)
    h = re.sub(r'<img([^>]*?)src="/assets/img/([^"]+)" alt="([^"]*)"[^>]*>',
               lambda m: f'<div{m.group(1)} role="img" aria-label="{m.group(3)}" data-ph><span>{m.group(3) or "Image"}</span><small>{m.group(2)}</small></div>', h)
    h = re.sub(r'<div class="formbox"><iframe src="([^"]+)".*?</iframe></div>\s*<script[^>]*></script>',
               lambda m: f'<div class="formbox ph-form"><b>PubFunnels form loads here on the live site</b><small>{m.group(1)}</small><p>The preview can\'t load outside forms. The real page embeds this exact form inline.</p></div>', h, flags=re.S)
    h = re.sub(r'href="/assets/pdf/([^"]+)"', r'href="https://serving.love/wp-content/uploads/" data-pdf="\1" title="PDF: \1 (added from your uploads)"', h)
    return h


secs = []
titles = {}
for s in order:
    p = PUB + ("/" + s if s else "") + "/index.html"
    t = open(p, encoding="utf-8").read()
    main = re.search(r'<main id="main">(.*)</main>', t, re.S).group(1)
    titles[s or "home"] = re.search(r"<title>(.*?)</title>", t).group(1)
    secs.append(f'<div class="pg" id="{s or "home"}" hidden>{fix(main)}</div>')

extra = """
[data-ph]{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:18px;min-height:200px;
background:repeating-linear-gradient(135deg,#efe5d6 0 12px,#e9ddca 12px 24px);color:#6B1212;border-radius:14px;border:1px dashed #C9922A;font-weight:700}
[data-ph] small{font-weight:600;color:#7a6a58;font-size:12px;word-break:break-all}
.hero [data-ph]{background:rgba(255,255,255,.1);color:#fff;border-color:rgba(255,255,255,.4)}.hero [data-ph] small{color:#f4d9a6}
.logos [data-ph]{min-height:56px;width:150px;padding:6px;font-size:12px}.logos [data-ph] small{display:none}
.cover[data-ph]{width:260px;min-height:380px;margin:0 auto}.thumb[data-ph]{width:150px;min-height:190px}
.photos [data-ph]{aspect-ratio:4/5}.herologo[data-ph]{width:320px;min-height:120px}
.ph-form{display:flex;flex-direction:column;gap:8px;justify-content:center;align-items:flex-start;padding:28px;min-height:420px;border:2px dashed #C9922A}
.ph-form small{color:#6B1212;word-break:break-all}
.pvbar{background:#C9922A;color:#2A2A2A;font:700 14px/1.4 'Nunito Sans',sans-serif;padding:8px 20px;text-align:center}
"""
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>serving.love static site preview</title>
<meta name="claude:search" content="Private preview of the hand-coded static rebuild of the serving.love website: all 18 pages with menu navigation, deep red and gold brand styling, Fraunces and Nunito Sans type. Photos and embedded forms show as labeled placeholders.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Nunito+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{css}{extra}</style></head><body>
<div class="pvbar">Preview. Photos and forms are placeholders here; the live build uses the real files and PubFunnels embeds.</div>
{fix(header)}
{''.join(secs)}
</main>
{fix(footer)}
<script>
{{
const T={titles!r};
const show=()=>{{let id=(location.hash||'#home').slice(1);if(!document.getElementById(id)||!document.getElementById(id).classList.contains('pg'))id='home';
document.querySelectorAll('.pg').forEach(p=>p.hidden=p.id!==id);
document.querySelectorAll('#nav a').forEach(a=>a.toggleAttribute('aria-current',a.getAttribute('href')==='#'+id));
document.title=(T[id]||'').replace(/&amp;/g,'&');window.scrollTo(0,0);document.getElementById('nav').classList.remove('open');}};
addEventListener('hashchange',show);show();
const b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
b.addEventListener('click',()=>b.setAttribute('aria-expanded',n.classList.toggle('open')));
}}
</script></body></html>"""
html = html.replace('href="#main"', 'href="#home"')
open(OUT, "w", encoding="utf-8").write(html)
print(len(html))
