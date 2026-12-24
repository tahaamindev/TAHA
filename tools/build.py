#!/usr/bin/env python3
"""Rebuild all pages:  python3 tools/build.py   (edit the content below first)."""
import json, html, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.tahaamin.org/"
WA = "https://wa.me/923255581504"
TODAY = datetime.date.today().isoformat()
E = html.escape
HERO = (ROOT / "tools" / "hero.html").read_text(encoding="utf-8")
NAVBAR = (ROOT / "tools" / "navbar.html").read_text(encoding="utf-8")
for _anchor, _page in [("#home", "index"), ("#about", "about"), ("#education", "education"),
                       ("#skills", "skills"), ("#projects", "projects"), ("#creative", "creative")]:
    NAVBAR = NAVBAR.replace(f'href="{_anchor}"', f'href="{{r}}{_page}.html"')

ICON = {'Instagram': 'M7.8 2h8.4A5.8 5.8 0 0 1 22 7.8v8.4a5.8 5.8 0 0 1-5.8 5.8H7.8A5.8 5.8 0 0 1 2 16.2V7.8A5.8 5.8 0 0 1 7.8 2Zm0 2A3.8 3.8 0 0 0 4 7.8v8.4A3.8 3.8 0 0 0 7.8 20h8.4a3.8 3.8 0 0 0 3.8-3.8V7.8A3.8 3.8 0 0 0 16.2 4H7.8Zm4.2 3a5 5 0 1 1 0 10 5 5 0 0 1 0-10Zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6Zm5.2-3.5a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4Z', 'TikTok': 'M19.6 7.2a7.2 7.2 0 0 1-4.4-1.5v8.1a6.3 6.3 0 1 1-6.3-6.3c.4 0 .8 0 1.2.1v3.5a3 3 0 1 0 1.6 2.7V2h3.5c.3 2.5 2.1 4.4 4.4 4.7v.5Z', 'GitHub': 'M12 .8a11.2 11.2 0 0 0-3.5 21.8c.6.1.8-.3.8-.6v-2.1c-3.2.7-3.9-1.4-3.9-1.4-.5-1.3-1.3-1.6-1.3-1.6-1-.7.1-.7.1-.7 1.1.1 1.7 1.1 1.7 1.1 1 .1.7 2.1 3.3 1.5.1-.7.4-1.2.7-1.5-2.6-.3-5.3-1.3-5.3-5.8 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.4 11.4 0 0 1 6 0c2.3-1.5 3.3-1.2 3.3-1.2.6 1.7.2 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.5-2.7 5.5-5.3 5.8.4.3.8 1 .8 2v2.9c0 .3.2.7.8.6A11.2 11.2 0 0 0 12 .8Z', 'LinkedIn': 'M5.2 3a2.2 2.2 0 1 1 0 4.4 2.2 2.2 0 0 1 0-4.4ZM3.3 9h3.8v12H3.3V9Zm6.1 0H13v1.6h.1a4.1 4.1 0 0 1 3.7-2c4 0 4.7 2.6 4.7 6V21h-3.8v-5.7c0-1.4 0-3.2-2-3.2s-2.3 1.5-2.3 3.1V21H9.4V9Z', 'Facebook': 'M13.5 21v-8.2h2.8l.4-3.2h-3.2V7.5c0-.9.3-1.6 1.6-1.6h1.7V3.1c-.3 0-1.4-.1-2.6-.1-2.6 0-4.4 1.6-4.4 4.5v2.1H7v3.2h2.8V21h3.7Z', 'WhatsApp': 'M12 2a9.7 9.7 0 0 0-8.3 14.7L2.4 22l5.4-1.4A9.7 9.7 0 1 0 12 2Zm0 17.7a8 8 0 0 1-4.1-1.1l-.3-.2-3.2.8.9-3.1-.2-.3A8 8 0 1 1 12 19.7Zm4.4-6c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.5.1-.2.2-.6.8-.8.9-.1.2-.3.2-.5.1-.2-.1-1-.4-1.9-1.2-.7-.6-1.2-1.4-1.3-1.6-.1-.2 0-.4.1-.5l.4-.5c.1-.1.2-.3.2-.4.1-.2 0-.3 0-.4l-.7-1.7c-.2-.4-.4-.4-.5-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 1.9s.8 2.2.9 2.3c.1.2 1.6 2.5 3.8 3.4.5.2.9.4 1.2.4.5.2 1 .2 1.4.1.4-.1 1.4-.6 1.6-1.1.2-.5.2-1 .1-1.1-.1-.1-.2-.2-.4-.3Z'}
SOCIAL = [("GitHub","https://github.com/tahaamindev","@tahaamindev"),
 ("LinkedIn","https://www.linkedin.com/in/m-taha-amin/","m-taha-amin"),
 ("Instagram","https://www.instagram.com/m.tahaamin","@m.tahaamin"),
 ("TikTok","https://www.tiktok.com/@tahaamin504/","@tahaamin504"),
 ("Facebook","https://www.facebook.com/people/M-Taha-Amin/61593492703992/","M Taha Amin"),
 ("WhatsApp",WA,"Chat directly")]
NAV = [("about","About"),("education","Education"),("skills","Skills"),("projects","Projects"),("creative","Creative"),("hobbies","Hobbies"),("resume","Résumé")]

GH = "https://github.com/tahaamindev/"; IO = "https://tahaamindev.github.io/"
# Every feature below was checked against the project's source code.
PROJECTS = [
 dict(slug="t-attendie", name="T-Attendie", img="t-attendie", group="app", cat="Web app · PWA",
  summary="An installable attendance app that scans student QR codes and keeps records on the device.",
  overview="T-Attendie takes attendance from roll call to report in one place: add students, issue QR cards, scan them during a session and export the results.",
  features=[("QR scanning","Scans student cards with the camera, with a torch toggle, sound and vibration feedback, and manual marking."),("Student records","Add, edit and search students, with an optional photo for each."),("QR card generator","Creates cards and saves them as PNG, PDF or a single ZIP."),("History and reports","Past sessions can be reopened, corrected and exported."),("CSV export","Filter attendance by subject and date range."),("Backup and restore","Download all data as JSON and load it back later.")],
  how=["Data is stored in the browser with IndexedDB, so no server or account is needed.","A service worker caches the app files, which makes it installable.","html5-qrcode, jsPDF and JSZip handle scanning and file generation."],
  tech=["HTML","CSS","JavaScript","IndexedDB","PWA"], live=IO+"T-Attendie/", code=GH+"T-Attendie"),
 dict(slug="toolify", name="Toolify", img="toolify", group="app", cat="Tool library · Web app",
  summary="A cloud-synced library for saving, organising and reopening useful web tools.",
  overview="Toolify is a personal dashboard for the tools you don't want to lose. It adds notes, tasks, music, a clock and a PDF book viewer around the library. It is designed for desktop screens.",
  features=[("Personal library","Save tools with categories and favourites, then sort by name, date or recent use."),("Accounts and sync","Sign in to keep the same library across devices."),("Fast local cache","Reads come from the device while writes sync in the background."),("3D book viewer","Upload a PDF and read it as a page-turning book."),("Notes and tasks","Keep a to-do list next to your tools."),("Clock tools","Clock, stopwatch and timer with several themes.")],
  how=["Supabase provides authentication, database and file storage.","IndexedDB acts as an instant local cache with a queued background sync.","PDF.js and PageFlip render the book viewer."],
  tech=["HTML","CSS","JavaScript","Supabase","IndexedDB"], live=IO+"toolify/", code=GH+"toolify"),
 dict(slug="music", name="T Music", img="music", group="app", cat="Music web app",
  summary="A personal music player that builds playlists from YouTube links.",
  overview="T Music turns a pile of YouTube links into an organised library with playlists, a queue and keyboard control.",
  features=[("Add or bulk add","Paste one link or hundreds; duplicates and invalid links are skipped."),("Playlists and favourites","Group songs and mark the ones you replay."),("Editable queue","Drag to reorder or choose what plays next."),("Keyboard shortcuts","Play, seek, volume, shuffle and repeat without the mouse."),("Themes","Colour palettes plus a custom accent."),("Backups","Export and import the whole library.")],
  how=["Playback runs through the YouTube player.","The library is saved in the browser with localStorage.","The app is a single self-contained HTML file."],
  tech=["HTML","CSS","JavaScript","YouTube API"], live=IO+"music/", code=GH+"music"),
 dict(slug="aimz", name="AIMZ", img="aimz", group="shop", cat="E-commerce concept",
  summary="A luxury storefront concept with a black-and-gold visual system.",
  overview="AIMZ explores how a premium shop might feel. It is a front-end concept: products, counts and reviews are sample content and no real payments are taken.",
  features=[("Product discovery","Category tiles, featured items, new arrivals and best sellers."),("Product quick view","Inspect an item and set the quantity in a pop-up."),("Cart","Add, remove and review items."),("Wishlist","Save items for later."),("Sale countdown","A live timer for the flash-sale section."),("Feedback messages","Small notices confirm each action.")],
  how=["Product cards are rendered from data with JavaScript.","Cart and wishlist update the page instantly without reloading."],
  tech=["HTML","CSS","JavaScript"], live=IO+"AIMZ/", code=GH+"AIMZ"),
 dict(slug="jk-collection", name="JK Collection", img="jk-collection", group="shop", cat="E-commerce storefront",
  summary="A storefront where the cart turns into a WhatsApp order.",
  overview="JK Collection pairs an editorial landing page with a simple ordering flow suited to a small seller: no checkout system, just a clear order message on WhatsApp.",
  features=[("Product categories","Filter the catalogue by category."),("Shopping cart","Add items and see the running total."),("WhatsApp ordering","Send the order with a delivery address and note."),("Flash sale","A highlighted offer for visitors."),("Brand story","An About section introducing the shop."),("Contact details","Phone and email in one place.")],
  how=["Products and cart are handled entirely in JavaScript.","The order is passed to WhatsApp, so no server is required."],
  tech=["HTML","CSS","JavaScript"], live=IO+"JK-Collection/", code=GH+"JK-Collection"),
 dict(slug="wp-designer-lab", name="WP Designer Lab", img="wp-designer-lab", group="site", cat="Developer portfolio website",
  summary="A multi-page website for Umar Farooq's WordPress practice.",
  overview="WP Designer Lab presents a WordPress developer's services, selected work and contact options so that prospective clients can get in touch.",
  features=[("Seven main pages","Home, About, Services, Work, Pricing, FAQ and Contact."),("Case studies","Individual pages for selected websites."),("Enquiry options","Contact form and a WhatsApp shortcut."),("Legal pages","Privacy policy, terms and a custom 404."),("Responsive images","WebP with JPEG fallbacks."),("Easy editing","Contact details and prices kept in one config file.")],
  how=["A static site with no build step, hosted on GitHub Pages.","Design tokens are CSS variables, so the look can be changed in one place."],
  tech=["HTML","CSS","JavaScript"], live=IO+"wp-designer-lab/", code=GH+"wp-designer-lab"),
 dict(slug="tersynex", name="Tersynex Agency", img="tersynex", group="site", cat="Creative agency website",
  summary="The website for Tersynex, the creative studio I started in September 2026.",
  overview="Tersynex is an early-stage independent studio covering design, web and digital work. Its website explains the services and gives visitors a way to start a conversation.",
  features=[("Services","Branding, web, social, motion and strategy."),("Work by category","A portfolio layout organised by discipline."),("Pricing","Packages with clear scope."),("Team","The people behind the studio."),("FAQ","Answers to common questions."),("Contact","A direct route to start an enquiry.")],
  how=["A multi-page static site built with HTML, CSS and JavaScript.","Scroll-triggered motion uses IntersectionObserver."],
  tech=["HTML","CSS","JavaScript"], live="https://tersynex.github.io/agency/", code="https://github.com/Tersynex/agency"),
]
DIMS = {p["img"]:None for p in PROJECTS}
DIMS.update(json.loads((ROOT/"tools/dims.json").read_text()))

def icon(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON[n]}"/></svg>'
def ext(url, label, cls=""): return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>'
def head(eyebrow,title,aside="",tag="h2"):
    return f'<div class="heading"><div><p class="eyebrow">{eyebrow}</p><{tag}>{title}</{tag}></div>'+(f'<p class="aside">{aside}</p>' if aside else "")+'</div>'
def sec(body,cls="",attr=""): return f'<section class="section {cls}"{attr}><div class="wrap">{body}</div></section>'
def banner(eyebrow,title,text,crumb):
    return f'<section class="banner"><div class="wrap">{crumb}<p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p class="lead">{text}</p></div></section>'
def shot(p,r,eager=False,sizes="(max-width:760px) 92vw, 560px"):
    w,h=DIMS[p["img"]]; s=f'{r}images/projects/{p["img"]}'
    load='fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{s}-640.webp" srcset="{s}-640.webp 640w, {s}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{E(p["name"])} website screenshot" {load}>'
def card(p,r):
    return f'<article class="card project" data-group="{p["group"]}"><a href="{r}projects/{p["slug"]}.html"><div class="thumb">{shot(p,r)}</div><div class="card-body"><p class="eyebrow">{p["cat"]}</p><h3>{p["name"]}</h3><p>{p["summary"]}</p><span class="more">Read case study →</span></div></a></article>'
def cta(r):
    return sec(f'<div class="cta"><div><p class="eyebrow">Next step</p><h2>Good things start with a hello.</h2><p>Have an idea, a question or something to build? Send a message.</p></div><div class="actions"><a class="btn primary" href="{r}contact.html">Contact me</a>{ext(WA,"WhatsApp","btn")}</div></div>',"dark")

SITEMAP=[]
PERSON={"@type":"Person","@id":BASE+"#person","name":"Taha Amin","alternateName":"M Taha Amin",
 "url":BASE,"image":BASE+"images/main3-1122.webp","jobTitle":"Web Developer",
 "description":"Student, web developer, AI explorer and visual creator based in Islamabad, Pakistan.",
 "address":{"@type":"PostalAddress","addressLocality":"Islamabad","addressCountry":"PK"},
 "knowsAbout":["HTML","CSS","JavaScript","Responsive web design","UI design","Web animations","AI tools and agents","AI image creation","Visual design"],
 "sameAs":[u for n,u,_ in SOCIAL if n!="WhatsApp"],
 "contactPoint":{"@type":"ContactPoint","contactType":"General inquiries","url":WA}}
WEBSITE={"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":"Taha Amin Portfolio",
 "description":"Personal portfolio of Taha Amin: responsive web development, AI experiments and creative work.",
 "inLanguage":"en","publisher":{"@id":BASE+"#person"}}
DIMS_BY_IMG={p["img"]:(DIMS[p["img"]],f'{p["name"]} website screenshot') for p in PROJECTS}
DEFAULT_IMG=((1200,630),"Taha Amin portfolio preview with a monochrome portrait and developer title")

def img_meta(image):
    key=image.rsplit("/",1)[-1].rsplit(".",1)[0]
    if key=="main3-1122": return ((1122,1402),"Portrait of Taha Amin")
    return DIMS_BY_IMG.get(key,DEFAULT_IMG)

def page(path,title,desc,body,active="",ld=None,noindex=False,image="images/social-preview.jpg"):
    r = "/" if path=="404.html" else "../"*path.count("/")
    url = BASE + ("" if path=="index.html" else path)
    (dim,alt)=img_meta(image)
    img_url=BASE+image
    mime="image/webp" if image.endswith(".webp") else "image/jpeg"
    if not noindex: SITEMAP.append((url,path,image))
    cur=' aria-current="page"'
    nav=NAVBAR.format(r=r)
    if active:
        nav=nav.replace(f'href="{r}{active}.html"', f'href="{r}{active}.html"{cur}', 1)
    graph=[PERSON,WEBSITE]
    if path=="index.html":
        graph.append({"@type":"ProfilePage","@id":BASE+"#profilepage","url":BASE,
          "name":title,"description":desc,"inLanguage":"en",
          "isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#person"},
          "mainEntity":{"@id":BASE+"#person"},
          "primaryImageOfPage":{"@type":"ImageObject","url":img_url,"width":dim[0],"height":dim[1]}})
    if path not in("index.html","404.html"):
        crumbs=[("Home",BASE)]+([("Projects",BASE+"projects.html")] if path.startswith("projects/") else [])+[(title.split(" | ")[0],url)]
        bc={"@type":"BreadcrumbList","@id":url+"#breadcrumb","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs)]}
        graph.append({"@type":"WebPage","@id":url+"#webpage","url":url,"name":title,"description":desc,
          "inLanguage":"en","isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#person"},
          "primaryImageOfPage":{"@type":"ImageObject","url":img_url,"width":dim[0],"height":dim[1]},
          "breadcrumb":{"@id":url+"#breadcrumb"}})
        graph.append(bc)
    graph+=list(ld or [])
    ldj=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},separators=(",",":"))}</script>'
    robots=("noindex,follow,max-snippet:-1,max-video-preview:-1" if noindex
            else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1")
    hreflang="" if noindex else f'<link rel="alternate" hreflang="en" href="{url}">\n<link rel="alternate" hreflang="x-default" href="{url}">'
    pre='<link rel="preload" as="image" href="images/main3-1122.webp" imagesrcset="images/main3-560.webp 560w, images/main3-1122.webp 1122w" imagesizes="(max-width: 620px) 100vw, 57vw" type="image/webp" fetchpriority="high">' if path=="index.html" else ""
    foot="".join(f'<a href="{r}{k}.html">{v}</a>' for k,v in NAV+[("contact","Contact")])
    soc="".join(ext(u,icon(n)+f'<span>{n}</span>') for n,u,_ in SOCIAL)
    if path != "index.html":
        body = f'<div class="v2">\n{body}\n</div>'
    out=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<meta name="googlebot" content="{robots}">
<meta name="author" content="Taha Amin">
<meta name="theme-color" content="#0b0b0c">
<meta name="google-site-verification" content="UUZlx-FWwIVaNlmH-09lIXWAY1Qk2onSddf-4qUDwtg">
<link rel="canonical" href="{url}">
{hreflang}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Taha Amin">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img_url}">
<meta property="og:image:secure_url" content="{img_url}">
<meta property="og:image:type" content="{mime}">
<meta property="og:image:width" content="{dim[0]}">
<meta property="og:image:height" content="{dim[1]}">
<meta property="og:image:alt" content="{E(alt)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{img_url}">
<meta name="twitter:image:alt" content="{E(alt)}">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}favicon.ico" type="image/x-icon" sizes="48x48">
<link rel="icon" href="{r}favicon-48x48.png" type="image/png" sizes="48x48">
<link rel="icon" href="{r}favicon-96x96.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
{pre}
<link rel="stylesheet" href="{r}assets/site.css">
<script>document.documentElement.classList.add("js")</script>
<script src="{r}assets/site.js" defer></script>
{ldj}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{nav}
<main id="main">
{body}
</main>
<div class="v2"><footer class="footer"><div class="wrap">
<div class="foot-top"><div><a class="brand" href="{r}index.html"><span class="mono" aria-hidden="true">MTA</span><span>M Taha Amin</span></a><p>Built with curiosity in Islamabad.</p></div><nav aria-label="Footer">{foot}</nav></div>
<div class="foot-social">{soc}</div>
<div class="foot-bottom"><span>© {TODAY[:4]} M Taha Amin</span><a href="{r}privacy.html">Privacy</a><a href="#main">Back to top ↑</a></div>
</div></footer></div>
</body>
</html>
'''
    f=ROOT/path; f.parent.mkdir(exist_ok=True); f.write_text(out,encoding="utf-8")

# ---------- shared content ----------
ABOUT=["My interest in computers started around Grade 8. By Grade 9, I had made my first webpage, a small beginning that opened up a much bigger world.","Through Grades 9 and 10, I kept building pages, websites and web apps while learning HTML, CSS and JavaScript. Now, alongside my studies, I'm finding new ways to bring ideas to life on screen.","I'm drawn to the mix of logic and imagination: a well-made interface, a sketch taking shape, or a science project that makes you ask one more question."]
EDU=[("2026 – 2028","Currently studying","First Year, ICS (Computer Science)","KIPS College, G-9, Islamabad · FBISE",["Speeches at KIPS","HSSC expected in 2028","Goal: strong first-year marks"]),
 ("2024 – 2026","Completed","Matriculation, FBISE","IMCB G-9/4, Islamabad",["975 / 1100 marks","SSC-I: 460 / 510"]),
 ("2014 – 2024","Completed","Playgroup to Grade 8","United City School System, D-13, Islamabad",["Grade 8 (FDE): 616 / 700 marks","Class Monitor (Classes 2–6), Proctor (7), Head Proctor (8)","Stage performances, speeches and event hosting"]),
 ("Next","Future goal","BS Software Engineering","FAST University",["What I'm working toward: admission and completion"])]
SKILLS=[("HTML & CSS","Building","Page structure, layout and visual design.",["t-attendie","wp-designer-lab"]),("JavaScript","Practicing","Interactivity, data handling and browser APIs.",["toolify","music"]),("Responsive layouts","Building","Interfaces that adapt from phone to desktop.",["wp-designer-lab","tersynex"]),("UI & web design","Exploring","Distinctive visual systems with clear hierarchy.",["aimz","jk-collection"]),("Web animations","Practicing","Motion that supports the content.",["tersynex","aimz"])]
TOOLS=["Claude","ChatGPT","Gemini","Copilot","DeepSeek","Qwen","Kimi","Z.ai","Meta AI","Manus","NotebookLM","VS Code","Replit","Canva","CapCut","Flow"]
AI=["AI tools and agents","AI art and image creation","Cinematic visual experiments","Realistic visual experiments"]
HOBBY=[("Tinkering with hardware","Arduino and ESP32 experiments that blend electronics, code and problem-solving into hand-built science projects."),("Sketching & painting","A years-long practice of putting pen to paper, exploring form, light and imagination."),("Vibe coding","Small, moment-inspired projects where logic meets intuition and creativity leads."),("Travel & wonder","Discovering new places with no itinerary, just an interest in seeing more of the world.")]
BYSLUG={p["slug"]:p for p in PROJECTS}

def edu_html(items): return '<ol class="timeline">'+"".join(f'<li><span class="when">{a}</span><div class="card pad"><p class="eyebrow">{b}</p><h3>{c}</h3><p>{d}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in f)}</ul></div></li>' for a,b,c,d,f in items)+'</ol>'
def skills_html(r,used=True):
    rows=""
    for i,(n,s,d,u) in enumerate(SKILLS,1):
        links=("<p class='used'>Used in: "+" · ".join(f'<a href="{r}projects/{x}.html">{BYSLUG[x]["name"]}</a>' for x in u)+"</p>") if used else ""
        rows+=f'<div class="row"><span class="num">0{i}</span><div><h3>{n}</h3><p>{d}</p>{links}</div><span class="pill">{s}</span></div>'
    return f'<div class="rows">{rows}</div>'
def chips(x): return '<ul class="chips">'+"".join(f"<li>{i}</li>" for i in x)+'</ul>'
def grid(items,cls="two"): return f'<div class="grid {cls}">'+"".join(f'<article class="card pad"><h3>{a}</h3><p>{b}</p></article>' for a,b in items)+'</div>'
def crumb(r,*mid): return '<p class="crumbs">'+f'<a href="{r}index.html">Home</a>'+"".join(f' / <a href="{r}{u}">{n}</a>' for u,n in mid)+'</p>'

# ---------- home ----------
TOP=[("t-attendie","T-Attendie","Web app"),("toolify","Toolify","Tool library"),("music","T Music","Music app"),("aimz","AIMZ","E-commerce")]
top="".join(f'<li><a class="fact-project" href="projects/{s}.html"><img src="images/projects/{s}-640.webp" alt="{n} project screenshot" width="{DIMS[s][0]}" height="{DIMS[s][1]}" loading="lazy" decoding="async"><span><b>{n}</b>{k}</span></a></li>' for s,n,k in TOP)
home=HERO + f'''
<div class="v2">
<div class="facts"><div class="wrap"><p class="eyebrow">Top projects</p><ul class="fact-projects">{top}</ul></div></div>'''
home+=sec(head("01. About","Still curious.<br><span class='muted'>Always becoming.</span>")+f'<div class="split"><p class="big">{ABOUT[0]}</p><div><p>{ABOUT[1]}</p>{chips(["Curious","Ambitious","Creative"])}<a class="more" href="about.html">My story →</a></div></div>',"silver")
home+=sec(head("02. Selected projects","Made to be explored.","Real builds, each with its own case study.")+'<div class="grid two">'+"".join(card(p,"") for p in PROJECTS[:4])+'</div><p class="center"><a class="btn" href="projects.html">View all projects</a></p>')
home+=sec(head("03. Skills","Learning by doing.","No scores, just an honest snapshot.")+skills_html("",False)+'<a class="more" href="skills.html">Skills and tools →</a>',"silver")
home+=sec(head("04. Education","Grounded in learning.")+edu_html(EDU[:2])+'<a class="more" href="education.html">Full learning path →</a>')
home+=sec(head("05. Beyond the browser","Building Tersynex.","My independent studio, started in September 2026.")+f'<div class="split"><a class="frame" href="creative.html">{shot(BYSLUG["tersynex"],"")}</a><div><p class="big">Design, web and digital work under one name.</p><p>It is early days: I am developing its direction and first projects.</p><a class="more" href="creative.html">About Tersynex →</a></div></div>',"silver")
home+=sec(head("06. Hobbies","Creating &amp; exploring.")+grid(HOBBY,"four")+'<a class="more" href="hobbies.html">More about my interests →</a>')
home+=cta("")+"\n</div>"
page("index.html","Taha Amin | Web Developer Portfolio & AI Explorer","Portfolio of Taha Amin from Islamabad: websites and web apps built with HTML, CSS and JavaScript, project case studies and creative work.",home)

# ---------- section pages ----------
b=banner("About me","Still curious. Always becoming.","Student, web developer, AI explorer and visual creator based in Islamabad.",crumb(""))
b+=sec(head("My story","From one webpage to many.")+'<div class="prose">'+"".join(f"<p>{x}</p>" for x in ABOUT)+"<p>During first year I widened that interest into AI tools and AI agents, and I keep learning and experimenting.</p></div>","silver")
b+=sec(head("How I work","Three words.")+grid([("Curious","I build to find out how things work."),("Ambitious","My next goal is Software Engineering at FAST University."),("Creative","Code, sketching and visual experiments feed each other.")],"three"))+cta("")
page("about.html","About | Taha Amin","How Taha Amin went from a first webpage in Grade 9 to building web apps and exploring AI tools.",b,"about")

b=banner("Education","Grounded in learning.","An ongoing education, with a direction I'm working toward.",crumb(""))
b+=sec(head("Learning path","School to software.")+edu_html(EDU),"silver")+cta("")
page("education.html","Education | Taha Amin","Taha Amin's education: ICS at KIPS College, matriculation from IMCB G-9/4 and the goal of BS Software Engineering.",b,"education")

b=banner("Skills","Learning by doing.","Where my curiosity is right now, linked to projects where you can see it.",crumb(""))
b+=sec(head("Web development","Core skills.")+skills_html(""),"silver")
b+=sec(head("AI and creative","Experiments.")+chips(AI)+head("Toolkit","Tools I use.","Tools I use while learning and building, not endorsements.")+chips(TOOLS))+cta("")
page("skills.html","Skills & Tools | Taha Amin","Taha Amin's web development skills, AI and creative experiments and the tools used to learn and build.",b,"skills")

b=banner("Projects","Made to be explored.","Open a case study to see what each project does and how it works.",crumb(""))
filters="".join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k=="all" else "false"}">{v}</button>' for k,v in [("all","All"),("app","Web apps"),("shop","E-commerce"),("site","Websites")])
b+=sec(f'<div class="filters" role="group" aria-label="Filter projects">{filters}</div><div class="grid two">'+"".join(card(p,"") for p in PROJECTS)+f'</div><p class="center">More experiments live on {ext(GH[:-1],"GitHub")}.</p>',"silver")+cta("")
items=[{"@type":"ListItem","position":i,"url":BASE+f'projects/{p["slug"]}.html',"name":p["name"]} for i,p in enumerate(PROJECTS,1)]
page("projects.html","Projects & Case Studies | Taha Amin","Web apps, e-commerce concepts and websites by Taha Amin, each with a case study, live preview and source code.",b,"projects",ld=[{"@type":"ItemList","@id":BASE+"projects.html#list","name":"Taha Amin project case studies","itemListOrder":"https://schema.org/ItemListOrderAscending","numberOfItems":len(PROJECTS),"itemListElement":items}])

for i,p in enumerate(PROJECTS):
    prev,nxt=PROJECTS[i-1],PROJECTS[(i+1)%len(PROJECTS)]
    related=[q for q in PROJECTS if q["group"]==p["group"] and q["slug"]!=p["slug"]]
    b=banner(p["cat"],p["name"],p["summary"],crumb("../",("projects.html","Projects")))
    b+=sec(f'<div class="actions">{ext(p["live"],"Open live site ↗","btn primary")}{ext(p["code"],"View source ↗","btn")}</div><figure class="frame hero-shot">{shot(p,"../",True,"(max-width:1200px) 94vw, 1150px")}</figure>',"tight")
    b+=sec(f'<div class="split"><div>{head("Overview","What it is.")}<p class="big">{p["overview"]}</p></div><aside class="card pad"><h3>Project details</h3><p class="eyebrow">Type</p><p>{p["cat"]}</p><p class="eyebrow">Built with</p>{chips(p["tech"])}</aside></div>',"silver")
    b+=sec(head("Features","What it does.")+grid(p["features"],"three"))
    b+=sec(head("Under the hood","How it works.")+'<ul class="ticks big-list">'+"".join(f"<li>{x}</li>" for x in p["how"])+'</ul>',"silver")
    if related:
        b+=sec(head("Keep exploring","Related case studies.")+'<ul class="ticks big-list">'+"".join(f'<li><a href="{q["slug"]}.html"><b>{q["name"]}</b></a>: {q["summary"]}</li>' for q in related)+'</ul>',"silver")
    b+=sec(f'<nav class="pager" aria-label="More case studies"><a href="{prev["slug"]}.html"><span>← Previous</span><b>{prev["name"]}</b></a><a href="{nxt["slug"]}.html"><span>Next →</span><b>{nxt["name"]}</b></a></nav>',"tight")+cta("../")
    url=BASE+f'projects/{p["slug"]}.html'; shot_url=BASE+f'images/projects/{p["img"]}.webp'
    page(f'projects/{p["slug"]}.html',f'{p["name"]} Case Study | Taha Amin',p["summary"]+" Features, technology and live preview.",b,"projects",
      ld=[{"@type":"CreativeWork","@id":url+"#project","name":p["name"],"description":p["summary"],"url":url,
           "image":shot_url,"genre":p["cat"],"keywords":", ".join(p["tech"]),"inLanguage":"en",
           "sameAs":p["live"],"creator":{"@id":BASE+"#person"}}],image=f'images/projects/{p["img"]}.webp')

t=BYSLUG["tersynex"]
b=banner("Creative","Building Tersynex.","My independent studio, started in September 2026 and still in its early stages.",crumb(""))
b+=sec(f'<figure class="frame">{shot(t,"",True,"(max-width:1200px) 94vw, 1150px")}</figure><div class="actions">{ext(t["live"],"Visit Tersynex ↗","btn primary")}<a class="btn" href="projects/tersynex.html">Read the case study</a></div>',"silver")
b+=sec(head("What it covers","Studio disciplines.")+grid([("Brand & graphic design","Identity and visual material."),("Web & digital","Websites and interface design."),("AI visuals & motion","Image experiments, motion and video.")],"three")+head("Personal practice","AI and visual experiments.")+chips(AI))+cta("")
page("creative.html","Creative Work & Tersynex | Taha Amin","Tersynex, the independent creative studio started by Taha Amin, and his AI and visual experiments.",b,"creative")

b=banner("Hobbies and interests","Creating &amp; exploring.","Curiosity doesn't stop when the screen goes dark.",crumb(""))
b+=sec(head("Away from the browser","What keeps me curious.")+grid(HOBBY),"silver")+cta("")
page("hobbies.html","Hobbies & Interests | Taha Amin","Arduino and ESP32 experiments, sketching, painting, vibe coding and travel: Taha Amin's interests.",b,"hobbies")

soc="".join(ext(u,icon(n)+f'<span><b>{n}</b><small>{h}</small></span>',"card social") for n,u,h in SOCIAL)
b=banner("Contact","Say hello.","I'm always happy to connect, share what I'm learning or talk about a new idea.",crumb(""))
b+=sec(f'''<div class="split"><div>{head("Message","Write to me.")}<form class="form" id="wa-form" action="{WA}" method="get" target="_blank">
<label for="name">Your name</label><input id="name" autocomplete="name">
<label for="msg">Message</label><textarea id="msg" name="text" rows="5" required></textarea>
<button class="btn primary" type="submit">Send on WhatsApp</button><p class="note">This opens WhatsApp with your message ready. Nothing is stored on this website.</p></form></div>
<div>{head("Elsewhere","Find me online.")}<div class="socials">{soc}</div></div></div>''',"silver")
page("contact.html","Contact | Taha Amin","Contact Taha Amin in Islamabad by WhatsApp, GitHub, LinkedIn, Instagram, TikTok or Facebook. Ask about web development, projects or creative work.",b,"contact")

b=banner("Résumé","M Taha Amin","Web developer · AI explorer · Visual creator · Islamabad, Pakistan",crumb(""))
b+=sec(f'<div class="actions"><a class="btn primary" href="cv.pdf" download="Taha-Amin-CV.pdf">Download PDF CV</a><a class="btn" href="cv.pdf" target="_blank" rel="noopener">View PDF</a></div>{head("Profile","Summary.")}<p class="big">I build thoughtful websites, digital experiences and creative experiments, learning through real projects from responsive pages to installable web apps.</p>{head("Education","Learning path.")}{edu_html(EDU)}{head("Selected work","Projects.")}<ul class="ticks big-list">'+"".join(f'<li><a href="projects/{p["slug"]}.html"><b>{p["name"]}</b></a>: {p["summary"]}</li>' for p in PROJECTS)+f'</ul>{head("Toolkit","Skills and tools.")}{chips([s[0] for s in SKILLS]+TOOLS)}',"silver")+cta("")
page("resume.html","Résumé | Taha Amin","Résumé of Taha Amin: education at KIPS College and IMCB, web development projects, skills, tools and a downloadable PDF CV.",b,"resume")

b=banner("Privacy","Your privacy.","A short, plain explanation.",crumb(""))
b+=sec('<div class="prose"><p>This website sets no cookies and runs no analytics or advertising trackers.</p><p>The contact form does not save anything. It opens WhatsApp with the text you typed, and WhatsApp’s own privacy policy then applies.</p><p>The site is hosted on GitHub Pages, and GitHub may log technical details such as IP addresses. Links to other websites follow their own policies.</p></div>',"silver")
page("privacy.html","Privacy | Taha Amin","How this portfolio handles your information: no cookies, no analytics or ad trackers, and a WhatsApp contact form that saves nothing.",b)

page("404.html","Page not found | Taha Amin","The page you asked for does not exist.",banner("Error 404","Page not found.","The link may be old or mistyped.","")+sec('<div class="actions"><a class="btn primary" href="/index.html">Go home</a><a class="btn" href="/projects.html">See projects</a></div>',"silver"),noindex=True)

SITEMAP_IMAGES={
 "index.html":["images/main3-1122.webp"]+[f'images/projects/{p["img"]}.webp' for p in PROJECTS[:4]],
 "projects.html":[f'images/projects/{p["img"]}.webp' for p in PROJECTS],
 "creative.html":["images/projects/tersynex.webp"],
}
SITEMAP_IMAGES.update({f'projects/{p["slug"]}.html':[f'images/projects/{p["img"]}.webp'] for p in PROJECTS})
def seo_freq(path):
    if path=="index.html": return "weekly","1.0"
    if path=="projects.html": return "weekly","0.9"
    if path=="privacy.html": return "yearly","0.2"
    if path.startswith("projects/"): return "monthly","0.7"
    return "monthly","0.8"
rows=[]
for u,path,og in SITEMAP:
    freq,pri=seo_freq(path)
    imgs=SITEMAP_IMAGES.get(path,[og])
    image_xml="".join(f'    <image:image><image:loc>{BASE}{im}</image:loc><image:title>{E(img_meta(im)[1])}</image:title></image:image>\n' for im in imgs)
    rows.append(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{freq}</changefreq><priority>{pri}</priority>\n{image_xml}  </url>\n')
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+"".join(rows)+"</urlset>\n",encoding="utf-8")
print("built",len(SITEMAP)+1,"pages")
