import random, html, os, sys, re
from typing import NamedTuple
OUT = sys.argv[1]
SITE_URL = "https://www.guideshift.ltd/"
EMAIL = "Cs@guideshift.ltd"
CONTACT_RECIPIENTS = f"{EMAIL},cs@ucg.ae"
GUIDESHIFT_FORM_KEY = os.environ.get("GUIDESHIFT_WEB3FORMS_KEY", "2da8afee-6686-4442-be5d-e2a029791b66").strip()
UCG_FORM_KEY = os.environ.get("UCG_WEB3FORMS_KEY", "0628717b-1a82-4a10-a4f8-7396e53215af").strip()
form_key_pattern = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", re.I)
for key in (GUIDESHIFT_FORM_KEY, UCG_FORM_KEY):
    if key and not form_key_pattern.fullmatch(key):
        raise ValueError("Web3Forms access keys must use the UUID format.")
if GUIDESHIFT_FORM_KEY and GUIDESHIFT_FORM_KEY == UCG_FORM_KEY:
    raise ValueError("Use distinct mailbox keys or enable the forwarding configuration.")
FORM_KEYS = ""
if GUIDESHIFT_FORM_KEY and UCG_FORM_KEY:
    FORM_KEYS = ",".join((GUIDESHIFT_FORM_KEY, UCG_FORM_KEY))
elif GUIDESHIFT_FORM_KEY and os.environ.get("GUIDESHIFT_WEB3FORMS_FORWARDS_TO_UCG") == "1":
    FORM_KEYS = GUIDESHIFT_FORM_KEY
FORM_DELIVERY_NOTE = (
    "Your enquiry goes to GuideShift and UCG for follow-up."
    if FORM_KEYS else
    "Opens an email addressed to GuideShift and UCG."
)
DEMO_SUBMIT_LABEL = "Request demo" if FORM_KEYS else "Request demo by email"
def F(t): return f'<mark class="fill">FILL: {t}</mark>'

# ---------- brand and asset slots ----------
BRAND_LOGO = '<img src="assets/images/logo-horizontal.png" alt="" width="960" height="167">'
BRAND_LINK = f'<a class="brand" href="./" aria-label="GuideShift home">{BRAND_LOGO}</a>'

def slot(name, alt, w, h, cls="", eager=False, label="Image coming soon"):
    """A picture slot. Drop the file with this exact name into assets/images/ and it appears. Until then a branded placeholder shows."""
    lazy = "" if eager else ' loading="lazy"'
    c = ("slot " + cls).strip()
    return (f'<div class="{c}" style="--ar:{w}/{h}"><img src="assets/images/{name}" alt="{html.escape(alt)}" width="{w}" height="{h}"{lazy} decoding="async">'
            f'<div class="slot-ph" aria-hidden="true"><span>{label}</span></div></div>')

def shot(name, alt, w, h, cap, cls=""):
    return f'<figure class="shot">{slot(name, alt, w, h, cls)}<figcaption>{cap}</figcaption></figure>'

# ---------- shared parts ----------
DEVICES = [
    ("quest", "Meta Quest 3 / 3S", "Mixed-reality guidance and hands-on training.", "White Quest-style headset with three front sensor cutouts"),
    ("hololens", "Microsoft HoloLens 2", "Hands-free instructions on your existing headsets.", "HoloLens-style headset with a clear visor and padded headband"),
    ("pico", "PICO 4 series", "Guide Player on PICO 4, 4 Ultra and 4 Enterprise.", "PICO-style headset with a glossy black visor and white strap"),
    ("magicleap", "Magic Leap", "Spatial instructions on enterprise AR hardware.", "Magic Leap-style glasses with translucent lenses"),
    ("htc-vive", "HTC VIVE", "Ask our team which VIVE model and configuration fit your rollout.", "Illustration of a graphite HTC VIVE headset"),
    ("openxr", "Other OpenXR headsets", "Talk to us about compatibility with your headset.", "Mixed-reality headset and two controllers"),
    ("android", "Android phones and tablets", "Run guides on handheld devices.", "Rugged Android phone and tablet side by side"),
    ("browser", "Web browser", "Create and manage guides in Guide Studio on a computer.", "Laptop displaying a browser-based guide editor"),
]

def nav_link(href, name, current):
    active = ' aria-current="page"' if href == current else ''
    return f'<a href="{href}"{active}>{name}</a>'

def dropdown(label, links, current):
    items = "".join(nav_link(href, name, current) for href, name in links)
    return f'<details class="nav-dropdown"><summary>{label}</summary><div class="nav-panel">{items}</div></details>'

def navigation(current):
    devices = [("platform.html#devices", "All devices")]
    devices.extend((f"platform.html#{key}", name) for key, name, _, _ in DEVICES)
    return "".join([
        nav_link("platform.html", "Platform", current), dropdown("Devices", devices, current),
        nav_link("pricing.html", "Pricing", current),
        nav_link("security.html", "Security", current),
        dropdown("Company", [("about.html", "About Us"), ("partners.html", "Our Partners"), ("contact.html", "Contact Us")], current),
        '<div class="nav-actions">'
        + nav_link("migration.html", "D365 migration", current)
        + '<a href="contact.html#trial">Start free trial</a></div>',
    ])

def icon(d): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I_PEN = icon('<path d="M4 20l4-1 11-11-3-3L5 16z"/>')
I_RUN = icon('<path d="M3 10a9 9 0 0 1 18 0v4a3 3 0 0 1-3 3h-2l-2-2h-4l-2 2H6a3 3 0 0 1-3-3z"/>')
I_HELP = icon('<path d="M4 18v-5a8 8 0 0 1 16 0v5"/><rect x="3" y="14" width="4" height="6" rx="1"/><rect x="17" y="14" width="4" height="6" rx="1"/>')

LINKEDIN = "https://www.linkedin.com/company/guideshift"
OFFICE = "International Media Production Zone"

PAGE_TMPL = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%TITLE%%</title>
<meta name="description" content="%%DESC%%">
<meta name="theme-color" content="#F4F5F6">
%%FORMS_META%%
<link rel="canonical" href="%%CANON%%">
%%HOME_REDIRECT%%
<meta property="og:title" content="%%TITLE%%">
<meta property="og:description" content="%%DESC%%">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GuideShift">
<meta property="og:image" content="%%SITE_URL%%assets/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/montserrat-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/montserrat-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>(function(){try{if(sessionStorage.getItem('gs-pl')){document.documentElement.className+=' pl-skip';}else{sessionStorage.setItem('gs-pl','1');}}catch(e){}window.__plStart=Date.now();})();</script>
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<div id="preloader" class="preloader" aria-hidden="true"><div class="pl-inner">%%BRAND_LOGO%%<div class="pl-bar"><span></span></div></div></div>
<a class="skip" href="#main">Skip to content</a>
%%DRAFT%%<div class="notice" id="notice"><span id="ntext">Microsoft ends Dynamics 365 Guides and Remote Assist on 31 December 2026</span><strong id="days"></strong><a href="migration.html">Plan your move</a></div>
<header class="site"><div class="wrap hd">
%%BRAND_LINK%%
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mainnav" aria-label="Menu"><span></span></button>
<nav class="main" id="mainnav" aria-label="Main">%%NAV%%</nav>
</div></header>
<main id="main">
%%BODY%%
</main>
<footer class="site"><div class="wrap">
<div class="fcols">
<div><a class="brand" href="./" aria-label="GuideShift home"><img src="assets/images/logo-horizontal-light.png" alt="" width="960" height="167"></a>
<p style="margin-top:16px;max-width:36ch">Step-by-step work instructions on headsets, phones and tablets, with a live expert one call away.</p>
<p>Email: <a href="mailto:%%EMAIL%%">%%EMAIL%%</a><br>%%OFFICE%%<br><a href="%%LI%%">LinkedIn</a></p>
</div>
<div><h4>Product</h4><ul><li><a href="platform.html">Platform</a></li><li><a href="platform.html#devices">Devices</a></li><li><a href="./#industries">Industries</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="security.html">Security and compliance</a></li><li><a href="platform.html#specs">Technical specifications</a></li><li><a href="pricing.html#downloads">Downloads</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="partners.html">Our partners</a></li><li><a href="contact.html">Contact us</a></li></ul><h4 style="margin-top:18px">Moving from D365</h4><ul><li><a href="migration.html">D365 Guides migration</a></li><li><a href="migration.html#faq">FAQ</a></li></ul></div>
<div><h4>Get started</h4><ul><li><a href="contact.html#trial">14-day free trial</a></li><li><a href="contact.html#book">Book a demo</a></li><li><a href="contact.html">Ask for a quote</a></li><li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms of service</a></li><li><a href="cookies.html">Cookies</a></li></ul></div>
</div>
<div class="legal">© 2026 GuideShift. All rights reserved. Microsoft, Dynamics 365 and HoloLens are trademarks of Microsoft Corporation. Meta Quest, Pico, Magic Leap and HTC VIVE are trademarks of their owners. GuideShift is independent and is not affiliated with or endorsed by Microsoft.</div>
</div></footer>
<script src="assets/site.js" defer></script>
</body>
</html>
"""

def page(fname, title, desc, body, current=None, draft=False):
    nav = navigation(current)
    form_meta = ""
    if FORM_KEYS and fname in ("contact.html", "partners.html"):
        form_meta = f'<meta name="web3forms-keys" content="{html.escape(FORM_KEYS, quote=True)}">'
    is_home = fname == "index.html"
    canon = SITE_URL + ("" if is_home else fname)
    home_redirect = r"""<script>
const homeUrl = new URL(location.href);
const homePath = homeUrl.pathname.replace(/\/index(?:\.html)?$/, "/");
if (homeUrl.protocol !== "file:" && homePath !== homeUrl.pathname) {
    homeUrl.pathname = homePath;
    location.replace(homeUrl);
}
</script>""" if is_home else ""
    draftbar = '<div class="draftbar">Draft for legal review. Do not publish this page until it has been checked.</div>\n' if draft else ""
    doc = (PAGE_TMPL.replace("%%TITLE%%", title).replace("%%DESC%%", html.escape(desc)).replace("%%CANON%%", canon)
           .replace("%%SITE_URL%%", SITE_URL).replace("%%HOME_REDIRECT%%", home_redirect)
           .replace("%%DRAFT%%", draftbar).replace("%%BRAND_LOGO%%", BRAND_LOGO)
           .replace("%%BRAND_LINK%%", BRAND_LINK).replace("%%NAV%%", nav).replace("%%BODY%%", body)
           .replace("%%FORMS_META%%", form_meta).replace("%%EMAIL%%", EMAIL).replace("%%OFFICE%%", OFFICE).replace("%%LI%%", LINKEDIN))
    open(os.path.join(OUT, fname), "w").write(doc)

def table(cls, heads, rows):
    th = "".join(f"<th>{h}</th>" for h in heads)
    tr = "".join("<tr>" + "".join(f'<td data-l="{heads[i]}"{" class=y" if c in ("Supported", "Live") else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tbl"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

CTA = f'''<section class="cta band"><div class="wrap">
<div><h2>Get started with GuideShift today</h2><p>Try GuideShift free for 14 days on your own content. No credit card. Bring a real procedure and see it running on a headset.</p></div>
<div class="btns" style="margin:0"><a class="btn pri" href="contact.html#trial">Start free trial</a><a class="btn sec" href="contact.html">Talk to our team</a></div>
</div></section>'''

RATES = {
    "essential": {"yearly": (75, 105), "monthly": (85, 110)},
    "professional": {"yearly": (99, 130), "monthly": (110, 140)},
}

def plan_price(plan):
    yearly, yearly_reference = RATES[plan]["yearly"]
    monthly, monthly_reference = RATES[plan]["monthly"]
    return (f'<div class="plan-rate" data-yearly="{yearly}" data-monthly="{monthly}" '
            f'data-yearly-reference="{yearly_reference}" data-monthly-reference="{monthly_reference}">'
            f'<span class="reference-label">Was <s class="reference-price" aria-label="Previous price ${yearly_reference}">${yearly_reference}</s></span>'
            f'<span class="price">${yearly}</span></div>'
            '<div class="unit billing-unit">per seat per month, billed yearly</div>')

PLANS = f'''<p class="pricing-offer"><strong>Limited offer</strong> on Essential and Professional</p>
<fieldset class="billing-switch"><legend>Billing period</legend>
<label><input type="radio" name="billing" value="yearly" checked><span>Yearly</span></label>
<label><input type="radio" name="billing" value="monthly"><span>Monthly</span></label>
</fieldset><div class="plans">
<div class="plan"><h3>Essential</h3>{plan_price("essential")}
<ul class="ticks"><li>Guide Studio browser authoring</li><li>Guide Player on headsets, phones and tablets</li><li>Run history and analytics</li><li>Printable QR anchors</li><li>Free import of Dynamics 365 Guides</li><li>Email support</li></ul>
<a class="btn sec" href="contact.html#trial">Start free trial</a></div>
<div class="plan pop"><span class="tag">Most popular</span><h3>Professional</h3>{plan_price("professional")}
<ul class="ticks"><li><b>Everything in Essential</b></li><li>Remote Assist: live video with an expert</li><li>Drawing and file sharing during calls</li><li>Guided migration assessment and written plan</li><li>Priority help during rollout</li></ul>
<a class="btn pri" href="contact.html#trial">Start free trial</a></div>
<div class="plan"><h3>Enterprise</h3><div class="price">Custom</div><div class="unit">quoted per contract, site licence available</div>
<ul class="ticks"><li><b>Everything in Professional</b></li><li>Hosting to your security policy</li><li>Custom XR training and 3D production</li><li>Volume pricing for large teams</li><li>A named contact</li></ul>
<a class="btn sec" href="contact.html">Ask for a quote</a></div>
</div>'''

class Industry(NamedTuple):
    key: str
    name: str
    headline: str
    challenge: str
    solution: str
    workflow: tuple[str, str, str]
    measure: str
    image_alt: str

    @property
    def href(self):
        return f"industry-{self.key}.html"


INDUSTRIES = [
    Industry(
        "automotive", "Automotive", "Keep changeovers consistent across shifts",
        "Model changes can send operators looking for the right setup sheet while the line is waiting to restart.",
        "Publish a guide for each variant with reference photos, setup checks and a place for the operator to confirm each step.",
        ("Choose the next model and scan its guide’s QR card.",
         "Follow the fixture and tooling checks in sequence.",
         "Record first-piece approval and review the run at shift handover."),
        "Compare changeover duration, first-piece rechecks and the steps that operators repeat.",
        "Technician checking a vehicle body beside industrial assembly robots",
    ),
    Industry(
        "manufacturing", "Industrial manufacturing", "Make machine setup repeatable",
        "The order of checks and the exact setup can vary between lines, even when teams share one written procedure.",
        "Build a station-specific setup guide with branching questions, photos of each check and a run record supervisors can review.",
        ("Open the setup guide at the station.",
         "Verify tooling and settings against the guide for that machine.",
         "Record the first inspection and route any issue to the supervisor."),
        "Track setup time, repeated checks and differences in how shifts complete the same procedure.",
        "Technician inspecting a machined metal part under a task light",
    ),
    Industry(
        "aerospace", "Aerospace", "Put inspection references at the equipment",
        "Technicians working around complex assemblies can lose time moving between the equipment, diagrams and requests for a second opinion.",
        "Show the approved reference image for each inspection point. If a finding is unclear, use Remote Assist to give an expert a live view.",
        ("Identify the inspection point using the guide and reference photo.",
         "Record the observation against the approved maintenance procedure.",
         "Escalate an unclear finding and retain the run for review."),
        "Review incomplete checks, repeat inspections and time spent waiting for expert input.",
        "Aerospace technician inspecting an exposed jet engine",
    ),
    Industry(
        "medical", "Medical devices", "Teach one service sequence across sites",
        "Field engineers need the right calibration sequence for each device model, especially after a procedure changes.",
        "Build versioned training and service guides with reference photos, model-specific branches and a record of checks for review.",
        ("Select the device model and confirm the service kit.",
         "Follow the approved calibration checks and record the readings.",
         "Capture supervisor sign-off in the training record."),
        "Review training sign-offs, missed checks and repeat service visits.",
        "Laboratory technician working with a bench-top medical device",
    ),
    Industry(
        "agriculture", "Agricultural machinery", "Put service guides within reach in the field",
        "Field teams often work far from a workshop, with limited connectivity and several equipment variants to support.",
        "Download the relevant service guide before heading out. The technician can follow the checks offline and sync the run when reconnected.",
        ("Download the guide for the machine before leaving the depot.",
         "Follow the inspection steps and note the parts that need attention.",
         "Sync the run and share the findings when back online."),
        "Track time spent finding the right procedure, repeat visits and incomplete field inspections.",
        "Field technician servicing a green tractor",
    ),
    Industry(
        "semiconductor", "Semiconductor equipment", "Prepare technicians for the cleanroom",
        "Access to production tools is limited, so new technicians may have few chances to learn a maintenance sequence before a service window.",
        "Use visual guides for rehearsal, then give technicians a sequenced reference at the tool and let supervisors review completed runs.",
        ("Rehearse the approved sequence with a guide away from the tool.",
         "Open the maintenance checklist at the assigned workstation.",
         "Record the checks and flag any step that needs supervisor review."),
        "Compare time to training sign-off and review which steps trainees repeat most often.",
        "Technician in cleanroom equipment inspecting a multicolour semiconductor wafer",
    ),
    Industry(
        "printing", "Printing machinery", "Repeat the right press setup for each job",
        "Substrate and colour changes introduce new settings, and a shift handover can leave out a check that matters for the next run.",
        "Publish setup guides by job type with reference images, branching by substrate, and a place to record the test print check.",
        ("Select the job and confirm the substrate and ink settings.",
         "Follow the setup guide and compare the test print with the reference.",
         "Record the approved setup for the next shift."),
        "Track setup duration, test-print rechecks and the adjustments that recur across jobs.",
        "Print technician inspecting a colour proof beside ink rollers",
    ),
    Industry(
        "data-centers", "Data centres", "Make rack work easier to hand over",
        "Similar-looking racks and components can slow down a replacement when the technician has to cross-check several references.",
        "Link rack-specific guides to QR markers and include component reference photos, verification steps and a run record for handover.",
        ("Confirm the rack and component against the reference.",
         "Follow the approved replacement procedure and post-installation checks.",
         "Record the status for the operations team before closing the job."),
        "Review verification misses, repeat work and the time it takes the next shift to confirm what changed.",
        "Engineer inspecting blue and amber network cabling in a server rack",
    ),
]


def industry_image(industry, thumbnail=False):
    alt = "" if thumbnail else industry.image_alt
    return (f'<img src="assets/images/industry-{industry.key}.webp" alt="{html.escape(alt)}" '
            'width="436" height="436" loading="lazy" decoding="async">')


def industry_explorer():
    choices = []
    panels = []
    for i, industry in enumerate(INDUSTRIES):
        panel_id = f"industry-overview-{industry.key}"
        choices.append(
            f'<a class="industry-choice" id="industry-tab-{industry.key}" href="{industry.href}" '
            f'data-tab-target="{panel_id}">{industry_image(industry, thumbnail=True)}'
            f'<span>{industry.name}</span></a>'
        )
        hidden = " hidden" if i else ""
        panels.append(f"""
<article class="industry-panel" id="{panel_id}"{hidden}>
<div class="industry-media">{industry_image(industry)}</div>
<div class="industry-copy">
<h3>{industry.headline}</h3>
<dl class="industry-details">
<div><dt>The challenge</dt><dd>{industry.challenge}</dd></div>
<div><dt>How GuideShift helps</dt><dd>{industry.solution}</dd></div>
</dl>
<a class="text-action" href="{industry.href}">Explore {industry.name.lower()} <span aria-hidden="true">→</span></a>
</div>
</article>""")
    return ('<div class="industry-selector" data-tablist aria-label="Choose an industry">' + "".join(choices) + '</div>'
            '<div class="industry-stage">' + "".join(panels) + '</div>')


def industry_page(industry):
    steps = "".join(f"<li>{step}</li>" for step in industry.workflow)
    return f"""
<section class="band industry-hero"><div class="wrap">
<nav class="industry-breadcrumb" aria-label="Breadcrumb"><a href="./#industries">Industries</a> <span aria-hidden="true">/</span> <span aria-current="page">{industry.name}</span></nav>
<div class="industry-intro">
<div><h1>{industry.headline}</h1>
<div class="btns"><a class="btn pri" href="contact.html#book">Book a demo</a></div></div>
<div class="industry-media">{industry_image(industry)}</div>
</div>
</div></section>
<section class="band industry-story"><div class="wrap">
<div class="industry-story-grid">
<article class="industry-story-card"><h2>The challenge</h2><p>{industry.challenge}</p></article>
<article class="industry-story-card"><h2>How GuideShift helps</h2><p>{industry.solution}</p><a class="text-action" href="platform.html">See how the platform works <span aria-hidden="true">→</span></a></article>
</div>
<div class="industry-workflow">
<h2>Example workflow</h2><ol>{steps}</ol>
<div class="industry-measure"><h3>What to measure</h3><p>{industry.measure}</p></div>
</div>
</div></section>
{CTA}"""


def device_cards():
    return "".join(
        f'<article class="device-card" id="{key}">'
        f'<img class="device-image" src="assets/images/device-{key}.webp" alt="{alt}" width="750" height="500" loading="lazy" decoding="async">'
        f'<div><h3>{name}</h3><p>{description}</p></div></article>'
        for key, name, description, alt in DEVICES
    )

WORKFLOW = [
    ("start", "Start with what you have",
     "Import an existing guide or choose a template for a new procedure.",
     "Printed maintenance procedure beside a laptop with saved guides"),
    ("author", "Build the guide",
     "Add instructions, reference photos, branching questions and 3D parts in Guide Studio.",
     "An engineer authors work instructions on a laptop"),
    ("publish", "Publish at the station",
     "Publish the guide and place its printed QR card at the equipment.",
     "Technician attaching a printed QR marker to equipment"),
    ("run", "Follow each step",
     "Scan the QR card and run the guide on a supported headset or mobile device.",
     "Technician following a guide in a mixed reality headset"),
    ("improve", "Support and improve",
     "Connect workers with an expert and use run records to refine difficult steps.",
     "Remote expert annotating a live equipment view"),
]

HERO_VIEWS = [
    ("industry-manufacturing.webp", "Inspect", "industry-manufacturing.html"),
    ("path-author.webp", "Author", "platform.html#studio"),
    ("hero-technician.webp", "Guide the work", "platform.html#player"),
    ("remote-assist-call.webp", "Support", "platform.html#assist"),
    ("analytics-dashboard.webp", "Improve", "platform.html#analytics"),
]


def workforce_gallery():
    panels = []
    for index, (image, label, href) in enumerate(HERO_VIEWS):
        priority = ' fetchpriority="high"' if index == 2 else ''
        panels.append(
            f'<a class="workforce-panel" href="{href}"><img src="assets/images/{image}" alt="" decoding="async"{priority}>'
            f'<span>{label}</span></a>'
        )
    return "".join(panels)


def workflow_cards():
    return "".join(
        f'<li class="workflow-step"><img src="assets/images/workflow-{key}.webp" alt="{alt}" width="600" height="480" loading="lazy" decoding="async">'
        f'<div><span class="workflow-number" aria-hidden="true">{index:02}</span><h3>{title}</h3><p>{copy}</p></div></li>'
        for index, (key, title, copy, alt) in enumerate(WORKFLOW, start=1)
    )


# ---------- index ----------
index = f'''
<section class="workforce-hero" aria-labelledby="workforce-title">
<div class="wrap">
<h1 id="workforce-title">Make work <span>guided.</span></h1>
<p class="lead">Give your workforce the next step, right where the work happens. Build visual instructions, run them on headsets or mobile devices, and bring in an expert when they need help.</p>
<div class="btns"><a class="btn pri" href="contact.html#trial">Start your free trial <span aria-hidden="true">→</span></a><a class="btn sec" href="#workflow">See how it works</a></div>
<nav class="workforce-gallery" aria-label="Explore GuideShift features">{workforce_gallery()}</nav>
</div>
</section>

<section class="pillars" aria-label="Key facts"><div class="wrap">
<div class="pillar"><h3>Browser-based authoring</h3><p>Build and publish guided procedures in Guide Studio.</p></div>
<div class="pillar"><h3>Headsets, tablets and phones</h3><p>Quest, HoloLens 2, Pico, Magic Leap and Android.</p></div>
<div class="pillar"><h3>Cloud or on-premises</h3><p>Hosted by us or on your own servers.</p></div>
<div class="pillar"><h3>Specialists in-house</h3><p>Engineers, 3D artists and domain experts.</p></div>
</div></section>

<section class="band pathways" id="get-started-paths" aria-labelledby="paths-title"><div class="wrap">
<div class="sechead"><h2 id="paths-title">Two ways to get started</h2><p class="lead">Build a guide from the procedures you use today, or bring your existing Dynamics 365 Guides library into GuideShift.</p></div>
<div class="path-map">
<article class="path-card">
<div class="path-visual"><img src="assets/images/path-author.webp" alt="Engineer turning a paper procedure into a digital guide at a workbench" width="1000" height="562" loading="lazy" decoding="async"></div>
<div class="path-body"><h3>Build your first guide</h3><p>Start with a walkthrough or inspection template. Add your steps, reference photos and decisions, then publish the guide to your devices.</p>
<a class="text-action" href="platform.html#studio">Explore Guide Studio <span aria-hidden="true">→</span></a></div>
</article>
<article class="path-card">
<div class="path-visual"><img src="assets/images/path-migrate.webp" alt="Workstation showing a guide import review beside a mixed reality headset" width="1000" height="562" loading="lazy" decoding="async"></div>
<div class="path-body"><h3>Bring your existing guides</h3><p>Import your Dynamics 365 Guides exports, check the import report and update any media before you publish.</p>
<a class="text-action" href="migration.html">Plan your migration <span aria-hidden="true">→</span></a></div>
</article>
</div>
<div class="path-tools">
<h3>What both paths give you</h3>
<ul><li><a href="platform.html#studio">{I_PEN}<span><strong>Author</strong>Guide Studio</span></a></li>
<li><a href="platform.html#player">{I_RUN}<span><strong>Run</strong>Guide Player</span></a></li>
<li><a href="platform.html#assist">{I_HELP}<span><strong>Get help</strong>Remote Assist</span></a></li></ul>
</div>
</div></section>

<section class="band alt"><div class="wrap split">
<div><h2>Walk through GuideShift</h2><p class="lead" style="margin-top:14px">An author builds a guide in the browser, an operator runs it on a headset at the machine, and an expert joins a live call when the operator gets stuck.</p></div>
<div><ul class="ticks"><li>Guide Studio in the browser</li><li>Guide Player on Meta Quest 3</li><li>Remote Assist call with drawing in the operator's space</li></ul></div>
</div></section>

<section class="band workflow-band" id="workflow" aria-labelledby="workflow-title"><div class="wrap">
<div class="sechead"><h2 id="workflow-title">From procedure to headset</h2><p class="lead">Take one procedure from a written guide to the point of work, then improve it using feedback from the floor.</p></div>
<ol class="workflow-steps">{workflow_cards()}</ol>
</div></section>

<section class="band alt"><div class="wrap">
<div class="split">
<div><h2>The all in one platform built for your workforce</h2>
<p class="lead" style="margin-top:14px">Five modules that work together, with nothing to install for authors.</p>
<div class="g2" style="margin-top:24px">
<div><h3>Guide Studio</h3><p>Browser authoring with rich text, branching questions, a 3D toolkit and your own glTF models.</p></div>
<div><h3>Guide Player</h3><p>Steps and 3D parts anchored to a printed QR card. Works offline. Sign in by badge or code, never a password.</p></div>
<div><h3>Remote Assist</h3><p>The expert sees the technician's view, draws in their space, freezes, sends a photo and records the call.</p></div>
<div><h3>Training and analytics</h3><p>Trainees without accounts, step-by-step run records, sign-off, CSV export, and the steps where people struggle.</p></div>
<div><h3>Fleet</h3><p>Add headsets with a code, start a guide remotely and watch it live.</p></div>
</div>
<div class="btns"><a class="btn sec" href="platform.html">See every module</a></div></div>
<div>{shot("guide-studio.webp", "Laptop displaying an illustrated guide editor with a 3D pump and a step list", 1600, 935, "Guide Studio concept showing steps, a 3D stage and the inspector.")}
<div style="margin-top:20px">{shot("guide-player-quest.webp", "Illustrated headset view of a pump with a spatial step card", 1088, 608, "Guide Player concept showing a spatial step card.")}</div></div>
</div>
</div></section>


<section class="band industry-band" id="industries" aria-labelledby="industries-title"><div class="wrap">
<div class="sechead"><h2 id="industries-title">Industries we serve</h2><p class="lead">Explore how teams use GuideShift to tackle common challenges, from line changeovers to field service.</p></div>
{industry_explorer()}
</div></section>


<section class="band alt"><div class="wrap">
<div class="sechead"><h2>Simple plans, per seat</h2><p class="lead">A seat is one named person with a login. Trainees sign in with a QR badge and are free. 14-day free trial, no credit card.</p></div>
{PLANS}
<p class="cap" style="margin-top:18px">Prices in US dollars. <a href="pricing.html#compare">Compare monthly costs</a></p>
</div></section>
{CTA}'''
page("index.html", "GuideShift | Work instructions on every headset",
     "Step-by-step work instructions on Meta Quest 3, HoloLens 2, Pico, Magic Leap and Android. Create guided procedures and call an expert with Remote Assist.", index)

# ---------- industry detail pages ----------
for industry in INDUSTRIES:
    page(industry.href, f"{industry.name} Work Instructions | GuideShift",
         industry.solution, industry_page(industry))

# ---------- platform ----------
def module_gallery(key, label, views):
    tabs = []
    panels = []
    for index, (name, figure) in enumerate(views, start=1):
        panel_id = f"{key}-view-{index}"
        tabs.append(
            f'<button type="button" id="{panel_id}-tab" data-tab-target="{panel_id}">{name}</button>'
        )
        panels.append(f'<div class="module-view" id="{panel_id}">{figure}</div>')
    return (f'<div class="module-gallery"><div class="module-view-tabs" data-tablist aria-label="{label}" hidden>'
            + "".join(tabs) + '</div>' + "".join(panels) + '</div>')


def module(id_, title, intro, items, visual, rev=False):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'''<section class="band{' alt' if rev else ''}" id="{id_}" aria-labelledby="{id_}-title"><div class="wrap split{' rev' if rev else ''}">
<div><h2 id="{id_}-title">{title}</h2><p class="lead" style="margin-top:14px">{intro}</p><ul class="ticks">{lis}</ul></div>
<div>{visual}</div></div></section>'''

platform = f'''
<section class="platform-hero" aria-labelledby="platform-title"><div class="wrap platform-intro">
<div class="platform-intro-copy">
<h1 id="platform-title">From the browser <span>to the work floor.</span></h1>
<p class="lead">Author in Guide Studio, put each step in reach with Guide Player, and connect your workforce to live experts when the work calls for it.</p>
<div class="btns"><a class="btn pri" href="#studio">Explore the platform <span aria-hidden="true">↓</span></a><a class="btn sec" href="contact.html#book">Book a demo</a></div>
</div>
<div class="platform-showcase">
<figure class="platform-field"><img src="assets/images/hero-technician.webp" alt="Technician using spatial work instructions beside an industrial pump" width="1500" height="816" decoding="async"><figcaption>Guide Player</figcaption></figure>
<figure class="platform-editor"><img src="assets/images/guide-studio.webp" alt="Illustration of the browser guide editor with a pump model" width="900" height="526" decoding="async"><figcaption>Guide Studio</figcaption></figure>
</div>
</div></section>
{module("studio", "Guide Studio: author in the browser", "Build procedures with nothing to install. Authors need no programming or 3D skills.",
 ["Tasks and steps in rich text, with a media library", "Question steps whose answers branch, shown on a visual flow view", "3D toolkit plus your own glTF models: style, tap to advance, hide or highlight pieces, play animation", "Blank, Walkthrough and Inspection starters", "Preview exactly what the operator will see", "Available in 20 languages, including Arabic and English", "Import Dynamics 365 Guides .guide exports, with a report of anything to review"],
 module_gallery("studio", "Guide Studio views", [
     ("3D editor", shot("studio-editor.webp", "Guide Studio editor with the step list, 3D stage and inspector", 900, 554, "Illustration of editing steps around a 3D model.")),
     ("Branching flow", shot("flow-view.webp", "Branching questions and steps shown as a flowchart", 900, 562, "Illustration of how answers determine the next step.")),
 ]))}
{module("player", "Guide Player: hands-free at the machine", "The operator scans the printed QR card on the equipment and the steps and 3D parts appear in place.",
 ["Runs on Meta Quest 3 / 3S, HoloLens 2, Pico, Magic Leap, other OpenXR headsets, and Android phones and tablets", "Printed QR anchoring: print at 100%, check the size, place it on the machine", "Downloaded guides keep working offline; runs sync when the device reconnects", "Sign in with a QR badge or a personal code, never a typed password", "Drafts stay with authors and managers until published"],
 shot("guide-player-quest.webp", "Illustrated headset view of a pump with a spatial step card", 1088, 608, "Illustrated view of an operator following a guide."), rev=True)}
{module("assist", "Remote Assist: an expert one call away", "When a technician is stuck, an expert sees exactly what they see and guides them through it.",
 ["Live video and voice from the technician's view", "Arrows, circles and notes drawn in the technician's space", "Freeze the picture, send a photo, share files", "Record the call for later review", "Works on every supported headset, phone and tablet", "Included in Professional and Enterprise; mix plans so only the people who need it pay for it"],
 shot("remote-assist-call.webp", "An expert drawing an arrow on a technician's live view during a Remote Assist call", 1600, 900, "Illustrated Remote Assist call with a live-view annotation."))}
{module("analytics", "Training and analytics", "Every guided run is recorded, so managers can sign people off and authors can fix the steps where people struggle.",
 ["Trainees without accounts: add them one by one, from existing accounts or a CSV file; each gets a QR badge", "Step-by-step run records with sign-off", "CSV export for audits and certification", "Runs over time, where people struggle, and whether each guide is headset-ready"],
 module_gallery("analytics", "Training and analytics views", [
     ("Training roster", shot("training-records.webp", "Training roster with trainees, QR badges and sign-off status", 900, 562, "Illustration of trainee progress, QR badges and sign-off status.")),
     ("Run analytics", shot("analytics-dashboard.webp", "Dashboard plotting training completion trends and difficult steps", 900, 506, "Illustration of run trends and steps that need more attention.")),
 ]), rev=True)}
{module("fleet", "Fleet: manage every headset", "Bring devices online in minutes and support people from a distance.",
 ["Add headsets with a code", "Start a guide remotely on a device", "Watch a run live", "Operator, Author and Manager roles"],
 shot("fleet-dashboard.webp", "The Fleet page listing headsets with their status and a live run", 1600, 900, "Illustrated fleet dashboard with headset status and live runs."))}

<section class="band alt" id="devices"><div class="wrap">
<div class="sechead"><h2>Supported devices</h2><p class="lead">Choose the hardware that suits each workspace.</p></div>
<div class="device-grid">{device_cards()}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="sechead"><h2>What replaces what in Dynamics 365</h2><p class="lead">Compare familiar workflows and see what GuideShift adds.</p></div>
{table("stack", ["Dynamics 365", "GuideShift"], [
("PC authoring app", "Web studio: rich text, 3D toolkit, branching, starters, live preview"),
("HoloLens operator app", "Guide Player on Quest 3 / 3S, HoloLens 2, Pico, Magic Leap, OpenXR headsets, Android phones and tablets"),
("3D parts and toolkit placement", "3D toolkit plus your own glTF models"),
("Question steps and branching", "Answers that branch, shown on a visual flow graph"),
("Dataverse storage", "Your own isolated workspace, hosted by GuideShift or on your own server"),
("Spatial and QR anchors", "Printed QR anchors"),
("Guides analytics", "Runs over time, where people struggle, headset readiness"),
("D365 Remote Assist", "Expert sees the technician's view; arrows, notes, freeze, photo, recording"),
("No equivalent", "Import of D365 .guide exports, with a report of every change"),
("No equivalent", "Headset fleet: add with a code, start a guide remotely, watch live"),
("No equivalent", "Training records: badge sign-in, step-by-step runs, sign-off, CSV export")])}
</div></section>

<section class="band alt" id="specs"><div class="wrap">
<div class="sechead"><h2>Technical specifications</h2><p class="lead">What IT and engineering teams usually ask before a pilot.</p></div>
{table("stack", ["Area", "Details"], [
("Authoring", "Guide Studio runs in a modern web browser. Nothing to install."),
("Devices", "Meta Quest 3 / 3S, HoloLens 2, Pico 4 / 4 Ultra / 4 Enterprise, Magic Leap, other OpenXR headsets, Android phones and tablets. Ask us about your HTC VIVE model."),
("GuideShift languages", "Available in 20 languages, including Arabic and English."),
("3D formats", "glTF / GLB. STEP, FBX and OBJ converted as a service."),
("Anchoring", "Printed QR anchors."),
("Offline", "Downloaded guides play offline; runs sync when the device reconnects."),
("Hosting", "Hosted by GuideShift in an isolated workspace, or on your own servers with one Docker install that runs with no internet access."),
("Sign-in on headsets", "QR badge or personal code, never a typed password. No default passwords; accounts lock after repeated wrong attempts."),
("Data export", "Guides as versioned JSON plus glTF; run records as CSV."),
("Compliance", "GDPR compliant. SOC 2 Type II report available under NDA.")])}
</div></section>


{CTA}'''
page("platform.html", "GuideShift Platform", "Guide Studio, Guide Player, Remote Assist, training analytics and fleet management in one platform, on every supported headset, phone and tablet.", platform, "platform.html")

# ---------- migration ----------
migration = f'''
<section class="hero pagehero"><div class="wrap">
<h1>Keep your Dynamics 365 Guides library</h1>
<p class="lead">Microsoft ends Dynamics 365 Guides and Remote Assist on 31 December 2026. Bring your guides across as working guides, keep your HoloLens 2 headsets, and add the devices you can buy today.</p>
<div class="btns"><a class="btn pri" href="contact.html#trial">Try it on one of your guides</a><a class="btn sec" href="contact.html">Plan your migration with us</a></div>
</div></section>

<section class="band"><div class="wrap">
<div class="sechead"><h2>Why move now</h2><p class="lead">Every D365 Guides customer has to move, and Microsoft's own tooling only copies guides between Dataverse environments.</p></div>
{table("stack", ["What is happening", "When", "What it means for you"], [
("D365 Guides and D365 Remote Assist end of support (<a href=\"https://learn.microsoft.com/en-us/dynamics365/mixed-reality/guides/faq\">Microsoft FAQ</a>)", "31 Dec 2026", "The apps stop being available and authored guides stop running"),
("HoloLens 2 discontinued, with no successor", "Late 2024", "The only D365 Guides headset can no longer be bought"),
("No Microsoft exit path", "", "Microsoft's tooling only copies guides from one Dataverse to another")])}
</div></section>

<section class="band alt"><div class="wrap split">
<div><h2>How the import works</h2>
<ul class="ticks" style="margin-top:18px">
<li><b>Export.</b> Export each guide from Dynamics 365 Guides as a .guide package, or several in a .zip.</li>
<li><b>Upload.</b> Press Import from D365 in Guide Studio and upload. No Microsoft credentials: the exported file is all that reaches us.</li>
<li><b>Review.</b> You get a working guide and an import report. Anything that could not come across exactly is listed for the author to check.</li>
<li><b>Refine and deploy.</b> Re-upload images and videos, print QR anchors, and publish to your devices.</li></ul></div>
<div>{shot("import-report.webp", "The import report listing the items that could not be carried across exactly", 900, 454, "Illustrated import report with review and completion states.")}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="g2">
<div class="card"><h3>What comes across</h3><ul class="ticks"><li>Tasks and steps</li><li>Branching</li><li>3D models</li><li>Object anchors become printed QR anchors</li></ul></div>
<div class="card"><h3>What you add again</h3><ul class="ticks"><li>Images and videos, because they are not in Microsoft's export</li><li>Anything listed in the import report for review</li></ul><p style="margin-top:12px">Nothing is silently dropped.</p></div>
</div>
</div></section>

<section class="band alt"><div class="wrap split">
<div><h2>Anchors become printed QR cards</h2>
<p class="lead" style="margin-top:14px">Dynamics 365 object anchors arrive as printable QR anchors. Print the card at 100% scale, fix it to the equipment, and the headset anchors the guide to it.</p>
<ul class="ticks"><li>Print at 100% scale and check the size against the printed ruler</li><li>High error correction, so a worn or dirty card still scans</li><li>One card per guide, reprintable at any time</li></ul></div>
<div style="max-width:380px;justify-self:center;width:100%">{shot("qr-marker.webp", "Gloved hand holding an example QR marker beside industrial equipment", 840, 840, "Example of a printed marker used beside equipment.")}</div>
</div></section>

<section class="band navyband"><div class="wrap">
<div class="sechead"><h2>Questions to ask any migration provider</h2><p class="lead">Several vendors can import D365 guides. These are the questions that separate them.</p></div>
<div class="g3">
<div class="card"><h3 style="color:#fff">What did not migrate?</h3><p>Ask for the list. GuideShift gives you an import report for every guide.</p></div>
<div class="card"><h3 style="color:#fff">What format do my guides leave in?</h3><p>GuideShift stores guides as versioned JSON and glTF that you can read without us.</p></div>
<div class="card"><h3 style="color:#fff">Can it run on our own servers?</h3><p>GuideShift can, on every plan, with no internet access needed.</p></div>
</div>
</div></section>

<section class="band"><div class="wrap split">
<div><h2>Migration help on every plan</h2>
<p class="lead" style="margin-top:14px">Importing is free on every plan. Professional and Enterprise add a guided migration assessment and a written plan, and our team can polish content for you.</p>
<ul class="ticks"><li>Guide library builds and polishing, quoted on request</li><li>3D model creation and optimisation for other headsets</li><li>Guide Backup of your current D365 content as a one-time add-on</li></ul>
<div class="btns"><a class="btn pri" href="contact.html">Book a migration assessment</a></div></div>
<div class="card" id="faq"><h3>FAQ</h3>{faq([
("Do you need our Microsoft credentials?", "No. The exported file is all that reaches us."),
("Will anything be lost?", "Nothing is silently dropped. Anything that could not come across exactly is listed in the import report for the author to check."),
("How long does it take?", "The import itself is quick. The whole move depends on how many guides you have and how much refinement you want; the assessment scopes it."),
("Can you pull straight from our D365 tenant?", "Not yet; it is on the roadmap. File import works today."),
("Can we keep our HoloLens 2 headsets?", "Yes. Guide Player and Remote Assist run on them."),
("What does migration cost?", "Importing is free on every plan. Guide Backup and content polishing are quoted on request.")])}</div>
</div></section>
{CTA}'''
page("migration.html", "Dynamics 365 Guides Migration", "Move your Dynamics 365 Guides library to GuideShift before 31 December 2026. Free import, an import report for every guide, and your HoloLens 2 headsets stay in service.", migration, "migration.html")

# ---------- pricing ----------
pricing = f'''
<section class="hero pagehero"><div class="wrap">
<h1>Simple plans, per seat</h1>
<p class="lead">Every plan includes the browser studio, the headset app, QR anchoring, run history and analytics, free D365 import, and the choice of cloud or on-premises hosting. Try it free for 14 days with your own content, no credit card.</p>
</div></section>
<section class="band"><div class="wrap">
{PLANS}
<p class="cap" style="margin-top:18px">Prices in US dollars, per seat per month. Pricing as of December 2026.</p>
</div></section>
<section class="band" id="compare"><div class="wrap">
<div class="sechead"><h2>Compare monthly costs</h2><p class="lead">Enter your active users and the people who need Remote Assist. GuideShift adds no separate Remote Assist fee in this estimate.</p></div>
<div class="split" style="align-items:start">
<div class="card">
<div class="f"><label for="c-users">Active users</label><input id="c-users" type="number" min="0" step="1" value="15" inputmode="numeric"></div>
<div class="f" style="margin-top:14px"><label for="c-ra">Remote Assist</label><input id="c-ra" type="number" min="0" max="15" step="1" value="3" inputmode="numeric"></div>
<p class="formnote" style="margin-top:14px">Microsoft estimate: $65 per active user plus $65 per Remote Assist user. GuideShift uses the selected Essential billing rate and adds $0 for Remote Assist.</p>
</div>
<div class="card dark" aria-live="polite"><p>Microsoft, per month</p><div class="price" id="c-ms">$1,170</div>
<p style="margin-top:22px">GuideShift, per month</p><div class="price" id="c-gs">$1,125</div>
<p style="margin-top:22px;color:#fff;font-weight:600" id="c-save">GuideShift is $45 less per month, or $540 per year.</p></div>
</div>
</div></section>
<section class="band" id="downloads"><div class="wrap">
<div class="sechead"><h2>Take it to your team</h2><p class="lead">Download the one-pager and pricing sheet to share with your manager, IT and purchasing.</p></div>
<div class="g2">
<a class="card" style="text-decoration:none;color:inherit" href="downloads/GuideShift-Sales-One-Pager.pdf"><h3>GuideShift one-pager (PDF)</h3><p>What GuideShift does, the modules, devices and hosting options on one page.</p><span class="btn sec">Download</span></a>
<a class="card" style="text-decoration:none;color:inherit" href="downloads/GuideShift-Pricing-Sheet.pdf"><h3>Pricing sheet (PDF)</h3><p>Compare yearly and monthly rates for Essential and Professional.</p><span class="btn sec">Download</span></a>
</div></div></section>
<section class="band"><div class="wrap" style="max-width:860px">
<h2 style="margin-bottom:18px">Pricing questions</h2>{faq([
("What counts as a seat?", "One named person with a login: an Operator, Author or Manager. Trainees who sign in on a headset with a QR badge are free and unlimited."),
("Is there a free trial?", "Yes, 14 days with your own content, no credit card."),
("How is the comparison calculated?", "The estimate uses the Essential rate for active users and shows no separate GuideShift Remote Assist fee."),
("Is on-premises hosting extra?", "No. Every plan can run hosted by GuideShift or on your own servers."),
("Is there volume pricing?", "Yes, on Enterprise. Talk to the team for a quote."),
("Is the D365 import charged?", "No. Importing D365 guides is free on every plan.")])}
</div></section>
{CTA}'''
page("pricing.html", "GuideShift Pricing", "Essential from $75 and Professional from $99 per seat per month, Enterprise on quote. Trainees free, D365 import free, cloud or on-premises on every plan, 14-day free trial.", pricing, "pricing.html")

# ---------- security ----------
security = f'''
<section class="hero pagehero"><div class="wrap">
<h1>Security and compliance</h1>
<p class="lead">GuideShift is GDPR compliant, with a SOC 2 Type II report available under NDA. You choose where your data lives on every plan, and your guides stay readable without us.</p>
<div class="trust"><span class="chip ok">GDPR compliant</span><span class="chip ok">SOC 2 Type II</span><span class="chip ok">On-premises option</span><span class="chip ok">Works offline</span></div>
</div></section>
<section class="band"><div class="wrap">
<div class="g2">
<div class="card"><div class="badge"><div class="seal">GDPR</div><div><h3>GDPR compliant</h3>
<p>GuideShift processes personal data in line with the EU General Data Protection Regulation. We collect only what the product needs to work, such as user names, sign-ins and training records.</p>
<ul class="ticks"><li>Data processing agreement available for customers</li><li>Export or delete your data on request</li><li>On-premises installs keep all personal data on your network</li></ul></div></div></div>
<div class="card"><div class="badge"><div class="seal">SOC 2</div><div><h3>SOC 2 Type II</h3>
<p>GuideShift has a SOC 2 Type II report covering the controls that protect customer data.</p>
<ul class="ticks"><li>SOC 2 Type II report available under NDA</li><li>Each hosted customer works in an isolated workspace</li></ul></div></div></div>
</div>
</div></section>
<section class="band alt"><div class="wrap">
<div class="sechead"><h2>Your servers or ours, on every plan</h2><p class="lead">Hosting is your choice on Essential, Professional and Enterprise alike.</p></div>
<div class="g2">
<div class="card"><h3>Hosted by GuideShift</h3><p>We run it and keep it up to date; you only install the headset app. Each workspace is kept apart from every other.</p></div>
<div class="card dark"><h3>On your own servers</h3><p>One Docker install on your network. It works with no internet access, so nothing leaves the site. Built for sites with strict data rules.</p></div>
</div>
</div></section>
<section class="band"><div class="wrap">
<div class="g3">
<div><h3>Sign-in without passwords on headsets</h3><p>Accounts have no default passwords and lock after repeated wrong attempts. On headsets, people sign in with a QR badge or a personal code, never a typed password.</p></div>
<div><h3>No Microsoft credentials</h3><p>Migration needs only your exported .guide files. We never ask for access to your Microsoft tenant.</p></div>
<div><h3>No lock-in</h3><p>Guides are stored as versioned JSON plus glTF, readable without GuideShift. If you leave, your guides leave with you.</p></div>
<div><h3>Works offline</h3><p>Downloaded guides keep playing without a connection, and runs made offline are sent when the device reconnects.</p></div>
<div><h3>Roles and control</h3><p>Operator, Author and Manager roles. Drafts stay with authors and managers until they are published.</p></div>
<div><h3>Audit-ready records</h3><p>Step-by-step run records, sign-off and CSV export for audits and certification.</p></div>
</div>
</div></section>
<section class="cta band"><div class="wrap">
<div><h2>Need our security documentation?</h2><p>Ask for our SOC 2 Type II report (under NDA), data processing agreement or an on-premises architecture call.</p></div>
<div class="btns" style="margin:0"><a class="btn pri" href="contact.html">Contact us</a></div>
</div></section>'''
page("security.html", "GuideShift Security", "GuideShift is GDPR compliant with a SOC 2 Type II report available under NDA. Cloud or on-premises on every plan, offline operation, password-free headset sign-in, and no lock-in.", security, "security.html")

# ---------- contact ----------
contact = f"""
<section class="hero pagehero"><div class="wrap">
<h1>Contact Us</h1><p class="lead">Book a walkthrough, ask about a trial, or tell us what your team needs.</p>
<div class="btns"><a class="btn pri" href="#book">Book a demo</a><a class="btn sec" href="#message">Send a message</a></div>
</div></section>
<section class="band" id="book"><div class="wrap contact-layout">
<div><h2>Book a demo</h2><p>Request a 30-minute walkthrough. Choose a date and time in Greenwich Mean Time (GMT, UTC+00:00). Our team will reply to confirm availability.</p></div>
<form class="contact request-form" action="mailto:{CONTACT_RECIPIENTS}" method="post" enctype="text/plain" data-subject="GuideShift demo request">
<input type="checkbox" name="botcheck" hidden tabindex="-1" autocomplete="off">
<div class="f"><label for="demo-name">Full name</label><input id="demo-name" name="Name" required autocomplete="name"></div>
<div class="f"><label for="demo-email">Work email</label><input id="demo-email" name="Work email" type="email" required autocomplete="email"></div>
<div class="f"><label for="demo-date">Preferred date (GMT)</label><input id="demo-date" name="Preferred date (GMT)" type="date" required></div>
<div class="f"><label for="demo-time">Preferred time (GMT)</label><input id="demo-time" name="Preferred time (GMT)" type="time" required></div>
<div class="f full"><label for="demo-notes">What would you like to see? (optional)</label><textarea id="demo-notes" name="Demo notes" rows="3" maxlength="1000"></textarea></div>
<div class="f full"><button class="btn pri" type="submit">{DEMO_SUBMIT_LABEL}</button><p class="formnote">{FORM_DELIVERY_NOTE}</p><p class="formnote" role="status" data-status></p></div>
</form>
</div></section>
<section class="band alt" id="message"><div class="wrap contact-layout">
<div id="trial"><h2>Send us a message</h2><p>Contact us about a 14-day trial, a quote, or a general enquiry. For referrals, reselling or joint delivery, use our <a href="partners.html#apply">partnership form</a>.</p>
<address><a href="mailto:{EMAIL}">{EMAIL}</a><br>{OFFICE}<br><a href="{LINKEDIN}">GuideShift on LinkedIn</a></address></div>
<form class="contact request-form" action="mailto:{CONTACT_RECIPIENTS}" method="post" enctype="text/plain" data-subject="GuideShift enquiry">
<input type="checkbox" name="botcheck" hidden tabindex="-1" autocomplete="off">
<div class="f"><label for="message-name">Full name</label><input id="message-name" name="Name" required autocomplete="name"></div>
<div class="f"><label for="message-email">Work email</label><input id="message-email" name="Work email" type="email" required autocomplete="email"></div>
<div class="f full"><label for="message-body">Message</label><textarea id="message-body" name="Message" rows="4" required maxlength="2000"></textarea></div>
<div class="f full"><button class="btn pri" type="submit">Send message</button><p class="formnote">{FORM_DELIVERY_NOTE} See our <a href="privacy.html">privacy policy</a>.</p><p class="formnote" role="status" data-status></p></div>
</form>
</div></section>
"""
page("contact.html", "Contact GuideShift", "Start a 14-day free trial of GuideShift, book a demo or ask for a quote. Email Cs@guideshift.ltd.", contact, "contact.html")

# ---------- partners ----------
partners = f'''
<section class="hero pagehero"><div class="wrap partner-hero">
<div>
<h1>Our partners</h1>
<p class="lead">Bring guided work to your customers. Partner with GuideShift to help frontline teams adopt digital instructions, immersive training and live remote support.</p>
<div class="btns"><a class="btn pri" href="#apply">Become a partner <span aria-hidden="true">→</span></a><a class="btn sec" href="#partner-directory">Meet our partners</a></div>
</div>
<img class="partner-brand" src="assets/images/logo-full.png" alt="GuideShift logo" width="1305" height="1295">
</div></section>

<section class="band" id="partner-directory" aria-labelledby="partner-directory-title"><div class="wrap">
<div class="sechead"><h2 id="partner-directory-title">Ekson’s GuideShift partners</h2><p class="lead">Connect with ECC and UCG for consultancy, technology and project delivery.</p></div>
<div class="g2 partner-grid">
<article class="card partner-card">
<div class="partner-logo"><img src="assets/images/partner-ecc.png" alt="Eagles Communication Consultancy logo" width="720" height="207"></div>
<h3>Eagles Communication Consultancy</h3><p>ICT consultancy, enterprise systems and digital transformation services.</p>
<a class="text-action" href="https://www.ecc.ae/">Visit ECC</a>
</article>
<article class="card partner-card">
<div class="partner-logo"><img src="assets/images/partner-ucg.svg" alt="United Communication Group logo" width="994" height="298"></div>
<h3>United Communication Group</h3><p>Technology services across IT, communications, networking and software solutions.</p>
<a class="text-action" href="https://ucg.ae/">Visit UCG</a>
</article>
</div>
</div></section>

<section class="band alt" aria-labelledby="collaboration-title"><div class="wrap">
<div class="sechead"><h2 id="collaboration-title">Ways to work together</h2><p class="lead">For XR integrators, Microsoft solution providers and consultancies serving industrial customers.</p></div>
<div class="g3">
<article class="card"><h3>Refer</h3><p>Introduce customers who need guided work, immersive training or help moving their Dynamics 365 Guides library.</p></article>
<article class="card"><h3>Resell</h3><p>Include GuideShift in a wider technology offer for manufacturers, OEMs and field service teams.</p></article>
<article class="card"><h3>Deliver projects together</h3><p>Pair your implementation expertise with GuideShift to build guides, run pilots and support customer rollouts.</p></article>
</div>
</div></section>

<section class="band" aria-labelledby="ecosystem-title"><div class="wrap">
<div class="sechead"><h2 id="ecosystem-title">Technology ecosystem</h2><p class="lead">Platforms and hardware to consider when planning a GuideShift rollout.</p></div>
<ul class="technology-grid">
<li><a href="migration.html"><strong>Microsoft</strong><span>Dynamics 365 Guides migration and HoloLens 2</span></a></li>
<li><a href="platform.html#quest"><strong>Meta Quest</strong><span>Guide Player on Quest 3 and 3S</span></a></li>
<li><a href="platform.html#browser"><strong>HP</strong><span>Browser-based authoring on compatible workstations</span></a></li>
<li><a href="platform.html#magicleap"><strong>Magic Leap</strong><span>Spatial guides on enterprise AR hardware</span></a></li>
</ul>
</div></section>

<section class="band alt" id="apply" aria-labelledby="apply-title"><div class="wrap contact-layout">
<div><h2 id="apply-title">Become a GuideShift partner</h2>
<p>Tell us about your company, the customers you work with, and how you’d like to collaborate.</p>
<p>For demos and general enquiries, <a href="contact.html#message">contact our team</a>.</p></div>
<form class="contact request-form" action="mailto:{CONTACT_RECIPIENTS}" method="post" enctype="text/plain" data-subject="GuideShift partnership enquiry" aria-labelledby="apply-title">
<input type="checkbox" name="botcheck" hidden tabindex="-1" autocomplete="off">
<div class="f"><label for="partner-name">Full name</label><input id="partner-name" name="Name" required autocomplete="name" maxlength="120"></div>
<div class="f"><label for="partner-email">Work email</label><input id="partner-email" name="Work email" type="email" required autocomplete="email" maxlength="254"></div>
<div class="f"><label for="partner-company">Company</label><input id="partner-company" name="Company" required autocomplete="organization" maxlength="150"></div>
<div class="f"><label for="partner-type">Partnership interest</label><select id="partner-type" name="Partnership interest" required><option value="">Choose one</option><option>Referral</option><option>Reselling</option><option>Joint delivery</option><option>Exploring options</option></select></div>
<div class="f full"><label for="partner-message">Tell us about your work</label><textarea id="partner-message" name="Message" rows="4" required maxlength="2000"></textarea></div>
<div class="f full">
<button class="btn pri" type="submit">Send partnership enquiry</button>
<p class="formnote">{FORM_DELIVERY_NOTE} See our <a href="privacy.html">privacy policy</a>.</p>
<p class="formnote" role="status" data-status></p>
</div>
</form>
</div></section>
'''
page("partners.html", "Our Partners | GuideShift", "Meet Ekson’s GuideShift partners, ECC and UCG, and contact us about referrals, reselling or joint projects.", partners, "partners.html")

# ---------- privacy ----------
PRIVACY_TOPICS = [
    ("scope", "Who this policy covers"),
    ("collection", "Information we handle"),
    ("use", "How we use information"),
    ("permissions", "Device permissions"),
    ("sharing", "Who receives information"),
    ("storage", "Hosting and transfers"),
    ("retention", "Security and retention"),
    ("website", "Cookies and website storage"),
    ("rights", "Your rights and choices"),
    ("privacy-contact", "Contact and updates"),
]
privacy_links = "".join(
    f'<li><a href="#{topic}">{heading}</a></li>' for topic, heading in PRIVACY_TOPICS
)

privacy = f'''
<section class="hero pagehero"><div class="wrap">
<h1>Privacy policy</h1>
<p class="lead">How GuideShift handles personal information when you visit our website, contact us, or use GuideShift through your organisation.</p>
<p class="privacy-date">Last updated <time datetime="2026-12-07">7 December 2026</time></p>
</div></section>
<div class="band"><div class="wrap privacy-layout">
<nav class="privacy-contents" aria-label="Privacy policy contents">
<h2>On this page</h2>
<ul>{privacy_links}</ul>
</nav>
<div class="privacy-body">
<section id="scope">
<h2>Who this policy covers</h2>
<p>This policy applies to guideshift.ltd, enquiries and support communications, and use of the GuideShift platform on the web and on supported headsets, phones and tablets.</p>
<p><strong>When you deal with GuideShift directly.</strong> GuideShift decides how to use the personal information needed to run its public website, respond to enquiries and manage its own business relationships. In these situations, GuideShift acts as the data controller.</p>
<p><strong>When your organisation manages your workspace.</strong> Your employer, training provider or other customer organisation decides why and how to use personal information in its workspace. GuideShift acts as a processor where it handles that information on the organisation’s instructions. The customer agreement and applicable data processing terms explain this arrangement. Contact your workspace administrator for questions about your organisation’s practices.</p>
</section>
<section id="collection">
<h2>Information we handle</h2>
<dl class="privacy-data">
<div><dt>Enquiries and support</dt><dd>Your name, work email, message and any details or attachments you choose to send. A demo request may also include your preferred date and time in Greenwich Mean Time (GMT). For contact and partnership requests, GuideShift and UCG receive the details you submit to respond. When online submission is available, Web3Forms processes the form for delivery. The email option prepares a draft for you to review and send.</dd></div>
<div><dt>Accounts and access</dt><dd>Names or user identifiers, work contact details where supplied, workspace roles, and sign-in and access records. Organisations can add trainees and issue QR badges or personal codes.</dd></div>
<div><dt>Guides and training records</dt><dd>Procedures, exported guide files, images, 3D models and other content that you or your organisation uploads. Guided runs can create step-by-step activity records, training results and sign-offs. Uploaded content can contain personal information.</dd></div>
<div><dt>Remote Assist</dt><dd>Live camera and microphone feeds, annotations, and any photos or files participants choose to share. A call recording can contain personal information when the recording feature is used.</dd></div>
<div><dt>Technical information</dt><dd>Website requests may be logged by the hosting service and include an IP address, browser information, requested page and time of access. The platform can also show device status and activity so authorised admins can manage their headset fleet.</dd></div>
</dl>
</section>
<section id="use">
<h2>How we use information</h2>
<p>We use information to respond to enquiries, arrange requested demos, provide access to GuideShift, support customers, maintain security and meet legal obligations. Organisations use their workspace records to run guided procedures, manage training, review progress and provide remote support.</p>
<p>Where data protection law requires a legal basis and GuideShift acts as controller, we use a legal basis appropriate to the activity.</p>
<ul>
<li><strong>Contract or steps you ask us to take before a contract</strong> for providing a service you request when you are the contracting party.</li>
<li><strong>Legitimate interests</strong> for responding to business enquiries, managing customer relationships and protecting the service, where those interests are balanced against your rights.</li>
<li><strong>Legal obligations</strong> where a law requires us to keep or disclose information.</li>
<li><strong>Consent</strong> where the law requires your permission. You can withdraw consent for future use.</li>
</ul>
</section>
<section id="permissions">
<h2>Device permissions</h2>
<p>The camera supports features such as scanning QR markers and sharing a technician’s view during Remote Assist. The microphone supports live voice. You can control permissions in your device settings. Features that need a permission may be unavailable if you turn it off.</p>
<p>Follow your organisation’s instructions before capturing people, work areas or confidential material. Your organisation determines when call recordings are permitted and who can access the resulting files.</p>
</section>
<section id="sharing">
<h2>Who receives information</h2>
<ul>
<li><strong>Your organisation.</strong> Authorised admins and colleagues can see workspace information according to their roles. Remote Assist participants receive the live audio, video and materials shared during the session.</li>
<li><strong>Service providers.</strong> Providers that help deliver hosting, business email or customer support may handle the information needed for their work. Customers can ask about subprocessors and the data processing agreement for their deployment.</li>
<li><strong>Authorities or advisers.</strong> Information may be disclosed where required by law, to respond to a valid legal request, or where necessary to establish, exercise or defend legal claims.</li>
</ul>
</section>
<section id="storage">
<h2>Hosting and transfers</h2>
<p>GuideShift offers hosted workspaces and on-premises deployment. Hosted customer data is handled within the customer’s GuideShift workspace. For on-premises deployments, the customer manages its server, network and access. A support request or a file you choose to send to GuideShift is handled separately.</p>
<p>Hosting and support arrangements depend on the deployment. Ask us where your data would be hosted or accessed and which transfer safeguards apply. If a transfer is subject to legal restrictions, the required safeguards must be in place before the transfer takes place.</p>
</section>
<section id="retention">
<h2>Security and retention</h2>
<p>GuideShift supports workspace separation and role-based access. Your organisation manages user permissions and any copies it exports. See our <a href="security.html">security page</a> for product controls and deployment options.</p>
<p>Retention depends on the type of information and why it is held. For example, we may retain an enquiry while we respond and follow up, or keep records longer where required by law or needed to resolve a dispute. Retention and deletion of customer workspace data are governed by the applicable customer terms, the deployment and the customer’s instructions.</p>
</section>
<section id="website">
<h2>Cookies and website storage</h2>
<p>Our public website does not use advertising or analytics cookies. It uses browser session storage to remember whether the opening animation has already played during your visit. That setting stays in your browser. See our <a href="cookies.html">cookie notice</a> for more information.</p>
<p>The site links to other services, such as LinkedIn. If you follow an external link or send a form through your email app, the operator of that service handles information under its own policy.</p>
</section>
<section id="rights">
<h2>Your rights and choices</h2>
<p>Depending on the law that applies, you may be entitled to ask for access to your personal information, have it corrected or deleted, restrict or object to certain uses, or receive a portable copy. You can withdraw consent where processing relies on it. You may also complain to your local data protection authority.</p>
<p>For information your organisation manages in GuideShift, start with your workspace administrator. For information GuideShift controls, email <a href="mailto:{EMAIL}">{EMAIL}</a>. We may need to verify your identity or confirm that you are authorised to act for someone else before completing a request.</p>
</section>
<section id="privacy-contact">
<h2>Contact and updates</h2>
<p>For privacy questions, requests or complaints, contact GuideShift at <a href="mailto:{EMAIL}">{EMAIL}</a>. Our office is in {OFFICE}.</p>
<p>When this policy changes, we’ll update the date on this page. Where required, we’ll also provide a separate notice.</p>
</section>
</div>
</div></div>'''
page("privacy.html", "GuideShift Privacy Policy", "How GuideShift handles personal information on its website and in customer workspaces.", privacy, "privacy.html", draft=True)

# ---------- about ----------
about = """
<header class="hero pagehero"><div class="wrap"><h1>About GuideShift</h1>
<p class="lead">We build tools that bring clear work instructions and expert support to the people who need them.</p></div></header>
<section class="band"><div class="wrap">
<div class="sechead"><h2>Our approach</h2><p class="lead">Start with a real task. Make each step clear, test it where the work happens, and use feedback to improve the next version.</p></div>
<div class="g3">
<article class="card"><h3>Clarity</h3><p>Give people the right instruction at the point of work.</p></article>
<article class="card"><h3>Practicality</h3><p>Design around the equipment, environment and devices teams already use.</p></article>
<article class="card"><h3>Continuous improvement</h3><p>Use feedback from workers to make guides easier to follow.</p></article>
</div></div></section>
<section class="band alt"><div class="wrap split">
<div><h2>Our story</h2><p>GuideShift grew out of a practical question: how can the people who know a job best share their knowledge with someone at the machine?</p>
<p>We brought browser-based authoring, on-device guidance and live expert support together so teams can capture what they know and put it to work across shifts and sites.</p></div>
<img class="about-photo" src="assets/images/about-guide-author.webp" alt="An engineer using the GuideShift editor on a laptop at a workshop bench" width="1300" height="732" loading="lazy">
</div></section>
"""
page("about.html", "About GuideShift", "Learn how GuideShift approaches frontline guidance and why we built it.", about, "about.html")

# ---------- terms ----------
TERMS_TOPICS = [
    ("agreement", "Agreement and scope"),
    ("accounts", "Accounts and authorised users"),
    ("licence", "Rights to use GuideShift"),
    ("billing", "Trials, seats and billing"),
    ("content", "Customer content and imports"),
    ("use", "Acceptable and safe use"),
    ("data", "Privacy and recordings"),
    ("support", "Hosting, support and updates"),
    ("termination", "Suspension, expiry and export"),
    ("liability", "Warranties, liability and disputes"),
    ("terms-contact", "Notices and contact"),
]
terms_links = "".join(
    f'<li><a href="#{topic}">{heading}</a></li>' for topic, heading in TERMS_TOPICS
)
terms = f'''
<section class="hero pagehero"><div class="wrap">
<h1>Terms of service</h1>
<p class="lead">These terms explain how organisations and their authorised users access and use GuideShift.</p>
<p class="privacy-date">Last updated <time datetime="2026-12-08">8 December 2026</time></p>
</div></section>
<div class="band"><div class="wrap privacy-layout">
<nav class="privacy-contents" aria-label="Terms of service contents">
<h2>On this page</h2>
<ul>{terms_links}</ul>
</nav>
<div class="privacy-body">
<section id="agreement">
<h2>Agreement and scope</h2>
<p>These terms cover Guide Studio, Guide Player, Remote Assist, training and analytics, and fleet tools. They apply to the hosted service and to software installed on an organisation’s own infrastructure, according to the services it orders.</p>
<p>The customer is the organisation that accepts an order with GuideShift. If you accept an order for that organisation, you must have authority to do so. The order identifies the GuideShift contracting entity, the plan, the deployment and any agreed service commitments. If these terms conflict with a signed customer agreement, that agreement controls the scope of the conflict. Applicable data processing terms govern the processing they cover.</p>
</section>
<section id="accounts">
<h2>Accounts and authorised users</h2>
<p>The customer chooses who can access its workspace, assigns roles and removes access when it is no longer appropriate. Keep passwords, sign-in codes and QR badges secure and use only the account or badge assigned to you. Tell your workspace administrator or GuideShift promptly if you suspect unauthorised access.</p>
<p>If your access comes through an employer, training provider or another organisation, use the service within the permissions it gives you. The organisation’s agreement with GuideShift can affect when your access begins and ends.</p>
</section>
<section id="licence">
<h2>Rights to use GuideShift</h2>
<p>During an active trial or subscription, GuideShift grants the customer and its authorised users a limited, non-exclusive right to use the service for the organisation’s internal work within its agreed plan and seat limits. On-premises installations may be set up on the infrastructure covered by the order. GuideShift retains ownership of its software, platform and associated intellectual property.</p>
<p>Reselling, sublicensing, providing access as a managed service or redistributing the software requires separate written authorisation. Third-party components, hardware and services may have their own terms.</p>
</section>
<section id="billing">
<h2>Trials, seats and billing</h2>
<p>GuideShift offers a 14-day trial. A paid subscription starts when the customer agrees to a paid order. A seat covers one named account. Trainees who sign in with a QR badge without an account do not need a paid seat.</p>
<p>The order sets the plan, seat count, price, currency, billing cycle and any taxes, renewal, cancellation and refund terms. Prices shown on the website are offers for the plans described there and are subject to the agreed order. Any promotional conditions should be confirmed on the order.</p>
</section>
<section id="content">
<h2>Customer content and imports</h2>
<p>The customer retains its rights in the guides, procedures, files, images, models and recordings it provides or creates. It gives GuideShift permission to handle that content as needed to deliver, protect and support the service under the agreement. The customer must have the right to upload, share and use everything it places in a workspace.</p>
<p>Only import guides and media your organisation is authorised to use. Review the import report, verify file and step mappings, and test the resulting guide on the intended device before publishing it for use.</p>
</section>
<section id="use">
<h2>Acceptable and safe use</h2>
<p>Use GuideShift lawfully and within your organisation’s permissions. Do not use it to distribute harmful files, access another workspace without permission, interfere with the service, share accounts or evade access controls, or copy and reverse engineer the software except where the law permits.</p>
<p>The customer must verify procedures, train users, and decide whether a headset or mobile device is appropriate for the task and site. Follow approved procedures, equipment instructions and local safety rules. If instructions are unclear, conflict, or do not match the equipment, stop and consult the responsible person before continuing.</p>
</section>
<section id="data">
<h2>Privacy and recordings</h2>
<p>Our <a href="privacy.html">Privacy Policy</a> describes how GuideShift handles personal information. The customer’s data processing terms govern personal information GuideShift processes on its behalf.</p>
<p>Before using Remote Assist, check whether people, work areas or confidential information can be captured or shared. The customer must ensure that users give any required notices, obtain necessary permissions and restrict access to photos, files and recordings.</p>
</section>
<section id="support">
<h2>Hosting, support and updates</h2>
<p>The order sets the deployment and any support, maintenance or availability commitments. On-premises customers manage their infrastructure, backups, device connectivity and access controls. Downloaded guides can be used offline on supported devices. Live Remote Assist and syncing records require a connection.</p>
<p>GuideShift may update the service to fix issues, improve it or address security or legal requirements. We will provide notice of material changes where required by the customer agreement or applicable law.</p>
</section>
<section id="termination">
<h2>Suspension, expiry and export</h2>
<p>Access may be limited where necessary to address a security threat, unlawful use or a material breach, in accordance with the customer agreement and applicable law. Trial and subscription access end under the applicable order terms.</p>
<p>Where included in the service, the customer can export guides as versioned JSON with glTF models and export eligible run records as CSV. Plan the export before access ends. The customer agreement and data processing terms determine any later export, return, retention or deletion arrangements.</p>
</section>
<section id="liability">
<h2>Warranties, liability and disputes</h2>
<p>The customer agreement sets the warranties, remedies, liability limits, governing law and dispute forum for the order. Mandatory protections and rights under applicable law continue to apply. If a concern arises, contact GuideShift so we can review it with the customer.</p>
</section>
<section id="terms-contact">
<h2>Notices and contact</h2>
<p>For questions about these terms, contact <a href="mailto:{EMAIL}">{EMAIL}</a>. Follow any separate notice instructions in your customer agreement for formal notices.</p>
<p>GuideShift will update the date on this page when these terms change and provide any additional notice required by the applicable agreement or law.</p>
</section>
</div>
</div></div>'''
page("terms.html", "GuideShift Terms of Service", "Terms for organisations and authorised users of GuideShift.", terms, "terms.html", draft=True)

# ---------- cookies ----------
cookies = f'''
<section class="hero pagehero"><div class="wrap"><h1>Cookies</h1><p class="lead">Last updated: December 2026</p></div></section>
<section class="band"><div class="wrap" style="max-width:820px">
<h2>This website does not use tracking cookies</h2>
<p>We do not use advertising or analytics cookies on guideshift.ltd, so we do not ask for cookie consent. Fonts are hosted on our own server, so your visit is not shared with a font provider.</p>
<p>The contact and partnership forms do not save your answers to browser storage. They submit them through the form service when configured, or open an email draft for you to send.</p>
<h2 style="margin-top:28px">If this changes</h2><p>If we add analytics or other cookies, we will update this page and ask for your consent first.</p>
<p>Questions: {EMAIL}</p>
</div></section>'''
page("cookies.html", "GuideShift Cookies", "GuideShift's website does not use tracking cookies.", cookies, None)

# 404
page("404.html", "Page not found | GuideShift", "Page not found.", '''<section class="hero pagehero"><div class="wrap"><h1>Page not found</h1><p class="lead">That page has moved or does not exist.</p><div class="btns"><a class="btn pri" href="./">Go to the home page</a></div><img src="assets/images/logo-full.png" alt="GuideShift" width="1305" height="1295" style="width:180px;height:auto;margin-top:36px"></div></section>''')

open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
urls = ["", "platform.html", "migration.html", "pricing.html", "security.html", "about.html", "contact.html", "partners.html", "privacy.html", "terms.html", "cookies.html"]
urls.extend(industry.href for industry in INDUSTRIES)
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("ok")
