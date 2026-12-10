"""Builds the Smartech Garage Door Repair website (v2, light professional design).

Run:  python _build/build.py
Folders starting with "_" are not published by GitHub Pages.
"""
import html
import json
from datetime import date
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
SITE_URL = "https://smartechgaragedoor.com"
BRAND = "Smartech Garage Door Repair"
TODAY = date.today().isoformat()
e = html.escape

PHONES = {
    "orlando": {"label": "Orlando area", "short": "Orlando", "disp": "(407) 553-9087", "tel": "+14075539087"},
    "tampa": {"label": "Tampa Bay area", "short": "Tampa Bay", "disp": "(813) 519-5168", "tel": "+18135195168"},
}
ORLANDO_CITIES = ["Orlando", "Kissimmee", "Sanford", "Apopka", "Oviedo", "Clermont", "Davenport", "Haines City",
                  "Leesburg", "The Villages", "Ocala", "Deltona", "Daytona Beach", "Ormond Beach", "Port Orange",
                  "New Smyrna Beach", "Titusville", "Cocoa Beach", "Merritt Island", "Melbourne", "Palm Bay"]
TAMPA_CITIES = ["Tampa", "Brandon", "Riverview", "Wesley Chapel", "Land O' Lakes", "Clearwater", "Largo",
                "Pinellas Park", "Palm Harbor", "Tarpon Springs", "Spring Hill", "Brooksville", "Port Richey",
                "Zephyrhills", "Plant City", "Lakeland", "Winter Haven", "Ruskin", "Sun City Center", "Parrish",
                "Bradenton", "Lakewood Ranch", "Sarasota", "Osprey"]
SERVICE_OPTIONS = ["Broken spring", "Opener not working", "Door off track / cable", "$69 tune-up",
                   "New garage door", "Something else"]
BRANDS = [("chamberlain", "Chamberlain"), ("genie", "Genie"), ("clopay", "Clopay"), ("wayne-dalton", "Wayne Dalton"),
          ("amarr", "Amarr")]

# Lucide-style line icons (24x24, stroke).
ICON_PATHS = {
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "tag": '<path d="M20.59 13.41 13.42 20.58a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><circle cx="7" cy="7" r="1.5"/>',
    "truck": '<path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
    "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
    "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/>',
    "dollar": '<path d="M12 1v22M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "alert": '<path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><path d="M12 9v4M12 17h.01"/>',
    "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
}


def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON_PATHS[name]}</svg>'


# ---------------------------------------------------------------- content
SERVICES = [
    {
        "slug": "broken-spring-repair", "name": "Broken Spring Repair", "img": "garage-spring-cable.jpg",
        "title": "Broken Garage Door Spring Repair",
        "short": ["Torsion & extension springs", "Sized to your door's weight", "Balanced and safety-tested", "Cables, drums & bearings checked"],
        "lead": "Heard a loud bang and now the door won't lift? That's almost always a broken spring. We replace it fast, day or night.",
        "body": """
<h3>Signs your spring is broken</h3>
<ul class="checklist">{c}You heard a loud bang from the garage</li>{c}The door feels extremely heavy or only opens a few inches</li>
{c}There's a visible gap in the coil above the door</li>{c}The opener runs but the door doesn't move</li></ul>
<div class="callout"><b>Safety first:</b> garage door springs hold hundreds of pounds of tension. Don't try to adjust or replace one yourself, and avoid running the opener until it's fixed.</div>
<p>Our technician identifies your setup, replaces the broken spring with one sized to your door, and checks the cables, drums and bearings. When both springs are the same age we'll explain whether replacing them as a pair makes sense, with the price before any work starts.</p>
""",
        "faq": [("How long does a spring replacement take?", "Most spring replacements are done in about an hour once the technician arrives."),
                ("Can I open the door with a broken spring?", "We don't recommend it. Without the spring the door is extremely heavy and can fall. Call us and we'll walk you through your options.")],
    },
    {
        "slug": "garage-door-opener-repair", "name": "Opener Repair & Replacement", "img": "technician-working.jpg",
        "title": "Garage Door Opener Repair & Replacement",
        "short": ["Openers that hum but won't lift", "Remotes, keypads & sensors", "Belt, chain & smart Wi-Fi openers", "Repair or replace, your choice"],
        "lead": "Opener humming but not lifting? Door reversing for no reason? Remote stopped working? We repair and replace openers of all major brands.",
        "body": """
<h3>Quick checks before you call</h3>
<ul class="checklist">{c}Make sure the opener is plugged in and the outlet has power</li>{c}Replace the batteries in your remote</li>
{c}Check that the "lock" button on the wall control is off</li>{c}Make sure the two safety sensors near the floor face each other with nothing in between</li></ul>
<p>Still not working? We fix stripped gears, broken belts and chains, misaligned sensors, and remotes or keypads that won't program. If your opener is old and failing, we'll show you replacement options, including quiet belt-drive and smart Wi-Fi openers you can control from your phone.</p>
""",
        "faq": [("Should I repair or replace my opener?", "If the opener is fairly new, a repair is usually the better value. If it's old, very loud, or the motor is failing, a replacement often costs less in the long run. We'll give you both options.")],
    },
    {
        "slug": "cable-off-track-repair", "name": "Cables & Off-Track Doors", "img": "white-garage-door.jpg",
        "title": "Off-Track Door & Broken Cable Repair",
        "short": ["Snapped or frayed lift cables", "Bent tracks & worn rollers", "Doors hit by a car", "Crooked or stuck doors"],
        "lead": "A door hanging crooked or off its track can fall. Stop using it, keep people and pets clear, and call us right away.",
        "body": """
<div class="callout"><b>Don't run the opener.</b> If your door is crooked, off track or has a loose cable, using the opener can bend the panels and make the damage worse.</div>
<h3>Common causes</h3>
<ul class="checklist">{c}A lift cable frayed or snapped</li>{c}The door was hit by a car</li>{c}Worn rollers popped out of the track</li>{c}A broken spring dropped the door unevenly</li></ul>
<p>We secure the door first, then replace damaged cables, rollers or brackets, straighten or replace bent track sections, and reset the door so it travels smoothly and evenly.</p>
""",
        "faq": [("Is a door off track an emergency?", "It can be. A door off track can fall. Keep everyone away from it and call us. We're available 24/7.")],
    },
    {
        "slug": "garage-door-tune-up", "name": "$69 Tune-Up", "img": "technician-toolbox.jpg",
        "title": "$69 Garage Door Tune-Up",
        "short": ["Full safety inspection", "Spring & cable check", "Lubrication of moving parts", "Hardware tightening & balance test"],
        "lead": "Noisy, slow or jerky door? Our $69 tune-up catches small problems before they turn into expensive repairs.",
        "body": """
<h3>What's included</h3>
<ul class="checklist">{c}Full safety inspection of the door and opener</li>{c}Spring and cable check</li>
{c}Lubrication of hinges, rollers, bearings and springs</li>{c}Tightening of bolts, brackets and hardware</li>{c}Door balance and safety-reverse test</li></ul>
<p>Florida heat and humidity are hard on springs, rollers and hardware. A yearly tune-up keeps the door quiet, extends the life of the springs and opener, and lets us spot worn parts early. If we find anything that needs repair, we'll show you and give you the price first.</p>
""",
        "faq": [("How often should I get a tune-up?", "Once a year is a good rule, or right away if your door gets noisy, slow or jerky.")],
    },
    {
        "slug": "new-garage-doors", "name": "New Garage Doors", "img": "home-dusk-carriage-doors.jpg",
        "title": "New Garage Door Installation",
        "short": ["Steel, insulated & carriage-house", "Built for Florida wind requirements", "Old door removal included", "Financing available"],
        "lead": "A new garage door can transform the look of your home and end recurring problems for good. Get $500 off a brand-new door.",
        "body": """
<h3>Styles we install</h3>
<ul class="checklist">{c}<span><b>Steel doors:</b> durable and low-maintenance, in many colors and panel styles</span></li>
{c}<span><b>Insulated doors:</b> quieter, sturdier and better at keeping heat out</span></li>
{c}<span><b>Carriage-house styles:</b> classic look with modern materials</span></li>{c}<span><b>Doors with windows:</b> natural light for the garage</span></li></ul>
<p>Garage doors in Florida need to meet local wind requirements. We'll help you choose a door that fits your home, budget and local code, handle removal of the old door, and install a new opener if you want one. Financing is available, and new doors come with a warranty.</p>
""",
        "faq": [("How much does a new garage door cost?", "It depends on size, style and insulation. We'll give you a clear quote after measuring, and you get $500 off. Financing is available.")],
    },
]
for s in SERVICES:
    s["body"] = s["body"].replace("{c}", "<li>" + icon("check"))

COUPONS = [
    {"name": "Garage Door Tune-Up", "price": "$69", "unit": "", "desc": "Full inspection, spring & cable check, lubrication and hardware tightening.", "img": "technician-toolbox.jpg"},
    {"name": "Any Garage Door Repair", "price": "$100", "unit": "OFF", "desc": "Springs, openers, cables, rollers and off-track doors.", "img": "garage-spring-cable.jpg", "featured": True},
    {"name": "New Garage Door", "price": "$500", "unit": "OFF", "desc": "Steel, insulated and carriage-house styles, professionally installed.", "img": "new-wood-garage-door.jpg"},
    {"name": "Service Call", "price": "FREE", "unit": "", "desc": "No service-call fee when you go ahead with the repair.", "img": "technician-drill.jpg"},
]

PROBLEMS = ["Door won't open or close", "Loud bang, then the door won't lift", "Opener hums but nothing moves", "Door is crooked or off track",
            "Snapped or frayed cable", "Grinding, squeaking or shaking", "Remote or keypad stopped working", "Door reverses before closing"]

TRUST = [("clock", "24/7 Emergency Service"), ("tag", "Free Estimates"), ("truck", "Free Service Call with Repair"),
         ("shield", "Warranty on Parts & Labor"), ("card", "Financing Available"), ("chat", "Se Habla Español")]

WHY = [
    ("clock", "24/7 Emergency Service", "Garage doors don't break on a schedule. Call any time, day or night, weekends and holidays."),
    ("home", "Family Owned & Local", "We're a family-owned team serving our neighbors across Central and West Florida."),
    ("shield", "Warranty on Parts & Labor", "Repairs are backed by a parts and labor warranty, and new doors come with a warranty too."),
    ("dollar", "Upfront, Honest Pricing", "You'll know the price before any work starts. Free estimates and no service-call fee with repair."),
    ("wrench", "Done Right the First Time", "We check the whole system, springs, cables, rollers and opener, not just the part that broke."),
    ("chat", "Se Habla Español", "Our team speaks English and Spanish, so you can explain the problem the way you're comfortable."),
]

HOME_FAQ = [
    ("How fast can you get here?", "We're available 24/7 for emergencies, and same-day service is often available in both the Orlando and Tampa Bay areas."),
    ("Do you charge for estimates?", "No. Estimates are free, and there's no service-call fee when you go ahead with the repair."),
    ("Do you offer a warranty?", "Yes. Repairs come with a warranty on parts and labor, and new garage doors come with a warranty as well. Your technician will explain the coverage before any work starts."),
    ("Do you offer financing?", "Yes. Financing options are available, especially for new doors and larger repairs. Ask our team when you book."),
    ("What brands do you service?", "We service all major garage door and opener brands, including LiftMaster, Chamberlain, Genie, Clopay, Wayne Dalton, Amarr and more."),
    ("¿Hablan español?", "Sí. Nuestro equipo habla español e inglés. Llámenos y con gusto le ayudamos."),
]


# ---------------------------------------------------------------- building blocks
def rel(depth):
    return "../" * depth


def phone_btn(area, cls="btn"):
    p = PHONES[area]
    return f'<a class="{cls} phone-btn" href="tel:{p["tel"]}"><small>{p["label"]}</small><b>{icon("phone")}{p["disp"]}</b></a>'


def quote_card(r, area=None, title="Get Your Free Estimate", sub="Tell us what's wrong. We'll call you back in minutes."):
    area_opts = "".join(f'<option value="{k}"{" selected" if k == area else ""}>{v["label"]}</option>' for k, v in PHONES.items())
    svc_opts = "".join(f"<option>{e(s)}</option>" for s in SERVICE_OPTIONS)
    return f"""<div class="quote-card" id="quote">
<h3>{e(title)}</h3><p class="sub">{e(sub)}</p>
<form class="quote" data-thanks="{r}thank-you/">
<div class="row"><label>Full name<input name="name" required autocomplete="name" placeholder="John Smith"></label>
<label>Phone<input name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="(407) 555-0123"></label></div>
<div class="row"><label>ZIP code<input name="zip" required inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5" autocomplete="postal-code" placeholder="32801"></label>
<label>Area<select name="area" required>{'<option value="" disabled selected>Choose your area</option>' if not area else ''}{area_opts}</select></label></div>
<label>What do you need?<select name="service" required><option value="" disabled selected>Choose a service</option>{svc_opts}</select></label>
<label>Anything else? (optional)<textarea name="message" rows="2" placeholder="Describe the problem"></textarea></label>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<button class="btn block" type="submit">{icon("zap")}Get My Free Estimate</button>
<div class="assure"><span>{icon("lock")}Your info is private</span><span>{icon("clock")}Fast call back</span><span>{icon("check")}No obligation</span></div>
<p class="fine">By submitting, you agree we may call or text you about your request. Msg &amp; data rates may apply. Reply STOP to opt out. See our <a href="{r}privacy.html">Privacy Policy</a>.</p>
</form></div>"""


def trust_strip():
    items = "".join(f'<div class="item"><div class="ic">{icon(i)}</div><b>{e(t)}</b></div>' for i, t in TRUST)
    return f'<section class="trust"><div class="wrap"><div class="grid">{items}</div></div></section>'


def brands_strip(r):
    logos = "".join(f'<img src="{r}assets/brands/{f}.png" alt="{e(n)}" loading="lazy">' for f, n in BRANDS)
    return f"""<section class="brands"><div class="wrap"><div class="label">Brands We Service</div><div class="row">{logos}</div>
<p class="more">Plus LiftMaster, Craftsman, Marantec, Raynor and most other residential garage door and opener brands.</p>
<p class="disc">Brand names and logos are trademarks of their respective owners and are shown only to identify the equipment we service. Smartech is an independent service company and is not affiliated with these manufacturers.</p></div></section>"""


def coupons_block(r):
    cards = []
    for c in COUPONS:
        unit = f"<small>{c['unit']}</small>" if c["unit"] else ""
        cards.append(f"""<div class="coupon{' featured' if c.get('featured') else ''}"><div class="img"><img src="{r}assets/img/{c['img']}" alt="{e(c['name'])}" loading="lazy"></div>
<div class="body"><div class="name">{e(c['name'])}</div><div class="price">{c['price']}{unit}</div><p class="desc">{e(c['desc'])}</p>
<a class="btn sm block" href="#quote">{icon("tag")}Claim This Offer</a>
<div class="foot"><span class="badge">ONLINE OFFER</span><span>Cannot be combined</span></div></div></div>""")
    return '<div class="coupons">' + "".join(cards) + '</div><p class="note">Mention the offer when you call, or request it online. One offer per job.</p>'


def services_grid(r, link_prefix):
    cards = []
    for s in SERVICES:
        lis = "".join(f"<li>{icon('check')}{e(x)}</li>" for x in s["short"])
        cards.append(f"""<a class="svc" href="{link_prefix}#{s['slug']}"><div class="img"><img src="{r}assets/img/{s['img']}" alt="{e(s['name'])}" loading="lazy"></div>
<div class="body"><h3>{e(s['name'])}</h3><ul>{lis}</ul><span class="more">Learn more {icon("arrow")}</span></div></a>""")
    cards.append(f"""<div class="svc cta"><span class="eyebrow" style="color:#7CC4FF">Not sure what's wrong?</span><h3>Talk to a technician now</h3>
<p>Describe the problem and we'll tell you what it likely is and what it costs, before anyone comes out.</p>
<a class="btn" href="tel:{PHONES['orlando']['tel']}">{icon("phone")}{PHONES['orlando']['disp']}</a>
<a class="btn blue" style="margin-top:10px" href="tel:{PHONES['tampa']['tel']}">{icon("phone")}{PHONES['tampa']['disp']}</a></div>""")
    return '<div class="svc-grid">' + "".join(cards) + "</div>"


def finance_block(r):
    return f"""<div class="finance"><div class="txt"><span class="eyebrow" style="color:#7CC4FF">Flexible Payment Options</span>
<h2>Financing Available</h2><p>Need a new garage door or a bigger repair? Don't put it off. Ask about financing options when you book and pay over time.</p>
<ul class="pts"><li>{icon("check")}New garage doors &amp; openers</li><li>{icon("check")}Larger repairs</li><li>{icon("check")}Simple application, quick answer</li></ul>
<a class="btn" href="#quote">{icon("card")}Ask About Financing</a></div>
<div class="img" style="background-image:url({r}assets/img/blue-home-black-doors.jpg)" role="img" aria-label="Home with new garage doors"></div></div>"""


def why_block():
    cards = "".join(f'<div class="card"><div class="ic">{icon(i)}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in WHY)
    return f'<div class="why">{cards}</div>'


def steps_block():
    return """<div class="steps"><div class="step"><h3>Call or request online</h3><p>Tell us what's wrong. It takes less than a minute, 24/7.</p></div>
<div class="step"><h3>We diagnose &amp; quote</h3><p>A technician arrives, finds the problem and gives you the price before any work starts.</p></div>
<div class="step"><h3>Fixed, tested &amp; warrantied</h3><p>We repair, balance and safety-test the door, and back the work with a parts &amp; labor warranty.</p></div></div>"""


def areas_block(r, with_lists=True, limit=None):
    out = []
    for key, name, cities, slug in [("orlando", "Orlando Area", ORLANDO_CITIES, "orlando"), ("tampa", "Tampa Bay Area", TAMPA_CITIES, "tampa-bay")]:
        p = PHONES[key]
        cs = cities[:limit] if limit else cities
        lis = "".join(f"<li>{e(c)}</li>" for c in cs)
        more = f'<p style="margin:0 0 14px"><a href="{r}areas/#{slug}">See all {len(cities)} cities {icon("arrow")}</a></p>' if limit else ""
        out.append(f"""<div class="area" id="{slug}"><h3>{icon("pin")}{name}</h3><ul class="cities">{lis}</ul>{more}
<a class="tel" href="tel:{p['tel']}">{icon("phone")}{p['disp']}</a></div>""")
    return '<div class="areas">' + "".join(out) + "</div>"


MAP = '<div class="map"><iframe title="Smartech service area map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.openstreetmap.org/export/embed.html?bbox=-83.35%2C26.95%2C-80.35%2C29.75&amp;layer=mapnik"></iframe></div>'


def faq_block(items):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items) + "</div>"


def band(r):
    return f"""<div class="band"><div class="wrap"><div><h2>Garage door trouble? We'll fix it today.</h2>
<p>24/7 emergency service &middot; Free estimates &middot; Se habla español</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap">{phone_btn("orlando")}{phone_btn("tampa", "btn outline")}</div></div></div>"""


def utility_bar():
    return f"""<div class="util"><div class="wrap"><ul><li>{icon("clock")}24/7 Emergency Service</li><li>{icon("tag")}Free Estimates</li>
<li>{icon("chat")}Se Habla Español</li><li>{icon("shield")}Parts &amp; Labor Warranty</li></ul>
<div class="phones"><span>Orlando <a href="tel:{PHONES['orlando']['tel']}">{PHONES['orlando']['disp']}</a></span><span>Tampa Bay <a href="tel:{PHONES['tampa']['tel']}">{PHONES['tampa']['disp']}</a></span></div></div></div>"""


def header(r):
    return f"""{utility_bar()}<header class="top"><div class="wrap">
<a class="logo" href="{r or './'}" aria-label="{BRAND} home"><img src="{r}assets/smartech-logo.svg" alt="{BRAND}" width="216" height="46"></a>
<button class="menu-btn" aria-label="Menu" aria-expanded="false">{icon("menu")}</button>
<nav class="nav"><a href="{r}services/">Services</a><a href="{r}areas/">Service Areas</a><a href="{r}contact/">Contact</a>
<a class="call" href="tel:{PHONES['orlando']['tel']}">{icon("phone")}{PHONES['orlando']['disp']}</a>
<a class="btn sm" href="{r}contact/#quote">Free Estimate</a></nav></div></header>"""


def footer(r):
    svc = "".join(f'<li><a href="{r}services/#{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES)
    return f"""<footer><div class="wrap"><div class="grid">
<div><a class="logo" href="{r or './'}"><img src="{r}assets/smartech-logo-white.svg" alt="{BRAND}" width="216" height="46"></a>
<p>Family-owned garage door repair and installation serving the Orlando and Tampa Bay areas of Florida.</p>
<div class="badges"><span>24/7 Emergency</span><span>Free Estimates</span><span>Financing</span><span>Se habla español</span></div></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Company</h4><ul><li><a href="{r}areas/#orlando">Orlando Area</a></li><li><a href="{r}areas/#tampa-bay">Tampa Bay Area</a></li>
<li><a href="{r}contact/">Contact &amp; Free Estimate</a></li><li><a href="{r}privacy.html">Privacy Policy</a></li></ul></div>
<div><h4>Contact</h4><ul class="contact">
<li>{icon("phone")}<span>Orlando area<br><a href="tel:{PHONES['orlando']['tel']}"><b>{PHONES['orlando']['disp']}</b></a></span></li>
<li>{icon("phone")}<span>Tampa Bay area<br><a href="tel:{PHONES['tampa']['tel']}"><b>{PHONES['tampa']['disp']}</b></a></span></li>
<li>{icon("clock")}<span>Open 24 hours, 7 days a week</span></li></ul></div>
</div><div class="bottom"><span>&copy; {date.today().year} {BRAND}. All rights reserved.</span><span><a href="{r}privacy.html">Privacy Policy</a></span></div></div></footer>
<div class="callbar"><a href="tel:{PHONES['orlando']['tel']}"><small>Orlando area</small>Call {PHONES['orlando']['disp']}</a>
<a class="blue" href="tel:{PHONES['tampa']['tel']}"><small>Tampa Bay area</small>Call {PHONES['tampa']['disp']}</a></div>
<script src="{r}assets/site.js" defer></script>"""


def business_schema():
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": BRAND,
        "url": SITE_URL + "/", "logo": SITE_URL + "/assets/smartech-logo.png",
        "image": SITE_URL + "/assets/img/florida-home-garage.jpg", "telephone": PHONES["orlando"]["tel"],
        "priceRange": "$$", "openingHours": "Mo-Su 00:00-23:59", "knowsLanguage": ["en", "es"],
        "areaServed": [{"@type": "City", "name": c + ", FL"} for c in ORLANDO_CITIES + TAMPA_CITIES],
        "contactPoint": [{"@type": "ContactPoint", "telephone": p["tel"], "contactType": "customer service",
                          "areaServed": "US-FL", "availableLanguage": ["English", "Spanish"], "name": p["label"]} for p in PHONES.values()],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"]}} for s in SERVICES],
    }


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


SITEMAP = []
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Montserrat:wght@700;800&display=swap" rel="stylesheet">')


def write(path, title, desc, body, depth, noindex=False, schema=None, priority="0.7", root_abs=False):
    r = "/" if root_abs else rel(depth)
    url = SITE_URL + "/" + (path[:-len("index.html")] if path.endswith("index.html") else path)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in [business_schema()] + ([schema] if schema else []))
    doc = f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE_URL}/assets/facebook-profile-1080.png">
<meta name="theme-color" content="#0B1F3A">
<link rel="icon" href="{r}assets/smartech-icon.png"><link rel="apple-touch-icon" href="{r}assets/smartech-icon.png">
{FONTS}<link rel="stylesheet" href="{r}assets/site.css">{ld}
</head><body>
{header(r)}
<main>{body}</main>
{footer(r)}
</body></html>
"""
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding="utf-8")
    if not noindex:
        SITEMAP.append((url, priority))


def hero(r, h1, lead, img, crumbs=None, pill=None, form=None, small=False):
    bc = ""
    if crumbs:
        bc = '<div class="crumbs">' + " / ".join(f'<a href="{u}">{e(t)}</a>' if u else e(t) for t, u in crumbs) + "</div>"
    pill_html = f'<span class="pill"><span class="dot"></span>{pill}</span>' if pill else ""
    left = f"""<div>{bc}{pill_html}<h1>{h1}</h1><p class="lead">{lead}</p>
<div class="hero-calls">{phone_btn("orlando")}{phone_btn("tampa", "btn blue")}</div>
<ul class="ticks"><li>{icon("check")}Free estimates</li><li>{icon("check")}Free service call with repair</li><li>{icon("check")}Parts &amp; labor warranty</li></ul></div>"""
    cls = "hero" + (" page-hero" if small else "") + (" with-form" if form else "")
    return f'<section class="{cls}" style="background-image:url({r}assets/img/{img})"><div class="wrap">{left}{form or ""}</div></section>'


# ---------------------------------------------------------------- pages
def build_home():
    r = rel(0)
    body = hero(r, 'Garage Door Repair <span class="accent">Done Right.</span>',
                "Broken springs, openers, cables and off-track doors fixed fast by a local, family-owned team serving the Orlando &amp; Tampa Bay areas, 24/7.",
                "florida-home-garage.jpg", pill="Available 24/7 for emergencies", form=quote_card(r))
    body += trust_strip() + brands_strip(r)
    probs = "".join(f"<li>{icon('alert')}{e(p)}</li>" for p in PROBLEMS)
    body += f"""<section><div class="wrap split"><div class="photo" style="aspect-ratio:4/5"><img src="{r}assets/img/technician-toolbelt.jpg" alt="Garage door technician with tool belt" loading="lazy">
<div class="tag">{icon("clock")}Available 24/7, 365 days a year</div></div>
<div><span class="eyebrow">Common Problems</span><h2>Is your garage door doing any of this?</h2>
<p class="muted">A broken garage door is a security risk and can trap your car inside. Most of these are fixed in a single visit.</p>
<ul class="problems">{probs}</ul><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#quote">{icon("zap")}Get a Free Estimate</a>
<a class="btn outline" href="tel:{PHONES['orlando']['tel']}">{icon("phone")}Call Now</a></div></div></div></section>
<section class="alt" id="offers"><div class="wrap"><div class="head"><span class="eyebrow">Save on Your Service</span><h2>Current Online Offers</h2>
<p>Real savings on the jobs homeowners need most.</p></div>{coupons_block(r)}</div></section>
<section><div class="wrap"><div class="head"><span class="eyebrow">What We Do</span><h2>Garage Door Services</h2>
<p>From a quick tune-up to a brand-new door, handled by experienced technicians.</p></div>{services_grid(r, r + 'services/')}</div></section>
<section style="padding-top:0"><div class="wrap">{finance_block(r)}</div></section>
<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">Why Smartech</span><h2>Why Homeowners Choose Us</h2>
<p>We're not a call center. We're your neighbors, and we treat your home like our own.</p></div>{why_block()}</div></section>
<section><div class="wrap"><div class="head"><span class="eyebrow">Simple Process</span><h2>How It Works</h2></div>{steps_block()}</div></section>
<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">Service Areas</span><h2>Serving Central &amp; West Florida</h2>
<p>Local technicians covering the Orlando and Tampa Bay areas. Call the number for your area for the fastest service.</p></div>{MAP}{areas_block(r, limit=12)}</div></section>
<section><div class="wrap faq-wrap"><div><span class="eyebrow">FAQ</span><h2>Questions? We've Got Answers.</h2>
<p class="muted">Still need help? Call us any time, day or night.</p>{phone_btn("orlando")}</div>{faq_block(HOME_FAQ)}</div></section>
{band(r)}"""
    write("index.html", f"Garage Door Repair Orlando & Tampa Bay | 24/7 | {BRAND}",
          "24/7 garage door repair in Orlando and Tampa Bay: broken springs, openers, cables, off-track doors and new doors. Free estimates, warranty, financing. Se habla español.",
          body, 0, schema=faq_schema(HOME_FAQ), priority="1.0")


def build_services():
    r = rel(1)
    body = hero(r, 'Garage Door <span class="accent">Services</span>',
                "Everything your garage door needs, from a $69 tune-up to a full replacement, backed by a parts &amp; labor warranty.",
                "white-garage-door.jpg", crumbs=[("Home", r), ("Services", None)], small=True)
    chips = "".join(f'<a href="#{s["slug"]}">{e(s["name"])}</a>' for s in SERVICES)
    body += f'<section style="padding:30px 0" class="alt"><div class="wrap chips">{chips}</div></section>'
    all_faq = []
    for i, s in enumerate(SERVICES):
        body += f"""<section class="{'alt' if i % 2 else ''}" id="{s['slug']}" style="scroll-margin-top:130px"><div class="wrap detail">
<div><span class="eyebrow">{e(s['name'])}</span><h2>{e(s['title'])}</h2><p style="font-size:18px" class="muted">{s['lead']}</p>{s['body']}
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#quote">{icon("zap")}Get a Free Estimate</a><a class="btn outline" href="tel:{PHONES['orlando']['tel']}">{icon("phone")}Call 24/7</a></div></div>
<div class="photo"><img src="{r}assets/img/{s['img']}" alt="{e(s['name'])}" loading="lazy"></div></div></section>"""
        all_faq += s["faq"]
    body += f"""<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">Save on Your Service</span><h2>Current Online Offers</h2></div>{coupons_block(r)}</div></section>
<section><div class="wrap faq-wrap"><div><span class="eyebrow">FAQ</span><h2>Service Questions</h2>{faq_block(all_faq)}</div>
<div class="sticky">{quote_card(r)}</div></div></section>{band(r)}"""
    write("services/index.html", f"Garage Door Repair & Installation Services | {BRAND}",
          "Spring replacement, opener repair, cables and off-track doors, $69 tune-ups and new garage door installation in Orlando and Tampa Bay. Free estimates.",
          body, 1, schema=faq_schema(all_faq), priority="0.9")


def build_areas():
    r = rel(1)
    body = hero(r, 'Service <span class="accent">Areas</span>',
                "Local technicians covering the Orlando and Tampa Bay areas, 24 hours a day. Find your city below and call the number for your area.",
                "neighborhood-homes.jpg", crumbs=[("Home", r), ("Service Areas", None)], small=True)
    body += f'<section style="padding-bottom:40px"><div class="wrap">{MAP}</div></section>'
    for i, (slug, key, name, cities, blurb) in enumerate([
        ("orlando", "orlando", "Orlando Area", ORLANDO_CITIES,
         "From Orlando and Kissimmee out to the Space Coast, Volusia County and Ocala, our Orlando-area team handles springs, openers, cables, tune-ups and new doors."),
        ("tampa-bay", "tampa", "Tampa Bay Area", TAMPA_CITIES,
         "Our Tampa Bay team covers Hillsborough, Pinellas, Pasco, Polk, Manatee and Sarasota counties, from Spring Hill down to Osprey."),
    ]):
        p = PHONES[key]
        lis = "".join(f"<li>{e(c)}</li>" for c in cities)
        body += f"""<section class="{'alt' if i == 0 else ''}" id="{slug}" style="scroll-margin-top:130px"><div class="wrap detail">
<div><span class="eyebrow">{icon("pin")} {name}</span><h2>Garage Door Repair in the {name}</h2><p class="muted" style="font-size:17.5px">{blurb}</p>
<ul class="cities">{lis}</ul><a class="btn" href="tel:{p['tel']}">{icon("phone")}Call {p['disp']}</a></div>
<div>{quote_card(r, area=key, title=f"Free Estimate: {name}")}</div></div></section>"""
    body += f'<section><div class="wrap center"><h2>Don\'t see your city?</h2><p class="muted">We often cover nearby towns too. Give us a call and ask.</p></div></section>{band(r)}'
    write("areas/index.html", f"Service Areas: Orlando & Tampa Bay Garage Door Repair | {BRAND}",
          "Smartech serves the Orlando area (Kissimmee, Sanford, Daytona, Melbourne, Ocala) and Tampa Bay area (Brandon, Clearwater, Lakeland, Bradenton, Sarasota). 24/7.",
          body, 1, priority="0.8")


def build_contact_thanks():
    r = rel(1)
    body = hero(r, 'Get a <span class="accent">Free Estimate</span>',
                "Fill out the form and we'll call you back in minutes, or call the number for your area right now. We answer 24/7.",
                "home-two-garage-doors.jpg", crumbs=[("Home", r), ("Contact", None)], small=True, form=quote_card(r))
    body += f"""<section><div class="wrap"><div class="areas" style="margin-top:0">
<div class="area"><h3>{icon("pin")}Orlando Area</h3><a class="tel" href="tel:{PHONES['orlando']['tel']}">{icon("phone")}{PHONES['orlando']['disp']}</a>
<p class="muted" style="margin-top:10px">Call or text, 24/7. Orlando, Kissimmee, Sanford, Daytona, Melbourne, Ocala and nearby.</p></div>
<div class="area"><h3>{icon("pin")}Tampa Bay Area</h3><a class="tel" href="tel:{PHONES['tampa']['tel']}">{icon("phone")}{PHONES['tampa']['disp']}</a>
<p class="muted" style="margin-top:10px">Call or text, 24/7. Tampa, Brandon, Clearwater, Lakeland, Bradenton, Sarasota and nearby.</p></div></div></div></section>
<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">What Happens Next</span><h2>Simple, Fast, No Pressure</h2></div>{steps_block()}</div></section>{trust_strip()}"""
    write("contact/index.html", f"Contact & Free Estimate | {BRAND}",
          "Request a free garage door estimate or call Smartech 24/7: Orlando (407) 553-9087, Tampa Bay (813) 519-5168. Se habla español.", body, 1, priority="0.8")

    body = f"""<section class="hero page-hero" style="background-image:url({r}assets/img/florida-home-garage.jpg)"><div class="wrap"><div>
<span class="pill"><span class="dot"></span>Request received</span><h1>Thank you! We'll call you <span class="accent">in a few minutes.</span></h1>
<p class="lead">A Smartech team member will call you shortly to go over the problem and schedule your visit. Need help right now? Call us:</p>
<div class="hero-calls">{phone_btn("orlando")}{phone_btn("tampa", "btn blue")}</div></div></div></section>"""
    write("thank-you/index.html", f"Thank You | {BRAND}", "Thanks for your request.", body, 1, noindex=True)


def build_privacy():
    r = rel(0)
    body = f"""<section><div class="wrap" style="max-width:820px"><h1>Privacy Policy</h1><p class="muted">Last updated: December 8, 2026</p>
<p>{BRAND} ("Smartech", "we", "us") respects your privacy. This policy explains what information we collect when you contact us or request service, including through our website and our Facebook and Instagram ads and forms, and how we use it.</p>
<h2>Information we collect</h2><ul><li>Contact details you give us, such as your name, phone number, email address and ZIP code or service address.</li>
<li>Details about your service request, such as the type of garage door problem and your preferred time.</li>
<li>Call and text records when you call or text our phone numbers. Calls may be recorded for quality assurance.</li>
<li>Basic website usage data, such as pages visited, collected through cookies and similar tools.</li></ul>
<h2>How we use your information</h2><ul><li>To contact you by phone, text message or email about your service request, estimate or appointment.</li>
<li>To schedule and perform garage door repair, maintenance and installation services.</li><li>To improve our service and measure how our advertising performs.</li></ul>
<h2>How we share your information</h2><p>We share your information only with the technicians and service partners who perform the service you requested, and with service providers that help us run our business (for example, call tracking, scheduling, financing and email tools). <b>We do not sell your personal information.</b></p>
<h2>Text messages</h2><p>If you give us your phone number, you agree that we may call or text you about your request. Message and data rates may apply. Reply <b>STOP</b> to opt out of texts at any time.</p>
<h2>Data retention and your choices</h2><p>We keep your information only as long as needed to provide service and meet legal obligations. You can ask us to access, correct or delete your information, or to stop contacting you, by calling or texting us.</p>
<h2>Contact us</h2><p>{BRAND}<br>Orlando area: <a href="tel:{PHONES['orlando']['tel']}">{PHONES['orlando']['disp']}</a><br>Tampa Bay area: <a href="tel:{PHONES['tampa']['tel']}">{PHONES['tampa']['disp']}</a></p></div></section>"""
    write("privacy.html", f"Privacy Policy | {BRAND}", "How Smartech Garage Door Repair collects and uses your information.", body, 0, priority="0.2")


def build_404():
    r = "/smartech-garage-door/"
    body = f"""<section class="hero page-hero" style="background-image:url({r}assets/img/florida-home-garage.jpg)"><div class="wrap"><div>
<h1>Page not <span class="accent">found</span></h1><p class="lead">The page you're looking for doesn't exist. Head back home or call us 24/7.</p>
<div class="hero-calls"><a class="btn outline" href="{r}">Back to home</a>{phone_btn("orlando")}{phone_btn("tampa", "btn blue")}</div></div></div></section>"""
    doc_path = OUT / "404.html"
    write("404.html", f"Page Not Found | {BRAND}", "Page not found.", body, 0, noindex=True)
    # GitHub Pages serves 404.html for any missing path, so asset links must be absolute.
    t = doc_path.read_text(encoding="utf-8")
    for a in ('href="assets/', 'src="assets/', 'href="services/', 'href="areas/', 'href="contact/', 'href="privacy.html', 'data-thanks="thank-you/'):
        t = t.replace(a, a.split('"')[0] + '"' + r + a.split('"')[1])
    t = t.replace('href="./"', f'href="{r}"')
    doc_path.write_text(t, encoding="utf-8")


def build_meta_files():
    urls = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in SITEMAP)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    build_home()
    build_services()
    build_areas()
    build_contact_thanks()
    build_privacy()
    build_404()
    build_meta_files()
    print("pages:", len(SITEMAP), "indexed + thank-you, 404")
