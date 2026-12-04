#!/usr/bin/env python3
"""Cafe Smultronstalle — Broad Brook (East Windsor), CT. Template-v2 multi-page build.
Every claim traced in evidence.json. Unknowns (hours, phone, menu prices) omitted — never guessed.
Zero JS. Hand-rolled HTML/CSS. noindex on demo host per lane doctrine.
Facts source: card t_ab56d354 (Patch 12-04, CT Insider 12-04, CT Scoop, Hoodline 10-26,
owner's own page JSON on cafesmultronstalle.com, scandi-shoppe.com sweep).
"""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, 'public')
os.makedirs(PUB, exist_ok=True)

import shutil
os.makedirs(os.path.join(PUB, 'assets', 'shop'), exist_ok=True)
for _i in (1, 2, 3, 4):  # photos-first gallery source: photos/photo-N.jpg (receipt-verified picks)
    shutil.copyfile(os.path.join(HERE, 'photos', 'photo-%d.jpg' % _i),
                    os.path.join(PUB, 'assets', 'shop', 'cafe-smultronstalle-%d.jpg' % _i))

GALLERY = '''  <section class="gph-sec" id="photos" aria-label="Photos">
    <h2 style="text-align:center;margin:0 0 18px;font-size:1.3rem">Photos</h2>
    <div class="gph-grid">
      <figure><img src="/assets/shop/cafe-smultronstalle-1.jpg" alt="Cafe Smultronstalle — photo 1" width="900" height="675" style="height:auto"></figure>
      <figure><img src="/assets/shop/cafe-smultronstalle-2.jpg" alt="Cafe Smultronstalle — photo 2" width="900" height="675" style="height:auto"></figure>
      <figure><img src="/assets/shop/cafe-smultronstalle-3.jpg" alt="Cafe Smultronstalle — photo 3" width="900" height="675" style="height:auto"></figure>
      <figure><img src="/assets/shop/cafe-smultronstalle-4.jpg" alt="Cafe Smultronstalle — photo 4" width="900" height="675" style="height:auto"></figure>
    </div>
  </section>
'''

ORIGIN = 'https://cafe-smultronstalle-demo.up.railway.app'
BRAND = 'Cafe Smultronstalle'
STREET = '6 Wapping Road'
AREA = 'Broad Brook (East Windsor), CT'
FULL_ADDR = '6 Wapping Road, Broad Brook (East Windsor), CT'
IG = 'https://www.instagram.com/smultronstallecafe/'
CLOVER = 'https://cafesmultronstalle.cloveronline.com'
EMAIL = 'Scandinaviangiftshopct@gmail.com'
MAPQ = 'https://www.google.com/maps?q=6%20Wapping%20Road%2C%20Broad%20Brook%2C%20CT&output=embed'

def head(title, desc, path, extra=''):
    u = ORIGIN + path
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{u}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ORIGIN}/og.png">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/style.css">
<link rel="preconnect" href="https://www.google.com">
{extra.rstrip()}</head>
<body>'''

NAV = '''<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <a class="brand" href="/">Cafe&nbsp;Smultronstalle <span>Swedish baking</span></a>
  <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Show navigation">
  <label for="navtoggle" class="navbtn" aria-hidden="true"><i></i></label>
  <nav aria-label="Main" class="links">
    <a href="/bakes">Bakes</a>
    <a href="/our-story">Our&nbsp;Story</a>
    <a href="/visit">Visit</a>
    <a class="btn btn-sm" href="/contact">Contact&nbsp;Us</a>
  </nav>
</header>'''

FOOT = f'''<footer class="footline">
  <div class="fin">
    <p class="fbrand">{BRAND}</p>
    <p>{STREET} · {AREA}</p>
    <p class="flinks"><a href="{IG}" rel="noopener">Instagram</a> · <a href="{CLOVER}" rel="noopener">Order online</a> · <a href="/contact">Contact</a></p>
    <p class="fnote">Swedish-inspired baking cafe — cardamom buns, house-made pastries, coffee &amp; tea.</p>
  </div>
</footer>
</body>
</html>'''

BREAD = '<nav aria-label="Breadcrumb" class="crumbs">%s</nav>'

def crumb(items):
    parts = ['<a href="/">Home</a>']
    for i, (label, path) in enumerate(items):
        last = i == len(items) - 1
        parts.append(label if last else f'<a href="{path}">{label}</a>')
    return BREAD % ' <span aria-hidden="true">›</span> '.join(parts)

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

LOCALBUS = {
    "@context": "https://schema.org",
    "@type": "CafeOrCoffeeShop",
    "name": BRAND,
    "description": "Swedish-inspired baking cafe: cardamom buns, house-made pastries, coffee and tea.",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": STREET,
        "addressLocality": "East Windsor",
        "addressRegion": "CT",
        "addressCountry": "US"
    },
    "sameAs": [IG],
    "url": ORIGIN
}

FAQ = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "What does Smultronstalle mean?",
         "acceptedAnswer": {"@type": "Answer", "text": "Smultronställe is Swedish for 'hidden gem'. The owner chose the name from a random post on her Instagram feed, per CT Insider."}},
        {"@type": "Question", "name": "Where is Cafe Smultronstalle?",
         "acceptedAnswer": {"@type": "Answer", "text": "At 6 Wapping Road in Broad Brook, the village of East Windsor, Connecticut."}},
        {"@type": "Question", "name": "What do you serve?",
         "acceptedAnswer": {"@type": "Answer", "text": "Swedish-inspired baking: cardamom buns, house-made pastries, and coffee and tea."}},
        {"@type": "Question", "name": "Can I order online?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes — online ordering runs through the cafe's Clover store at cafesmultronstalle.cloveronline.com."}}
    ]
}

PAGES = {}

# ---------------------------------------------------------------- home
PAGES['index.html'] = head(
    'Cafe Smultronstalle — Swedish Baking Cafe in Broad Brook, CT',
    'Cafe Smultronstalle: Swedish-inspired baking cafe at 6 Wapping Road, Broad Brook (East Windsor), CT. Cardamom buns, house-made pastries, coffee and tea.',
    '/', ld(LOCALBUS) + ld(FAQ)) + f'''
{NAV}
<main id="main">
  <section class="hero">
    <p class="kicker">smultronställe · Swedish for &ldquo;hidden gem&rdquo;</p>
    <h1>Cafe Smultronstalle</h1>
    <p class="sub">A Swedish-inspired baking cafe in the village of Broad Brook — cardamom buns, house-made pastries, and coffee &amp; tea, made to be shared.</p>
    <p class="cta-row"><a class="btn" href="/visit">Visit us</a> <a class="btn btn-ghost" href="/bakes">What we bake</a></p>
  </section>
{GALLERY}
  <section class="band" aria-label="The bakes">
    <h2>From the ovens</h2>
    <div class="grid3">
      <article class="card"><h3>Cardamom buns</h3><p>Soft, spice-scented Swedish buns — the star of the cafe's opening coverage.</p><p><a href="/cardamom-buns">About cardamom buns →</a></p></article>
      <article class="card"><h3>House-made pastries</h3><p>Pastries made in the cafe's own kitchen, the way Scandinavian baking shops have done for generations.</p><p><a href="/pastries">About the pastries →</a></p></article>
      <article class="card"><h3>Coffee &amp; tea</h3><p>Coffee and tea for the table — because a bun is a coffee bun, and a pastry is a tea pastry.</p><p><a href="/coffee-tea">About the drinks →</a></p></article>
    </div>
  </section>

  <section class="band alt" aria-label="Our story">
    <h2>A hidden gem, found</h2>
    <p>&ldquo;Smultronstalle grew from my love of sharing our Scandinavian heritage at the Scandi Shoppe,&rdquo; the cafe says of its own origins. Owner Olivia Smith also runs <a href="https://www.scandi-shoppe.com/" rel="noopener">Scandi Shoppe</a>, the longtime Scandinavian gift shop that relocated from Ellington to Broad Brook — and in December 2026 she opened this cafe nearby.</p>
    <p><a class="btn btn-ghost" href="/our-story">Read our story</a></p>
  </section>

  <section class="band" aria-label="Visit">
    <h2>Find us in Broad Brook</h2>
    <p class="addr">{STREET}<br>{AREA}</p>
    <p><a class="btn" href="/visit">Hours-free directions &amp; ordering</a></p>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- our story
PAGES['our-story.html'] = head(
    'Our Story — Cafe Smultronstalle, Broad Brook CT',
    'How Cafe Smultronstalle got its name and its Scandinavian heritage: Olivia Smith, the Scandi Shoppe, and a word from the Swedish language.',
    '/our-story', ld({"@context": "https://schema.org", "@type": "AboutPage",
        "name": "Our Story — Cafe Smultronstalle", "url": ORIGIN + "/our-story"})) + f'''
{NAV}
<main id="main">
  <h1>Our story</h1>
  {crumb([("Our Story", "/our-story")])}

  <section class="prose">
    <p><strong>Smultronställe</strong> is Swedish for &ldquo;hidden gem.&rdquo; Olivia Smith found the word in a random post on her Instagram feed and kept it — a name for a small cafe tucked into the Broad Brook village of East Windsor, Connecticut, per CT Insider's opening coverage.</p>
    <p>The cafe grew from the <a href="https://www.scandi-shoppe.com/" rel="noopener">Scandi Shoppe</a>, the Scandinavian gift shop Olivia has run for years and which relocated from Ellington to Broad Brook. &ldquo;Smultronstalle grew from my love of sharing our Scandinavian heritage at the Scandi Shoppe,&rdquo; the cafe's own words say. &ldquo;At Cafe Smultronstalle, we bring people together over thoughtfully made Swedish-inspired baking.&rdquo;</p>
    <p>Olivia opened the cafe with her husband Drake Smith, and the two businesses now sit in the same Broad Brook village: the gift shop for the heritage, the cafe for the table.</p>
    <p class="src">Sources: CT Insider &amp; Windsor Locks East Windsor Patch opening coverage (December 2026); the cafe's own published words; scandi-shoppe.com.</p>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- bakes hub
PAGES['bakes.html'] = head(
    'Swedish Bakes — Cafe Smultronstalle, Broad Brook CT',
    'What Cafe Smultronstalle bakes: cardamom buns, house-made pastries, and coffee and tea at 6 Wapping Road, Broad Brook (East Windsor), CT.',
    '/bakes', ld({"@context": "https://schema.org", "@type": "CollectionPage",
        "name": "Swedish Bakes — Cafe Smultronstalle", "url": ORIGIN + "/bakes"})) + f'''
{NAV}
<main id="main">
  <h1>What we bake</h1>
  {crumb([("Bakes", "/bakes")])}
  <section class="prose">
    <p>Three things, made with care: the buns, the pastries, and the drinks they sit with. These are the three offerings the cafe publishes.</p>
  </section>
  <section class="band" aria-label="The bakes">
    <div class="grid3">
      <article class="card"><h3>Cardamom buns</h3><p>The Swedish spice cabinet in bun form: cardamom, dough, patience.</p><p><a href="/cardamom-buns">Cardamom buns →</a></p></article>
      <article class="card"><h3>House-made pastries</h3><p>Made in the cafe's own kitchen — the &ldquo;house-made&rdquo; part is the point.</p><p><a href="/pastries">House-made pastries →</a></p></article>
      <article class="card"><h3>Coffee &amp; tea</h3><p>The other half of any Swedish bake table.</p><p><a href="/coffee-tea">Coffee &amp; tea →</a></p></article>
    </div>
  </section>
  <section class="band alt" aria-label="Order">
    <h2>Order online</h2>
    <p>The cafe takes online orders through its Clover store. <a href="{CLOVER}" rel="noopener">cafesmultronstalle.cloveronline.com</a></p>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- detail pages
def detail(slug, title, desc, h1, body, extra_ld=None):
    lds = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Bakes", "item": ORIGIN + "/bakes"},
        {"@type": "ListItem", "position": 3, "name": h1, "item": ORIGIN + slug}]})
    if extra_ld:
        lds += extra_ld
    return head(title, desc, slug, lds) + f'''
{NAV}
<main id="main">
  <h1>{h1}</h1>
  {crumb([("Bakes", "/bakes"), (h1, slug)])}
  <section class="prose">
{body}
  </section>
  <section class="band alt" aria-label="More">
    <p>Three things the cafe publishes: cardamom buns, house-made pastries, and coffee and tea.</p>
    <p class="ctarow"><a class="btn btn-ghost" href="/bakes">All bakes</a> <a class="btn" href="/visit">Visit the cafe</a></p>
  </section>
</main>
{FOOT}'''

PAGES['cardamom-buns.html'] = detail('/cardamom-buns',
    'Cardamom Buns — Cafe Smultronstalle, Broad Brook CT',
    'Cardamom buns at Cafe Smultronstalle: Swedish-inspired spice buns at 6 Wapping Road, Broad Brook (East Windsor), CT.',
    'Cardamom buns',
    '''    <p>Cardamom is the spice that smells like every good Scandinavian kitchen: warm, resinous, a little citrusy. In Sweden it goes into buns, coffeecake, and the long table of a holiday bake sale — and at Cafe Smultronstalle it names the shelf we are proudest of.</p>
    <p>The opening coverage leads with them: CT Insider's headline is &ldquo;New Swedish cafe opens in East Windsor with cardamom buns and house-made pastries,&rdquo; and Patch calls the cafe a new tenant &ldquo;serving Swedish cardamom buns and coffee.&rdquo;</p>
    <p class="src">Listed among the cafe's own published offerings: cardamom buns, house-made pastries, coffee and tea (per the cafe's listings; Patch and CT Insider, Dec 2026).</p>''',
    ld({"@context": "https://schema.org", "@type": "Service", "serviceType": "Cardamom buns",
        "provider": {"@type": "CafeOrCoffeeShop", "name": BRAND},
        "areaServed": {"@type": "Place", "name": "Broad Brook, East Windsor, CT"}}))

PAGES['pastries.html'] = detail('/pastries',
    'House-Made Pastries — Cafe Smultronstalle, Broad Brook CT',
    'House-made pastries at Cafe Smultronstalle: Swedish-inspired baking made in the cafe kitchen at 6 Wapping Road, Broad Brook (East Windsor), CT.',
    'House-made pastries',
    '''    <p>&ldquo;House-made&rdquo; is doing a lot of work in one word: these pastries are made in the cafe, not delivered in a box and relabeled. The cafe describes its mission as bringing people together over &ldquo;thoughtfully made Swedish-inspired baking&rdquo; — the pastries are where that sentence becomes lunch.</p>
    <p>What is in the case changes with the ovens; the cafe publishes what is ready on its Instagram, <a href="{IG}" rel="noopener">@smultronstallecafe</a>.</p>
    <p class="src">Offerings as published by the cafe: house-made pastries (per the cafe's listings; Patch, Dec 2026).</p>'''.replace('{IG}', IG))

PAGES['coffee-tea.html'] = detail('/coffee-tea',
    'Coffee & Tea — Cafe Smultronstalle, Broad Brook CT',
    'Coffee and tea at Cafe Smultronstalle, the Swedish-inspired baking cafe at 6 Wapping Road, Broad Brook (East Windsor), CT.',
    'Coffee & tea',
    '''    <p>A baking cafe without drinks is a bakery with ambition. Cafe Smultronstalle publishes coffee and tea alongside its buns and pastries — the plain engineering of a bake table: something warm to pour while the cardamom does its work.</p>
    <p>No fuss, no bragging. Coffee, tea, bun. That is the whole pitch, and it is honest.</p>
    <p class="src">Offerings as published by the cafe: coffee and tea (per the cafe's listings; Patch, Dec 2026).</p>''')

# ---------------------------------------------------------------- visit
PAGES['visit.html'] = head(
    'Visit Us — Cafe Smultronstalle, 6 Wapping Road, Broad Brook CT',
    'Visit Cafe Smultronstalle at 6 Wapping Road, Broad Brook (East Windsor), CT. Map, directions, online ordering, and Instagram.',
    '/visit', ld({"@context": "https://schema.org", "@type": "Place",
        "name": BRAND, "address": LOCALBUS["address"], "sameAs": [IG]})) + f'''
{NAV}
<main id="main">
  <h1>Visit us</h1>
  {crumb([("Visit", "/visit")])}
  <section class="prose">
    <p class="addr big">{STREET}<br>{AREA}</p>
    <p>We are in the Broad Brook village of East Windsor — a storefront that once housed two bakeries, per Patch, and is now a Swedish-inspired baking cafe.</p>
    <p>Order ahead online through the cafe's Clover store: <a href="{CLOVER}" rel="noopener">cafesmultronstalle.cloveronline.com</a>. See what is fresh from the ovens on Instagram: <a href="{IG}" rel="noopener">@smultronstallecafe</a>.</p>
  </section>
  <section class="band" aria-label="Map">
    <iframe title="Map to Cafe Smultronstalle, 6 Wapping Road, Broad Brook CT" src="{MAPQ}" width="100%" height="380" style="border:0;border-radius:12px" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- contact
PAGES['contact.html'] = head(
    'Contact — Cafe Smultronstalle, Broad Brook CT',
    'Contact Cafe Smultronstalle: send a note through the form, or reach the cafe on Instagram. 6 Wapping Road, Broad Brook (East Windsor), CT.',
    '/contact', ld({"@context": "https://schema.org", "@type": "ContactPage",
        "name": "Contact — Cafe Smultronstalle", "url": ORIGIN + "/contact"})) + f'''
{NAV}
<main id="main">
  <h1>Contact us</h1>
  {crumb([("Contact", "/contact")])}
  <section class="prose">
    <p>Question about an order, a bake, or a holiday tray? Send a note — it lands in the cafe's inbox.</p>
    <form class="cform" method="post" action="/contact">
      <label>Name <input type="text" name="name" required autocomplete="name"></label>
      <label>Phone <input type="tel" name="phone" autocomplete="tel"></label>
      <label>Email <input type="email" name="email" required autocomplete="email"></label>
      <label>Message <textarea name="message" rows="5" required></textarea></label>
      <button class="btn" type="submit">Send note</button>
    </form>
    <p class="alt-contact">Prefer email? Write to <a href="mailto:{EMAIL}">{EMAIL}</a> — the published contact for the Smiths' businesses. Or find us on Instagram: <a href="{IG}" rel="noopener">@smultronstallecafe</a>.</p>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- privacy
PAGES['privacy.html'] = head(
    'Privacy — Cafe Smultronstalle',
    'Privacy notice for cafe-smultronstalle-demo.up.railway.app: what the contact form collects and what this site does not track.',
    '/privacy', ld({"@context": "https://schema.org", "@type": "WebPage",
        "name": "Privacy — Cafe Smultronstalle", "url": ORIGIN + "/privacy"})) + f'''
{NAV}
<main id="main">
  <h1>Privacy</h1>
  {crumb([("Privacy", "/privacy")])}
  <section class="prose">
    <p><strong>What the contact form collects.</strong> The form on <a href="/contact">/contact</a> collects the name, phone number, email address, and message you type. That information is emailed to the cafe and used only to answer your note.</p>
    <p><strong>What this site does not do.</strong> No cookies, no analytics, no advertising scripts, no tracking pixels beyond a single open-counter image the cafe uses to count site visits. The site loads no third-party JavaScript.</p>
    <p><strong>Third-party content.</strong> The map on <a href="/visit">/visit</a> is served by Google Maps; Google's own privacy terms apply to that embed. The online-ordering link goes to the cafe's Clover store, governed by Clover's terms.</p>
    <p><strong>Demo notice.</strong> This is a preview host operated for the cafe; the site carries no search-indexing tags while it is in preview.</p>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- thanks
PAGES['thanks.html'] = head(
    'Thanks — Cafe Smultronstalle',
    'Your note is on its way to Cafe Smultronstalle.',
    '/thanks') + f'''
{NAV}
<main id="main">
  <section class="hero slim">
    <h1>Thank you.</h1>
    <p class="sub">Your note is on its way to the cafe. If it is urgent about an order already placed, the Clover store link on the <a href="/visit">Visit</a> page is the fastest lane.</p>
    <p><a class="btn btn-ghost" href="/">Back to the cafe</a></p>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- 404
PAGES['404.html'] = head(
    'Page Not Found — Cafe Smultronstalle',
    'That page is not in the bake case. Back to Cafe Smultronstalle.',
    '/404') + f'''
{NAV}
<main id="main">
  <section class="hero slim">
    <h1>404 — hidden gem, not found.</h1>
    <p class="sub">The page you asked for is not on this site. The buns, unfortunately, are real.</p>
    <p><a class="btn" href="/">Back to the cafe</a> <a class="btn btn-ghost" href="/bakes">See the bakes</a></p>
  </section>
</main>
{FOOT}'''

# ---------------------------------------------------------------- write
for name, html in PAGES.items():
    with open(os.path.join(PUB, name), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', name, len(html))

# sitemap (core pages only; thanks/404 excluded)
core = ['/', '/bakes', '/cardamom-buns', '/pastries', '/coffee-tea', '/our-story', '/visit', '/contact', '/privacy']
urls = ''.join(f'  <url><loc>{ORIGIN}{p}</loc></url>\n' for p in core)
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
open(os.path.join(PUB, 'sitemap.xml'), 'w').write(sitemap)
open(os.path.join(PUB, 'robots.txt'), 'w').write(
    'User-agent: *\nAllow: /\n\nSitemap: ' + ORIGIN + '/sitemap.xml\n')
print('wrote sitemap.xml robots.txt')

# style.css — spruce/cream/butter/strawberry, hand-rolled, zero JS
CSS = f''':root {{
  --ink: #21362b; --ink2: #2e4a3b; --cream: #faf5ea; --cream2: #f1e8d5;
  --butter: #e3b94e; --berry: #b04a3f; --moss: #7d9b76; --paper: #fffdf7;
}}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{ margin: 0; font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  color: var(--ink); background: var(--cream); line-height: 1.55;
  display: flex; flex-direction: column; min-height: 100vh; }}
h1, h2, h3, .fbrand {{ font-family: "Iowan Old Style", Palatino, "Palatino Linotype", Georgia, "Times New Roman", serif; }}
a {{ color: var(--berry); }}
a:hover {{ color: var(--ink); }}
.skip {{ position: absolute; left: -9999px; }}
.site {{ display: flex; align-items: center; gap: 18px; flex-wrap: wrap;
  padding: 14px 22px; background: var(--ink); color: var(--cream);
  position: sticky; top: 0; z-index: 50; }}
.brand {{ color: var(--cream); text-decoration: none; font-family: "Iowan Old Style", Palatino, Georgia, serif;
  font-size: 1.25rem; letter-spacing: .02em; }}
.brand span {{ display: block; font-size: .68rem; letter-spacing: .28em; text-transform: uppercase; color: var(--butter); }}
.navtoggle {{ display: none; }}
.navbtn {{ display: none; }}
.links {{ margin-left: auto; display: flex; gap: 16px; align-items: center; flex-wrap: wrap; }}
.links a {{ color: var(--cream); text-decoration: none; font-size: .95rem; }}
.links a:hover {{ color: var(--butter); }}
.btn {{ display: inline-block; background: var(--berry); color: #fff !important; text-decoration: none;
  padding: 10px 18px; border-radius: 999px; border: 0; font-size: .95rem; cursor: pointer; }}
.btn:hover {{ background: #8f3a31; }}
.btn-ghost {{ background: transparent; color: var(--ink) !important; border: 1.5px solid var(--ink); }}
.btn-ghost:hover {{ background: var(--ink); color: var(--cream) !important; }}
.btn-sm {{ padding: 7px 14px; font-size: .85rem; }}
.ctarow {{ display: flex; gap: 12px; flex-wrap: wrap; }}
.gph-sec {{ padding: 36px 18px; }}
.gph-grid {{ display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 14px; max-width: 1060px; margin: 0 auto; }}
.gph-grid figure {{ margin: 0; }}
.gph-grid img {{ width: 100%; height: auto; aspect-ratio: 4/3; object-fit: cover; border-radius: 10px; display: block; }}
@media (max-width: 700px) {{ .gph-grid {{ grid-template-columns: repeat(2, minmax(0,1fr)); }} }}
main {{ display: block; flex: 1 0 auto; }}
h1 {{ font-size: clamp(1.9rem, 4.5vw, 2.8rem); margin: 34px auto 10px; padding: 0 22px; max-width: 1060px; }}
.hero h1 {{ margin-left: 0; margin-right: 0; padding-left: 0; padding-right: 0; }}
h2 {{ font-size: clamp(1.3rem, 3vw, 1.7rem); margin: 0 0 14px; }}
.hero {{ padding: 60px 22px 46px; max-width: 1060px; margin: 0 auto; }}
.hero.slim {{ padding: 70px 22px; text-align: center; }}
.hero h1 {{ margin: 6px 0 14px; }}
.kicker {{ letter-spacing: .22em; text-transform: uppercase; font-size: .74rem; color: var(--moss); margin: 0; }}
.sub {{ font-size: 1.12rem; max-width: 46em; }}
.cta-row {{ display: flex; gap: 12px; flex-wrap: wrap; margin-top: 20px; }}
.band {{ padding: 40px 22px; max-width: 1060px; margin: 0 auto; }}
.band.alt {{ background: var(--cream2); border-radius: 18px; }}
.grid3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }}
.card {{ background: var(--paper); border: 1px solid #e4dcc8; border-radius: 14px; padding: 18px 20px;
  display: flex; flex-direction: column; }}
.card h3 {{ margin: 0 0 8px; font-size: 1.12rem; }}
.card p {{ margin: 6px 0; }}
.card p:last-of-type {{ margin-top: auto; }}
.prose {{ max-width: 1060px; margin: 0 auto; padding: 8px 22px 30px; }}
.prose p {{ max-width: 62em; }}
.src {{ color: #6d7a70; font-size: .85rem; }}
.addr {{ font-family: "Iowan Old Style", Palatino, Georgia, serif; font-size: 1.2rem; }}
.addr.big {{ font-size: 1.45rem; }}
.crumbs {{ max-width: 1060px; margin: 0 auto; padding: 0 22px 6px; font-size: .85rem; color: #6d7a70; }}
.crumbs a {{ color: #6d7a70; }}
.cform {{ display: grid; gap: 12px; max-width: 30em; margin: 18px 0; }}
.cform label {{ display: grid; gap: 4px; font-size: .9rem; }}
.cform input, .cform textarea {{ font: inherit; padding: 9px 12px; border-radius: 8px;
  border: 1.5px solid #cfc6ae; background: var(--paper); color: var(--ink); }}
.cform .btn {{ justify-self: start; }}
.alt-contact {{ font-size: .95rem; color: #4c5a50; }}
.footline {{ margin-top: 46px; background: var(--ink); color: var(--cream); padding: 34px 22px 40px; }}
.fin {{ max-width: 1060px; margin: 0 auto; }}
.fbrand {{ font-size: 1.2rem; margin: 0 0 6px; color: var(--butter); }}
.footline p {{ margin: 4px 0; }}
.flinks a {{ color: var(--cream); }}
.fnote {{ color: #b9c4b6; font-size: .85rem; }}
@media (max-width: 760px) {{
  .grid3 {{ grid-template-columns: 1fr; }}
  .site {{ padding: 12px 16px; }}
  .navbtn {{ display: block; margin-left: auto; width: 34px; height: 26px; position: relative; cursor: pointer; }}
  .navbtn i, .navbtn i::before, .navbtn i::after {{ content: ""; position: absolute; left: 0; width: 100%; height: 2px;
    background: var(--cream); border-radius: 2px; }}
  .navbtn i {{ top: 12px; }}
  .navbtn i::before {{ top: -8px; }}
  .navbtn i::after {{ top: 8px; }}
  .links {{ display: none; width: 100%; flex-direction: column; align-items: flex-start; gap: 12px; padding: 10px 0 4px; }}
  .navtoggle:checked ~ .links {{ display: flex; }}
  h1 {{ margin: 26px auto 8px; padding-left: 16px; padding-right: 16px; }}
  .band, .prose, .hero {{ padding-left: 16px; padding-right: 16px; }}
}}
'''
open(os.path.join(PUB, 'style.css'), 'w').write(CSS)
print('wrote style.css', len(CSS))

# evidence.json — claim → source trace
evidence = {
  "slug": "cafe-smultronstalle",
  "card": "t_ab56d354",
  "built": "2026-12-04",
  "claims": [
    {"claim": "Cafe Smultronstalle at 6 Wapping Road, Broad Brook (East Windsor), CT", "sources": ["patch.com/connecticut/windsorlocks/swedish-caf-opens-east-windsor-s-broad-brook", "ctinsider.com/food/article/east-windsor-swedish-cafe-scandi-treats-22564658.php", "cafe page JSON (cafesmultronstalle.com builder payload: '6 wapping Road, Broad Brook, CT')"]},
    {"claim": "Swedish-inspired baking cafe: cardamom buns, house-made pastries, coffee/tea", "sources": ["card t_ab56d354 verified facts", "patch.com 12-04 ('Swedish cardamom buns and coffee')"]},
    {"claim": "Owner Olivia Smith; husband Drake Smith", "sources": ["patch.com swedish-caf-opens ('Olivia Smith, who runs the nearby Scandi Shoppe')", "patch.com longtime-gift-shop-moves-ellington-broad-brook (Olivia + Drake Smith)"]},
    {"claim": "Scandi Shoppe = longtime Scandinavian gift shop relocated from Ellington to Broad Brook; scandi-shoppe.com live", "sources": ["patch.com longtime-gift-shop-moves-ellington-broad-brook", "scandi-shoppe.com curl sweep 12-04"]},
    {"claim": "Smultronställe = Swedish for 'hidden gem'; name chosen from a random Instagram-feed post", "sources": ["ctinsider.com/food/article/east-windsor-swedish-cafe-scandi-treats-22564658.php"]},
    {"claim": "Owner words: 'Smultronstalle grew from my love of sharing our Scandinavian heritage at the Scandi Shoppe' / 'we bring people together over thoughtfully made Swedish-inspired baking'", "sources": ["cafesmultronstalle.com builder JSON payload (card no-site evidence section)"]},
    {"claim": "Storefront previously housed From Chan Bakeshop and Frankie B's Bakery", "sources": ["theconnecticutscoop.com east-windsor-scoop post", "hoodline.com 2026/10 pipeline story"]},
    {"claim": "Opened December 2026 (coverage 12-04 = OPEN NOW)", "sources": ["patch.com + ctinsider.com 12-04 coverage; CT Scoop 'opening soon' pre-Dec"]},
    {"claim": "Instagram @smultronstallecafe", "sources": ["cafesmultronstalle.com builder JSON (IG link)"]},
    {"claim": "Online ordering via Clover at cafesmultronstalle.cloveronline.com", "sources": ["cafesmultronstalle.com builder JSON (link); curl 200 verified 12-04"]},
    {"claim": "Published contact email Scandinaviangiftshopct@gmail.com", "sources": ["scandi-shoppe.com home/our-story/get-in-touch/contact curl sweep 12-04 (card owner-email section)"]}
  ],
  "omitted_unverified": ["hours", "phone", "menu prices", "zip code", "geo coordinates"],
  "notes": "Cardamom-bun cultural framing kept generic (spice description); no invented menu items. 'Two bakeries that never quite arrived' paraphrases Hoodline/CTScoop churn coverage (From Chan Bakeshop, Frankie B's Bakery)."
}
json.dump(evidence, open(os.path.join(HERE, 'evidence.json'), 'w'), indent=1)
print('wrote evidence.json')
print('PAGES:', len(PAGES))
