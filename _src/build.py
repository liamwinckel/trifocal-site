#!/usr/bin/env python3
"""Builds every page of trifocalmedia.com from one header, one footer and the copy below.

Run from the site folder:  python3 _src/build.py
Edit copy here, run it again, and commit the regenerated .html files.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "support@trifocalmedia.com"
PHONE = "613-434-0590"
PHONE_TEL = "+16134340590"
SITE = "https://www.trifocalmedia.com"
BOOK = "/consultation/"
FONTS = ("https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..600"
         "&family=JetBrains+Mono:wght@500&display=swap")

e = html.escape

LOGO = ('<svg viewBox="44 70 212 180" aria-hidden="true"><path d="M48 75h204l-20 43h-87v127h-45V118H48z"/>'
        '<path d="M158 132h72l-18 33h-9v80h-45z"/></svg>')
PLAY = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9.5-5.5z"/></svg>'

# ---------------------------------------------------------------- films
# id: (client or title, what it is, shape, runtime)
FILMS = {
    "81a356e9": ("Fulford Academy", "School film", "wide", "1:28"),
    "99eb98d7": ("Glam Detailing", "Mobile detailing promo", "wide", "0:58"),
    "0c7c7dc4": ("Your Home Sold Guaranteed Realty", "Event film", "wide", "0:50"),
    "14fc2fe8": ("Twilight Technologies", "App launch video", "wide", "1:22"),
    "37d40b8d": ("Twilight Technologies", "Feature explainer", "wide", "0:39"),
    "654c072f": ("Dynasty Trades in 5", "Podcast highlights", "wide", "0:55"),
    "4516ee38": ("Trifocal Media", "Our own services reel", "wide", "0:29"),
    "f05ef31c": ("Capital Barber Shop", "Vertical reel", "tall", "0:30"),
    "4f3fcfde": ("Canadian BBQ Boys", "Grill-cleaning reel", "tall", "0:30"),
    "200c955c": ("Canadian BBQ Boys", "Promo-code ad", "tall", "0:36"),
    "ac870aaa": ("Race day", "Motorsport reel", "tall", "0:53"),
    "bf5150f4": ("Complex Claims Restoration", "Vertical ad", "tall", "1:13"),
    "055b96c2": ("Cocktail recipe", "Drinks reel", "tall", "0:24"),
    "e3db6bb8": ("Book trailer", "Motion graphics", "tall", "0:26"),
    "5e4bee64": ("Twilight Technologies", "Vertical app ad", "tall", "1:27"),
}
FULL = {  # the full-length files already in assets/video
    k: f"/assets/video/{n}" for k, n in (
        (f.split("-")[0], f) for f in os.listdir(os.path.join(ROOT, "assets/video")) if f.endswith(".mp4"))
}


def film(fid, lazy=True):
    who, what, shape, dur = FILMS[fid]
    ratio = "16:9" if shape == "wide" else "9:16"
    label = f"Play {who}, {what.lower()}, {dur}"
    return f'''<article class="film{' film--tall' if shape == 'tall' else ''}">
  <button class="film__frame" type="button" data-film="{FULL[fid]}" data-preview="/assets/media/{fid}-preview.mp4" aria-label="{e(label)}">
    <img src="/assets/media/{fid}.jpg" alt=""{' loading="lazy"' if lazy else ''} decoding="async">
    <span class="film__play">{PLAY} Play</span>
  </button>
  <div class="film__meta"><div><strong>{e(who)}</strong><span class="what">{e(what)}</span></div><span class="mono">{ratio} · {dur}</span></div>
</article>'''


def films(ids, lazy=True):
    return '<div class="films">' + "\n".join(film(i, lazy) for i in ids) + "</div>"


# ---------------------------------------------------------------- services
SERVICES = {
    "production": dict(
        group="Make", name="Video production",
        line="Brand films, ads, promos and reels, shot in 4K and cut for every platform.",
        h1="Video production for brands that need to be seen",
        lead="We plan the shoot, film it in 4K with drones and stabilizers, and edit it with sound design, motion graphics and a full colour grade.",
        pic="glam-drone", films=["81a356e9", "99eb98d7", "f05ef31c", "ac870aaa"],
        steps=[
            ("Concept", "We start with your goals and your audience, then write the plan: what we film, where, and what the finished video has to do."),
            ("Filming", "We shoot in 4K with drones and motorized stabilizers, so the footage moves and holds up on a big screen."),
            ("Editing", "We pick the best takes, then add sound design, custom motion graphics and a colour grade."),
            ("Delivery", "You get a version for every place it will run: vertical for Reels and TikTok, wide for YouTube and the web, cut-downs for ads."),
        ]),
    "design": dict(
        group="Make", name="Graphic design",
        line="Logos, brand kits, social graphics and print, in a look that is yours.",
        h1="Graphic design and branding",
        lead="Logos, colours, type and templates that make every post, ad and printed piece look like it came from the same business.",
        pic="realty-cheque", films=["4516ee38", "e3db6bb8"],
        steps=[
            ("Brainstorming", "We learn what your business stands for, who buys from you and what the design has to say."),
            ("Styling", "We set the colours, fonts and kind of imagery your brand will use everywhere."),
            ("Concepts", "You see first designs early and tell us what works. We go back and forth until it is right."),
            ("Fine tuning", "We finish every detail and hand over files ready for screens and for print."),
        ]),
    "marketing": dict(
        group="Grow", name="Marketing",
        line="Ads, SEO and email campaigns, measured and adjusted every month.",
        h1="Digital marketing that is measured every month",
        lead="We set the goal, run the campaigns across search, social and email, and report what each dollar brought back.",
        pic="realty-team", films=["0c7c7dc4", "200c955c", "bf5150f4"],
        steps=[
            ("Development", "We define your audience and goals, research your competitors and find leads with AI tools."),
            ("Implementation", "We run the campaigns: search engine optimization, pay-per-click ads, social media ads and email."),
            ("Analysis", "We track website traffic, conversion rates and engagement, so you see what is working."),
            ("Optimization", "We move budget to what works, test new ideas and repeat."),
        ]),
    "management": dict(
        group="Grow", name="Social media management",
        line="We plan, post, reply to comments and report on your accounts.",
        h1="Social media management, done for you",
        lead="We plan the content, make it, post it on schedule, answer comments and messages, and tell you each month what grew.",
        pic="barber-cut", films=["f05ef31c", "4f3fcfde", "055b96c2", "654c072f"],
        steps=[
            ("Strategy", "We agree on goals, audience and message, and how your social accounts fit your wider marketing."),
            ("Curation", "We make the posts: captions, graphics and video for each platform, in one consistent voice."),
            ("Engagement", "We watch comments, messages and mentions and reply quickly, so followers become customers."),
            ("Optimization", "We track engagement, reach and conversions and change the plan when the numbers say so."),
        ]),
    "development": dict(
        group="Build", name="Websites",
        line="Custom websites, built, hosted and kept running for you.",
        h1="Websites, designed, built and hosted",
        lead="We design and code a fast site that works on every phone, host it for you, and can add an AI chat assistant that answers customers and collects leads.",
        pic=None, films=["14fc2fe8", "37d40b8d"],
        steps=[
            ("Ideation", "We work out what the site is for, who will use it and what it has to do."),
            ("Design", "We design every page for the visitor first: clear, quick to use and true to your brand."),
            ("Coding", "We build it to load fast on every device and browser, with an AI chat assistant if you want one."),
            ("Launching", "We test everything and put it live on our hosting. All you bring is the domain."),
        ]),
    "automation": dict(
        group="Build", name="AI automation",
        line="AI that answers emails, sorts paperwork and posts for you.",
        h1="AI automation for small businesses",
        lead="We find the repeat work in your week, such as emails, bookkeeping and social posting, and set up AI tools to handle it.",
        pic=None, films=["5e4bee64", "37d40b8d"],
        steps=[
            ("Outlining", "We look at your business and list where AI saves time: emails, accounting, social media and more."),
            ("Configuration", "We clean and organize the data the tools will rely on, so their answers are right."),
            ("Programming", "We build the automations, from customer service chat to reports that flag what needs attention."),
            ("Integration", "We connect them to the tools you already use and train your team to work with them."),
        ]),
}
GROUPS = [("V1", "Make", "We shoot, edit and design."),
          ("V2", "Grow", "We put it in front of people."),
          ("V3", "Build", "We build the tools around it.")]


# ---------------------------------------------------------------- shell
def head(title, desc, path, image="/assets/media/reel-wide.jpg?v=2", extra="", body=""):
    return f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f0e0d">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/tf.css">
<script src="/assets/tf.js" defer></script>
{extra}</head>
<body{f' class="{body}"' if body else ''}>
'''


NAV_ITEMS = [("Work", "/our-work/"), ("Services", "/services/"), ("About", "/company/"), ("Contact", "/contact/")]


def nav(path):
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{h}"{cur if path.startswith(h) else ""}>{n}</a>' for n, h in NAV_ITEMS)
    sheet = "".join(f'<a href="{h}">{n}</a>' for n, h in [("Home", "/")] + NAV_ITEMS)
    return f'''<header class="nav"><div class="wrap">
  <a class="skip-link" href="#top">Skip to content</a>
  <a class="logo" href="/" aria-label="Trifocal Media, home">{LOGO}<span>Trifocal Media</span></a>
  <nav class="nav__links" aria-label="Main">{links}</nav>
  <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="sheet" aria-label="Menu"><span></span></button>
  <a class="btn btn--rec" href="{BOOK}"><span class="dot" aria-hidden="true"></span>Book a free call</a>
</div></header>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="sheet__top"><a class="logo" href="/">{LOGO}<span>Trifocal Media</span></a><button class="sheet__close" type="button" aria-label="Close menu">&times;</button></div>
  <nav aria-label="Menu">{sheet}</nav>
  <a class="btn btn--rec" href="{BOOK}"><span class="dot" aria-hidden="true"></span>Book a free call</a>
</div>
'''


def closing(h2="Book a free 30-minute call", line="Tell us what you’re making and where it needs to show up. We’ll tell you what it takes to shoot it, post it and grow it."):
    svc = "".join(f'<li><a class="link" href="/{k}/">{s["name"]}</a></li>' for k, s in SERVICES.items())
    return f'''<footer class="closing" id="contact-footer"><div class="wrap">
  <div class="closing__cta">
    <h2>{e(h2)}</h2>
    <p>{e(line)}</p>
    <div class="btn-row on-dark"><a class="btn btn--rec" href="{BOOK}"><span class="dot" aria-hidden="true"></span>Book a free call</a></div>
  </div>
  <div class="closing__cols">
    <div class="contact"><h3>Reach us</h3><ul>
      <li><a class="link" href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><a class="link" href="tel:{PHONE_TEL}">{PHONE}</a></li>
      <li style="color:var(--night-muted)">Ottawa, Ontario</li></ul></div>
    <div><h3>Services</h3><ul>{svc}</ul></div>
    <div><h3>Studio</h3><ul><li><a class="link" href="/our-work/">Work</a></li><li><a class="link" href="/company/">About</a></li><li><a class="link" href="/careers/">Careers</a></li><li><a class="link" href="/contact/">Contact</a></li></ul></div>
    <div><h3>Start</h3><ul><li><a class="link" href="{BOOK}">Book a call</a></li><li><a class="link" href="/contact/">Request a quote</a></li></ul></div>
  </div>
  <div class="closing__legal"><span>© <span data-year>2026</span> Trifocal Media. Ottawa, Canada.</span><span>Every film and photo on this site is our own work.</span></div>
</div></footer>
</body>
</html>
'''


def write(path, body):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(body)
    print("wrote", os.path.relpath(out, ROOT))


def redirect(path, to):
    write(path, f'<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>Trifocal Media</title>'
                f'<meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{SITE}{to}">'
                f'</head><body><a href="{to}">Continue</a></body></html>\n')


def page_hero(tag, h1, lead, buttons=True, extra=""):
    btns = (f'<div class="btn-row"><a class="btn btn--rec" href="{BOOK}"><span class="dot" aria-hidden="true"></span>Book a free call</a>'
            f'<a class="btn btn--line" href="/our-work/">Watch the work</a></div>') if buttons else ""
    return f'''<section class="page-hero"><div class="wrap enter">
  <span class="tag">{e(tag)}</span>
  <h1>{e(h1)}</h1>
  <p class="lead">{e(lead)}</p>
  {btns}{extra}
</div></section>'''


# ---------------------------------------------------------------- home
CUTS_WIDE = [[0, 2.6, "Fulford Academy"], [2.6, 6.6, "Glam Detailing"], [6.6, 8.8, "Fulford Academy"],
             [8.8, 10.6, "Glam Detailing"], [10.6, 12.8, "Your Home Sold Guaranteed Realty"],
             [12.8, 15.4, "Fulford Academy"], [15.4, 99, "Glam Detailing"]]
CUTS_TALL = [[0, 2.2, "Capital Barber Shop"], [2.2, 4.4, "Race-day reel"], [4.4, 6.4, "Canadian BBQ Boys"],
             [6.4, 8.4, "Capital Barber Shop"], [8.4, 10.4, "Canadian BBQ Boys"], [10.4, 12.6, "Race-day reel"],
             [12.6, 14.8, "Canadian BBQ Boys"], [14.8, 99, "Capital Barber Shop"]]
CLIENTS = ["Pearson Education", "CHEO", "Ontario Telemedicine Network", "J. J. McCullough", "Fulford Academy",
           "Twilight Technologies", "Glam Detailing", "Canadian BBQ Boys", "Capital Barber Shop", "Phoenix Drones",
           "Dynasty Trades in 5", "AF Sports", "Narr8", "Elite Value Sports", "Grad Concepts", "The Heron Method",
           "Complex Claims Restoration", "Your Home Sold Guaranteed Realty"]


def home():
    """The home page: a camera flies forward through the business, one chapter per stop (assets/fly.js)."""
    def el(s, x, y, z, inner, cls="", attrs=""):
        return f'<div class="el{(" " + cls) if cls else ""}" data-s="{s}" data-x="{x}" data-y="{y}" data-z="{z}"{attrs}>{inner}</div>\n'

    def vid(fid):
        return f'<video src="/assets/media/{fid}-preview.mp4" poster="/assets/media/{fid}.jpg" muted loop playsinline preload="none" aria-hidden="true"></video>'

    def chip(label, text):
        return f'<div class="chip"><span class="mono">{label}</span>{e(text)}</div>'

    w = ""
    # 0 intro
    w += el(0, 0, 2, -1000, '<div class="shot" style="width:min(2200px,170vw);aspect-ratio:16/9;opacity:.42;border-radius:28px"><video src="/assets/media/reel-wide.mp4?v=2" poster="/assets/media/reel-wide.jpg?v=2" muted loop playsinline aria-hidden="true"></video></div>', "backdrop")
    w += el(0, 0, 0, 0, '<span class="mono kick">Trifocal Media · Ottawa · since 2018</span><h1 class="disp">Your whole marketing department.</h1>'
            '<p class="lead">Video, design, social, ads, websites and automation from one team, for businesses across North America. Scroll to fly through the house.</p>', "txt")
    # 1 make
    w += el(1, 0, 0, 0, '<span class="mono kick">01 · Production and design</span><h2 class="disp">We <em>make</em> it.</h2>'
            '<p class="lead">Brand films, ads and reels shot in 4K with drones and stabilizers. Logos and brand kits to match.</p>'
            '<p class="lead" style="margin-top:10px"><a class="link" href="/production/">Video production</a> · <a class="link" href="/design/">Graphic design</a></p>', "txt")
    w += el(1, -34, -22, -300, '<div class="shot" style="width:clamp(220px,24vw,380px);aspect-ratio:3/2"><img src="/assets/media/glam-drone.jpg" alt="Aerial shot of a Glam Detailing job"></div>')
    w += el(1, 33, -18, -500, f'<div class="shot" style="width:clamp(240px,28vw,440px);aspect-ratio:16/9">{vid("81a356e9")}</div>')
    w += el(1, -30, 26, -450, '<div class="shot" style="width:clamp(160px,15vw,240px);aspect-ratio:4/5"><img src="/assets/media/bbq-portrait.jpg" alt="Canadian BBQ Boys on a shoot"></div>')
    w += el(1, 31, 25, -250, '<div class="shot" style="width:clamp(200px,20vw,320px);aspect-ratio:3/2"><img src="/assets/media/realty-cheque.jpg" alt="Your Home Sold Guaranteed Realty event"></div>')
    # 2 post
    w += el(2, 0, -31, 0, '<span class="mono kick">02 · Social media</span><h2 class="disp">We <em>post</em> it.</h2>'
            '<p class="lead" style="margin-top:10px"><a class="link" href="/management/">Social media management</a></p>', "txt")
    w += el(2, -22, 10, -350, f'<div class="phone">{vid("f05ef31c")}</div>')
    w += el(2, 0, 14, -150, f'<div class="phone">{vid("4f3fcfde")}</div>')
    w += el(2, 22, 10, -350, f'<div class="phone">{vid("ac870aaa")}</div>')
    w += el(2, -27, -14, -60, chip("Scheduled", "One shoot becomes a month of posts for Instagram, TikTok and YouTube Shorts."))
    w += el(2, 36, 33, -160, chip("Replied", "Comments and messages answered in your voice."))
    # 3 grow
    w += el(3, 0, -27, 0, '<span class="mono kick">03 · Ads and marketing</span><h2 class="disp">We <em>grow</em> it.</h2>'
            '<p class="lead">Paid social, search, SEO and email. We read the numbers every month and move the money to what works.</p>'
            '<p class="lead" style="margin-top:10px"><a class="link" href="/marketing/">Marketing and ads</a></p>', "txt")
    w += el(3, -24, 17, -300, f'<div class="ad"><div class="hd"><i></i><div>Canadian BBQ Boys<small>Sponsored</small></div></div><div class="im">{vid("200c955c")}</div><div class="ft">Promo code CANADIANBBQ<b>Book now</b></div></div>')
    w += el(3, 24, 19, -420, '<div class="ad"><div class="hd"><i style="background:#2f6f5e"></i><div>Your business<small>Sponsored</small></div></div><div class="im"><img src="/assets/media/realty-team.jpg" alt=""></div><div class="ft">Your offer, in front of buyers<b>Book now</b></div></div>')
    # 4 build
    w += el(4, 0, -32, 0, '<span class="mono kick">04 · Websites</span><h2 class="disp">We <em>build</em> it.</h2>', "txt")
    w += el(4, 0, 8, -300, '<div class="browser"><div class="bar"><i></i><i></i><i></i><span>trifocalmedia.com</span></div><div class="vp"><video src="/assets/media/reel-wide.mp4?v=2" poster="/assets/media/reel-wide.jpg?v=2" muted loop playsinline preload="none" aria-hidden="true"></video><div class="h">Built, hosted and kept running.</div></div></div>')
    w += el(4, -38, 24, -600, chip("Hosting", "We host it and keep it fast. You bring the domain."))
    w += el(4, 38, -10, -700, '<div class="chip"><span class="mono">AI assistant</span>Answers questions and collects leads while you’re busy. <a class="link" href="/development/">Websites</a></div>')
    # 5 automate
    w += el(5, 0, 0, 0, '<span class="mono kick">05 · Automation</span><h2 class="disp">Then it <em>runs itself.</em></h2>'
            '<p class="lead">AI that answers emails, sorts paperwork and posts on schedule, set up and looked after by us.</p>'
            '<p class="lead" style="margin-top:10px"><a class="link" href="/automation/">AI automation</a></p>', "txt")
    w += el(5, -30, -26, -300, chip("Email", "Replies to common questions drafted for you to approve."))
    w += el(5, 32, -22, -500, chip("Bookkeeping", "Receipts sorted into expenses, with the sales tax split out."))
    w += el(5, -28, 28, -650, chip("Calendar", "New bookings added to your schedule automatically."))
    w += el(5, 30, 26, -250, chip("Social", "Next week’s posts queued across every platform."))
    # 6 clients fly past, then the call to book
    for n, x, y, z in [("Pearson Education", -26, -20, 1900), ("CHEO", 27, -16, 1600), ("Fulford Academy", -28, 18, 1300),
                       ("Ontario Telemedicine Network", 22, 22, 1000), ("Twilight Technologies", -20, -26, 700), ("Capital Barber Shop", 24, -24, 400)]:
        w += el(6, x, y, z, f'<div class="client">{e(n)}</div>', attrs=" data-flyby")
    w += el(6, 0, 0, 0, '<span class="mono kick">Free 30-minute call</span><h2 class="disp">Let’s build yours.</h2>'
            '<p class="lead">Tell us what you sell. We’ll come back with a plan for the video, the posts, the ads and the site.</p>'
            f'<div class="btn-row on-dark"><a class="btn btn--rec" href="{BOOK}"><span class="dot" aria-hidden="true"></span>Book a free call</a><a class="btn btn--line" href="/our-work/">Watch the work</a></div>', "txt")

    body = head("Trifocal Media: marketing house in Ottawa for video, social, ads and websites",
                "Trifocal Media is an Ottawa marketing house: video production, design, social media, ads, websites and AI automation from one team.",
                "/",
                extra='<script>matchMedia("(prefers-reduced-motion: reduce)").matches||document.documentElement.classList.add("fly-on")</script>\n'
                      '<link rel="stylesheet" href="/assets/fly.css">\n<script src="/assets/fly.js" defer></script>\n',
                body="fly")
    body += nav("/")
    body += f'''<nav class="chapters" aria-label="Chapters"></nav>
<div class="mono depth" aria-hidden="true">Depth <span class="dv">0000</span> m</div>
<div class="mono hint" aria-hidden="true">Scroll to fly through ↓</div>
<div class="glow" aria-hidden="true"></div>
<main id="top">
<div class="stage"><div class="world">
{w}</div></div>
<div class="runway" aria-hidden="true"></div>
</main>
<div class="grain" aria-hidden="true"></div>
'''
    body += closing()
    write("/", body)


# ---------------------------------------------------------------- work
def work():
    wide = [k for k, v in FILMS.items() if v[2] == "wide"]
    tall = [k for k, v in FILMS.items() if v[2] == "tall"]
    body = head("Our work: films by Trifocal Media",
                "Fifteen brand films, ads and vertical reels shot and edited by Trifocal Media for clients in Ottawa and across North America.",
                "/our-work/")
    body += nav("/our-work/")
    body += f'''<main id="top">
{page_hero("Work", "Films we’ve shot and cut", "Brand films, ads, podcast clips and vertical reels. Hover to preview, press play to watch with sound.", buttons=False)}
<section class="section ground-night" id="commercial" style="padding-top:96px"><div class="wrap">
  <div class="head"><span class="tag">16:9</span><h2>Commercial and brand films</h2></div>
  {films(wide, lazy=False)}
</div></section>
<section class="section ground-night" id="social" style="padding-top:0"><div class="wrap">
  <div class="head"><span class="tag">9:16</span><h2>Vertical reels and ads</h2></div>
  {films(tall)}
</div></section>
</main>
'''
    body += closing("Want one of these for your business?")
    write("/our-work/", body)
    redirect("/our-work/commercial/", "/our-work/#commercial")
    redirect("/our-work/social/", "/our-work/#social")


# ---------------------------------------------------------------- services
def services_index():
    rows = ""
    for tag, group, line in GROUPS:
        r = "".join(
            f'<a class="svc" href="/{k}/"><strong>{s["name"]}<span class="arrow" aria-hidden="true">→</span></strong><span>{e(s["line"])}</span></a>'
            for k, s in SERVICES.items() if s["group"] == group)
        rows += f'<div class="track"><header><h3>{group}</h3><span class="tag">{tag}</span></header><p class="lead" style="font-size:16px;color:var(--muted)">{line}</p>{r}</div>'
    body = head("Services: video, social media, marketing and websites | Trifocal Media",
                "Video production, graphic design, marketing, social media management, websites and AI automation from one Ottawa team.",
                "/services/")
    body += nav("/services/")
    body += f'''<main id="top">
{page_hero("Services", "Video first, then everything it needs to work", "The way you show your business online decides who calls. We make the video, put it in front of the right people and build the tools around it.")}
<section class="section ground-alt" style="padding-top:96px"><div class="wrap"><div class="tracks">{rows}</div></div></section>
</main>
'''
    body += closing()
    write("/services/", body)


def service(key):
    s = SERVICES[key]
    steps = "".join(f"<li><div><h3>{e(t)}</h3><p>{e(p)}</p></div></li>" for t, p in s["steps"])
    pic = (f'<section style="padding-bottom:var(--padb)"><div class="wrap"><figure class="page-pic"><img src="/assets/media/{s["pic"]}.jpg" alt="" loading="lazy"></figure></div></section>'
           if s["pic"] else "")
    others = "".join(f'<a class="svc" href="/{k}/"><strong>{o["name"]}<span class="arrow" aria-hidden="true">→</span></strong><span>{e(o["line"])}</span></a>'
                     for k, o in SERVICES.items() if k != key)
    body = head(f'{s["name"]} | Trifocal Media, Ottawa', s["lead"], f"/{key}/")
    body += nav("/services/")
    body += f'''<main id="top">
{page_hero(s["group"] + " · " + s["name"], s["h1"], s["lead"])}
{pic}
<section class="section ground-alt"><div class="wrap">
  <div class="head"><span class="tag">How it works</span><h2>Four steps, the same every time</h2></div>
  <ol class="steps">{steps}</ol>
</div></section>
<section class="section ground-night"><div class="wrap">
  <div class="head"><span class="tag">Related work</span><h2>From the work</h2></div>
  {films(s["films"])}
</div></section>
<section class="section"><div class="wrap">
  <div class="head"><span class="tag">Also from Trifocal</span><h2>Other services</h2></div>
  <div class="tracks" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">{others}</div>
</div></section>
</main>
'''
    body += closing()
    write(f"/{key}/", body)


# ---------------------------------------------------------------- company, careers, contact, consultation, 404
def company():
    body = head("About Trifocal Media: Ottawa video studio and agency",
                "Trifocal Media started in Ottawa in 2018 as a video production company and now also handles marketing, social media, websites and automation.",
                "/company/")
    body += nav("/company/")
    body += f'''<main id="top">
{page_hero("About", "A video company that grew into an agency", "Trifocal Media started in Ottawa in 2018 as a small video production company. Today we also run marketing, social accounts, websites and automation for the businesses we film.")}
<section style="padding-bottom:var(--padb)"><div class="wrap"><figure class="page-pic"><img src="/assets/media/fulford-field.jpg" alt="Fulford Academy’s field and main building" loading="lazy"></figure></div></section>
<section class="section ground-alt"><div class="wrap"><div class="split">
  <div class="split__text">
    <h2>What we care about</h2>
    <p class="big">Attention to detail, delivering when we said we would, and video that looks expensive.</p>
    <p>We’ve made commercial, corporate and cinematic work for clients from a children’s hospital to a two-person BBQ cleaning crew. Our view hasn’t changed since the first shoot: results aren’t reserved for big brands with big budgets.</p>
    <dl class="facts"><div><dt>Founded</dt><dd>2018</dd></div><div><dt>Based in</dt><dd>Ottawa</dd></div><div><dt>Works across</dt><dd>North America</dd></div></dl>
  </div>
  <figure class="split__pic"><img src="/assets/media/bbq-yard.jpg" alt="Filming a grill clean in a backyard" loading="lazy"></figure>
</div></div></section>
<section class="section"><div class="wrap"><div class="split">
  <div class="split__text">
    <span class="tag">Careers</span>
    <h2>We’re always looking for good people</h2>
    <p>Shooters, editors, designers, web developers, social media managers and sales. If you have a skill we haven’t thought of, tell us about it too.</p>
    <p><a class="btn btn--line" href="/careers/">Send us your details <span class="arrow" aria-hidden="true">→</span></a></p>
  </div>
  <figure class="split__pic"><img src="/assets/media/glam-van.jpg" alt="Shooting the Glam Detailing van from above" loading="lazy"></figure>
</div></div></section>
</main>
'''
    body += closing()
    write("/company/", body)


def form_page(path, tag, h1, lead, subject, fields, button, title, desc):
    body = head(title, desc, path)
    body += nav(path)
    body += f'''<main id="top">
{page_hero(tag, h1, lead, buttons=False)}
<section class="section ground-alt" style="padding-top:80px"><div class="wrap">
  <form class="form" data-mailto="{EMAIL}" data-subject="{e(subject)}" novalidate>
    {fields}
    <button class="btn btn--rec" type="submit"><span class="dot" aria-hidden="true"></span>{e(button)}</button>
    <p class="form__note" role="status">Prefer email? Write to <a class="link" href="mailto:{EMAIL}">{EMAIL}</a> or call <a class="link" href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
  </form>
</div></section>
</main>
'''
    body += closing()
    write(path, body)


def contact():
    f = '''<div class="field"><label for="f-name">Name</label><input id="f-name" name="Name" autocomplete="name" required></div>
    <div class="field"><label for="f-email">Email</label><input id="f-email" name="Email" type="email" autocomplete="email" required></div>
    <div class="field field--full"><label for="f-subject">What it’s about</label><input id="f-subject" name="Subject" required></div>
    <div class="field field--full"><label for="f-msg">Message</label><textarea id="f-msg" name="Message" required></textarea></div>'''
    form_page("/contact/", "Contact", "Request a quote or say hello",
              "Tell us about the project, the deadline and roughly what you want to spend. We reply within one business day.",
              "Website enquiry", f, "Send message", "Contact Trifocal Media",
              "Request a quote for video production, social media, marketing or a website from Trifocal Media in Ottawa.")


def careers():
    opts = ["Shooting", "Editing", "Design", "Web development", "Social media management", "Sales", "Other"]
    checks = "".join(f'<label><input type="checkbox" name="Interested in" value="{o}"> {o}</label>' for o in opts)
    f = f'''<div class="field"><label for="c-name">Name</label><input id="c-name" name="Name" autocomplete="name" required></div>
    <div class="field"><label for="c-email">Email</label><input id="c-email" name="Email" type="email" autocomplete="email" required></div>
    <fieldset class="field field--full" style="border:0;padding:0;margin:0"><legend style="font-size:14px;font-weight:500;margin-bottom:8px">What you’d like to do</legend><div class="checks">{checks}</div></fieldset>
    <div class="field"><label for="c-start">Available from</label><input id="c-start" name="Available from" placeholder="e.g. January 2027"></div>
    <div class="field"><label for="c-link">Portfolio or reel link</label><input id="c-link" name="Portfolio" type="url" inputmode="url"></div>
    <div class="field field--full"><label for="c-msg">About you</label><textarea id="c-msg" name="Message" required></textarea></div>'''
    form_page("/careers/", "Careers", "Work with Trifocal",
              "Shooters, editors, designers, developers, social media managers and sales people. Send your details and a link to your work.",
              "Careers", f, "Send my details", "Careers at Trifocal Media",
              "Join Trifocal Media in Ottawa as a shooter, editor, designer, developer, social media manager or salesperson.")


def consultation():
    body = head("Book a free consultation | Trifocal Media",
                "Book a free 30-minute call with Trifocal Media to talk through your video, social media, marketing or website project.",
                "/consultation/")
    body += nav("/consultation/")
    body += f'''<main id="top">
{page_hero("Free consultation", "Book a free 30-minute call", "Pick a time that suits you. Come with the idea, the deadline and the budget if you have one; we’ll come with questions and a rough plan.", buttons=False)}
<section class="section ground-alt" style="padding-top:80px"><div class="wrap">
  <div class="booking"><div class="tidycal-embed" data-path="tfm/consultation"></div></div>
  <p style="margin-top:24px;color:var(--muted)">Booking page not loading? Email <a class="link" href="mailto:{EMAIL}">{EMAIL}</a> or call <a class="link" href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
</div></section>
</main>
<script src="https://assets.tidycal.com/js/embed.js" async></script>
'''
    body += closing("Not ready to book yet?", "Watch the work first, or send us a note with what you have in mind.")
    write("/consultation/", body)


def not_found():
    body = head("Page not found | Trifocal Media", "This page has moved or no longer exists.", "/404.html")
    body += nav("/404")
    body += f'''<main id="top">
{page_hero("404", "This page isn’t here", "It may have moved when we rebuilt the site. The work, the services and the booking page are all one click away.", buttons=False,
           extra='<div class="btn-row" style="margin-top:36px"><a class="btn btn--rec" href="/"><span class="dot" aria-hidden="true"></span>Go to the home page</a><a class="btn btn--line" href="/our-work/">Watch the work</a></div>')}
</main>
'''
    body += closing()
    write("/404.html", body)


if __name__ == "__main__":
    home(); work(); services_index()
    for k in SERVICES:
        service(k)
    company(); contact(); careers(); consultation(); not_found()
    redirect("/blog/", "/")
