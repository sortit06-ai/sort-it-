#!/usr/bin/env python3
"""Generate the Sort It site pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARK = '''<svg viewBox="0 0 48 40" fill="none" aria-hidden="true"><rect x="3" y="3" width="26" height="26" stroke="#B9A3CE" stroke-width="5"/><circle cx="40" cy="31" r="5.5" fill="#B9A3CE"/></svg>'''
LINKS = [("Work", "work.html"), ("Services", "services.html"), ("About", "about.html"), ("Contact", "contact.html")]
EMAIL = "hello@yourdomain.com"
PHONE = "+00 00000 00000"
CITY = "City, Country"

SERVICES = [
    ("Commercial & Brand Films", "Story-led films for launches, campaigns and brand worlds.", ["Concept", "Direction", "Post"]),
    ("Advertisement Shoots", "Fast, precise shoots built around one clear idea.", ["TVC", "Digital", "Cut-downs"]),
    ("Events & Aftermovies", "Coverage that carries the energy home.", ["Festivals", "Launches", "Aftermovies"]),
    ("Fashion & Editorial", "Image-making with a point of view.", ["Lookbooks", "Editorials", "Campaigns"]),
    ("Music Videos", "Visuals that give a record its face.", ["Music videos", "Visualisers", "Artist stills"]),
    ("Wedding Films & Photography", "Unhurried, honest, cinematic. Made to be revisited.", ["Films", "Photography", "Albums"]),
    ("Corporate Films", "Interviews and brand films with real people in them.", ["Interviews", "Culture films", "Explainers"]),
    ("Mini Documentaries & Shorts", "Small stories, carefully told.", ["Mini docs", "Shorts", "Festival cuts"]),
    ("Product & Promo", "Clean, tactile product imagery and motion.", ["Stills", "Motion", "E-commerce"]),
    ("Creative Direction", "The idea, the look and the plan before the camera rolls.", ["Concept", "Moodboards", "Shot lists"]),
]
PROJECTS = [
    ("Project Title 01", "Brand film — Client", "2026", "commercial", "845", "540"),
    ("Project Title 02", "Fashion editorial — Client", "2026", "fashion", "411", "560"),
    ("Project Title 03", "Music video — Artist", "2025", "music", "411", "560"),
    ("Project Title 04", "Event aftermovie — Festival", "2025", "events", "845", "540"),
]
WORK = [
    ("Project Title 01", "Brand film — Client", "2026", "commercial"),
    ("Project Title 02", "Fashion editorial — Client", "2025", "fashion"),
    ("Project Title 03", "Music video — Artist", "2025", "music"),
    ("Project Title 04", "Event aftermovie — Festival", "2025", "events"),
    ("Project Title 05", "Mini documentary", "2025", "documentary"),
    ("Project Title 06", "Wedding film", "2024", "weddings"),
]


def nav(active="", overlay=False, dark=False):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if name == active else ""}>{name}</a>'
        for name, href in LINKS
    )
    cls = "nav" + (" overlay" if overlay else "") + (" darkbar" if dark else "")
    return (
        f'<header class="{cls}"><div class="wrap">'
        f'<a class="logo" href="index.html" aria-label="Sort It home">{MARK}</a>'
        f'<nav class="links" aria-label="Main">{links}</nav>'
        f'<a class="btn nav-cta" href="contact.html">Start a project</a>'
        f'<button class="menu" type="button" aria-expanded="false">Menu</button>'
        f"</div></header>"
    )


FOOT = f'''<footer><div class="wrap"><div class="fcols">
<div><a class="logo" href="index.html" aria-label="Sort It home">{MARK}</a><p>We Sort your vision.</p></div>
<div><h4>Navigate</h4>{"".join(f'<a href="{h}">{n}</a>' for n, h in LINKS)}</div>
<div><h4>Follow</h4><a href="#">Instagram</a><a href="#">Vimeo</a><a href="#">YouTube</a><a href="#">LinkedIn</a></div>
<div><h4>Studio</h4><a href="mailto:{EMAIL}">{EMAIL}</a><p>{PHONE}</p><p>{CITY}</p></div>
</div><div class="base"><span>© 2026 Sort It. — Premium Creative Production House</span><span><a href="admin.html">Admin</a> · <a href="privacy.html">Privacy</a> · <a href="#top">Back to top</a></span></div></div></footer>'''


def page(fn, title, body, active="", overlay=False, dark=False, desc="Sort It turns ideas into films, photographs and live moments.", page_id=""):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500;700;800&family=Poppins:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body id="top"{f' data-page="{page_id}"' if page_id else ""}>
{nav(active, overlay, dark)}
<main>
{body}
</main>
{FOOT}
<dialog id="reel"><div class="dialog-in"><h2>Showreel<span class="dot"></span></h2><p>The reel file is not in this build yet. Replace this placeholder with the 2026 showreel when it is ready.</p><form method="dialog"><button class="btn inverse">Close</button></form></div></dialog>
<script src="assets/content.js"></script>
<script src="assets/site.js"></script>
</body>
</html>
'''
    (ROOT / fn).write_text(html, encoding="utf-8")


def eb(n, t):
    return f'<div class="eyebrow"><i>({n})</i><b>{t}</b></div>'


def ph(label, style=""):
    return f'<div class="ph" style="{style}"><span>{label}</span></div>'


def card(title, cat, year, w, h, key="", href="case-study.html", extra=""):
    data = f' data-cat="{key}"' if key else ""
    cls = f"card {extra}".strip()
    return (
        f'<a class="{cls}" href="{href}"{data}>{ph(f"Project still {w}×{h}", f"aspect-ratio:{w}/{h}")}'
        f'<div class="meta"><div class="t">{title}</div><div class="y">{year}</div></div>'
        f'<div class="meta-sub">{cat}</div></a>'
    )


def rows():
    items = []
    for i, (title, desc, _tags) in enumerate(SERVICES, 1):
        items.append(
            f'<a class="row" href="services.html"><span class="n">{i:02d}</span><h3>{title}</h3><p>{desc}</p><span class="arr">→</span></a>'
        )
    return '<div class="rows">' + "".join(items) + "</div>"


def cta():
    return '''<section class="cta"><div class="wrap"><hr class="rule"><h2 class="display" style="margin-top:48px">Let’s sort it<span class="dot"></span></h2><a class="btn accent" href="contact.html">Start a project</a></div></section>'''


home = f'''
<section class="hero" style="padding:0">{ph("Hero reel loop — muted autoplay, full-bleed 3:2 crop")}
<div class="in"><div class="wrap" style="width:100%">
<h1 class="display">We sort<br>your vision<span class="dot"></span></h1>
<div class="foot"><span>Premium creative production house</span><span>00:00:00:00 — Reel 2026</span><a class="btn outline" href="#reel" data-reel style="border-color:var(--cream);color:var(--cream)">Play reel</a></div>
</div></div></section>
<section><div class="wrap">{eb("01","About")}
<p class="lead offset desk-only">We are an independent production house. We turn ideas into films, photographs and live moments that hold attention and outlast the campaign.</p>
<p class="lead mob-only" style="margin-top:28px">We turn ideas into films, photographs and live moments that hold attention.</p>
</div></section>
<section style="padding-top:0"><div class="wrap">{eb("02","Selected work")}
<div class="work-head desk-only"><h2 class="h1">Selected work</h2><a class="btn outline" href="work.html">View all work</a></div>
<h2 class="h1 mob-only work-title">Work<span class="dot"></span></h2>
<div class="g2 home-work">{card(*PROJECTS[0][:3], PROJECTS[0][4], PROJECTS[0][5], extra="home-card")}{card(*PROJECTS[1][:3], PROJECTS[1][4], PROJECTS[1][5], extra="home-card")}</div>
<div class="g2 r home-work" style="margin-top:48px">{card(*PROJECTS[2][:3], PROJECTS[2][4], PROJECTS[2][5], extra="home-card")}{card(*PROJECTS[3][:3], PROJECTS[3][4], PROJECTS[3][5], extra="home-card desk-only")}</div>
<p class="mob-only" style="margin-top:36px"><a class="btn outline" href="work.html">View all work</a></p>
</div></section>
<section class="reel" style="padding:0">{ph("Showreel — full-bleed 16:9, click to play with sound")}<a class="btn inverse" href="#reel" data-reel>Play showreel — 01:30</a></section>
<section class="dark"><div class="wrap">{eb("03","Services")}<h2 class="h1 desk-only" style="margin-top:28px">Ten ways<br>to sort it<span class="dot"></span></h2>{rows()}</div></section>
<section><div class="wrap">{eb("04","Process")}<h2 class="h1" style="margin:28px 0 56px">Four frames.<br>One film<span class="dot"></span></h2>
<div class="g4">{"".join(f'<div class="step">{ph(f"Frame 0{i}","aspect-ratio:302/200")}<div class="n">0{i}</div><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate([("Brief","We listen first. One page, one goal, one decision-maker."),("Plan","Concept, look, shot list and schedule. Nothing left to chance."),("Shoot","A tight crew, a calm set, the right light."),("Cut","Edit, grade and sound — delivered for every screen it needs.")],1))}</div>
</div></section>
<section style="padding-top:0"><div class="wrap"><hr class="rule"><div style="padding-top:48px">{eb("05","Worked with")}</div><div class="logos" style="margin-top:40px">{"".join(f"<div>Client logo 0{i}</div>" for i in range(1,7))}</div></div></section>
{cta()}
'''
page("index.html", "Sort It | Premium Creative Production House", home, overlay=True)

cats = ["All", "Commercial", "Fashion", "Music", "Events", "Weddings", "Corporate", "Documentary"]
filters = "".join(
    f'<button class="tag" type="button" data-f="{"all" if c=="All" else c.lower()}" aria-pressed="{str(c=="All").lower()}">{c}</button>'
    for c in cats
)
work = f'''
<section style="padding-bottom:28px"><div class="wrap">{eb("02","Selected work")}<h1 class="display" style="margin:20px 0 40px">Work<span class="dot"></span></h1><div class="tags filters">{filters}</div></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="workgrid">{"".join(card(t,c,y,"628","420",k) for t,c,y,k in WORK)}</div>
<p id="empty" class="bs" hidden style="margin-top:40px">No projects in this category yet.</p>
<div style="text-align:center;margin-top:72px"><button class="btn outline" id="more" type="button">Load more</button></div></div></section>
'''
page("work.html", "Work | Sort It", work, "Work")

blocks = []
for i, (title, desc, tags) in enumerate(SERVICES, 1):
    chips = "".join(f'<span class="chip">{tag}</span>' for tag in tags)
    blocks.append(
        f'''<article class="svc{" flip" if i%2==0 else ""}"><div class="svc-copy">{eb(f"{i:02d}","Service")}<h2>{title}</h2><p>{desc}</p><div class="tags">{chips}</div></div>{ph("Service still — "+title)}</article>'''
    )
services = f'''
<section style="padding-bottom:20px"><div class="wrap">{eb("03","Services")}<h1 class="display" style="margin-top:18px">Services<span class="dot"></span></h1></div></section>
<section style="padding-top:0"><div class="wrap">{"".join(blocks)}</div></section>
'''
page("services.html", "Services | Sort It", services, "Services")

vals = [
    ("01", "Clarity", "One idea per project, said well. We cut what does not serve it."),
    ("02", "Craft", "Light, sound, edit and grade done by people who care about the last 5%."),
    ("03", "Calm", "A relaxed set makes honest footage. We run tight, never loud."),
]
crew = "".join(
    f'<div>{ph(f"Portrait 4:5 — Name {i}","aspect-ratio:302/380")}<div style="margin-top:16px;font:700 28px/1.1 Red Hat Display,sans-serif">Name Surname</div><div class="label" style="color:var(--mute);margin-top:8px">Role — Director / DOP / Editor</div></div>'
    for i in range(1, 5)
)
about = f'''
<section style="padding-bottom:0"><div class="wrap">{eb("04","About")}<h1 class="display" style="margin:18px 0 48px">We are<br>Sort it<span class="dot"></span></h1>
<p class="lead offset">We started with a simple belief: most ideas never fail, they just never get properly made. We exist to make them properly. Every project gets a clear plan, a calm set and an edit that earns its runtime.</p></div></section>
<section class="reel" style="padding:0;height:clamp(280px,46vw,680px);margin-top:clamp(48px,7vw,100px)">{ph("Studio / crew on set — full-bleed 21:9")}</section>
<section><div class="wrap">{eb("05","What we hold to")}<div class="g3" style="margin-top:36px">{"".join(f'<div style="border-top:1px solid var(--ink);padding-top:22px"><div class="label" style="color:var(--mute)">{n}</div><h2 class="h1" style="font-size:clamp(42px,5vw,72px);margin:10px 0 14px;text-transform:none">{t}</h2><p class="bs" style="max-width:340px">{d}</p></div>' for n,t,d in vals)}</div></div></section>
<section style="padding-top:0"><div class="wrap">{eb("06","The crew")}<div class="g4" style="margin-top:32px">{crew}</div></div></section>
{cta()}
'''
page("about.html", "About | Sort It", about, "About")

svc_chips = ["Brand film", "Ad shoot", "Event", "Fashion", "Music video", "Wedding", "Corporate", "Documentary", "Product", "Creative direction"]
budgets = ["Under 1L", "1–3L", "3–10L", "10L +", "Not sure yet"]
contact = f'''
<section><div class="wrap">{eb("05","Contact")}<h1 class="h1" style="margin:18px 0 48px;max-width:1100px">Tell us what<br>needs sorting<span class="dot"></span></h1>
<div class="two"><form id="f" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="edb4cd4c-ee86-4233-9e72-cfcb195cd08d">
<input type="hidden" name="subject" value="New booking request">
<input type="hidden" name="Services"><input type="hidden" name="Budget">
<label class="field"><span class="label">Name</span><input name="name" placeholder="Your name" required autocomplete="name"></label>
<label class="field"><span class="label">Phone</span><input name="Phone" type="tel" placeholder="+00 00000 00000" required autocomplete="tel"></label>
<label class="field"><span class="label">Email</span><input name="email" type="email" placeholder="you@company.com" autocomplete="email"></label>
<label class="field"><span class="label">Company / project</span><input name="Company" placeholder="Optional"></label>
<div class="field"><span class="label">What are we sorting?</span><div class="tags" id="svc">{"".join(f'<button type="button" class="tag" aria-pressed="false">{x}</button>' for x in svc_chips)}</div></div>
<div class="field"><span class="label">Budget range</span><div class="tags" id="bud">{"".join(f'<button type="button" class="tag" aria-pressed="false">{x}</button>' for x in budgets)}</div></div>
<label class="field"><span class="label">The brief</span><textarea name="message" required placeholder="Tell us the idea, the date, the audience."></textarea></label>
<p id="err" role="alert" hidden></p>
<div style="margin-top:36px"><button class="btn" id="btn" type="submit">Send brief</button></div>
</form>
<aside>{ph("Studio / portrait still","aspect-ratio:411/300")}
<div class="info" style="margin-top:28px">
<div><span class="label">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div><span class="label">Phone</span><a href="tel:+000000000000">{PHONE}</a></div>
<div><span class="label">Studio</span><p>{CITY}</p></div>
<div><span class="label">Social</span><p>Instagram · Vimeo · YouTube · LinkedIn</p></div>
</div><p class="bs">Typical reply: within 24 hours.</p></aside></div></div></section>
'''
page("contact.html", "Contact | Sort It", contact, "Contact", desc="Tell Sort It what needs sorting. Send a brief and the studio replies within 24 hours.")

case = f'''
<section class="case-hero"><div class="wrap"><h1 class="display">Project<br>title<span class="dot"></span></h1></div></section>
<section class="reel" style="padding:0;height:clamp(280px,42vw,640px)">{ph("Hero still — 3:2 full-bleed")}</section>
<section><div class="wrap"><div class="facts">
<div><div class="label">Client</div><strong>Client name</strong></div>
<div><div class="label">Year</div><strong>2026</strong></div>
<div><div class="label">Role</div><strong>Direction, Production</strong></div>
<div><div class="label">Services</div><strong>Brand film, Stills</strong></div>
</div>
<div style="margin-top:72px">{eb("01","The brief")}<p class="lead offset" style="margin-top:18px">One paragraph on the problem, the idea and what we made. Written like a headline, not a case-study template.</p></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="gallery">
<div class="ph wide"><span>Film still — full-bleed 16:9</span></div>
<div class="pair">{ph("Still 3:2","aspect-ratio:3/2")}{ph("Still 3:2","aspect-ratio:3/2")}</div>
<div class="pair split">{ph("Still 3:2","aspect-ratio:3/2")}{ph("Still 4:5","aspect-ratio:4/5")}</div>
</div>
<blockquote class="quote" style="margin-top:72px">“A client line that says what working together was actually like.”</blockquote>
<p class="label" style="color:var(--mute);margin-top:18px">Name, role — Client</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><hr class="rule"><div class="credits" style="padding-top:36px">{eb("02","Credits")}
<div><p>Director — Name</p><p>DOP — Name</p><p>Editor — Name</p><p>Colour — Name</p></div>
<div><p>Producer — Name</p><p>Sound — Name</p><p>Music — Name</p><p>Agency — Name</p></div>
</div></div></section>
<a class="next" href="case-study.html">{ph("Next project still")}<div class="wrap"><div class="label">Next</div><h2 class="display" style="margin-top:12px">Project two</h2></div></a>
'''
page("case-study.html", "Project title | Sort It", case, "Work", overlay=True)

page("404.html", "Page not found | Sort It", f'''
<section class="page-404"><div class="wrap">{eb("404","Page not found")}
<h1 class="display" style="margin-top:18px">404<span class="dot"></span></h1>
<p class="miss">This frame did not make the cut. The page you wanted has moved, or never existed.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="index.html">Back to home</a><a class="btn outline" href="work.html">See our work</a></div>
</div></section>
''')

legal = [
    ("01", "What we collect"),
    ("02", "How we use it"),
    ("03", "Cookies and analytics"),
    ("04", "Who we share it with"),
    ("05", "How long we keep it"),
    ("06", "Your rights"),
    ("07", "Contact"),
]
privacy = f'''
<section><div class="wrap">{eb("06","Privacy")}<h1 class="display" style="margin:16px 0 18px">Privacy<span class="dot"></span></h1>
<p class="label" style="color:var(--mute)">Last updated: DD Month YYYY</p>
<div class="privacy-layout"><nav aria-label="On this page"><div class="label" style="color:var(--mute);margin-bottom:8px">On this page</div>
{"".join(f'<a href="#s{n}">{n} {title}</a>' for n, title in legal)}</nav>
<div class="legal">{"".join(f'<section id="s{n}">{eb(n,"Section")}<h2>{title}</h2><p class="bs">Placeholder. Replace with legal copy that has been reviewed before launch.</p></section>' for n, title in legal)}
<p class="note-bar">Legal copy must be supplied and reviewed. None is written here.</p>
</div></div></div></section>
'''
page("privacy.html", "Privacy | Sort It", privacy)

thanks = '''
<section class="thanks"><div class="wrap">
<div class="eyebrow"><i>(07)</i><b>Brief sent</b></div>
<h1 class="display" id="thanks-title" tabindex="-1" style="margin:18px 0 24px">Brief<br>received<span class="dot"></span></h1>
<div class="thanks-lead"><p class="bl" style="max-width:460px">Thanks. We read every brief the same day and reply within 24 hours.</p>
<div class="thanks-actions"><a class="btn inverse" href="index.html">Back to home</a><a class="btn oinv" href="work.html">See our work</a></div></div>
<div class="steps">
<div><div class="label">01</div><h2>We read it</h2><p>A producer reads your brief the same day.</p></div>
<div><div class="label">02</div><h2>We reply</h2><p>A call or a written reply within 24 hours.</p></div>
<div><div class="label">03</div><h2>We plan</h2><p>Scope, schedule and a first look at the idea.</p></div>
</div></div></section>
'''
page("thank-you.html", "Brief received | Sort It", thanks, dark=True, page_id="thanks")

print("built", len(list(ROOT.glob("*.html"))), "html files")
