#!/usr/bin/env python3
"""Build the static site from content/ (no third-party packages needed).

    python3 tools/build.py          # writes the HTML pages and assets/js/i18n.js
    python3 tools/build.py --check  # also reports missing translations and figure slots

Pages written: index.html, projects.html, projects/<slug>.html, blog.html, work.html, 404.html.
Do not edit those HTML files by hand: edit content/*.py (or this file) and rebuild.
"""
import json, os, sys, html, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from content.strings import S                      # noqa: E402
from content.projects import PROJECTS, HOME, SMALL  # noqa: E402

LEGACY = json.load(open(os.path.join(ROOT, "content", "i18n_legacy.json"), encoding="utf-8"))
BY_SLUG = {p["slug"]: p for p in PROJECTS}
SITE = "https://mustafaeng.tech/"
EMAIL = "mustafa.a.y.adam@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/mustafa-adam-2b5624257"
GITHUB = "https://github.com/mustafaChemEng"
CV_MAIL = f"mailto:{EMAIL}?subject=CV%20request"
USED_KEYS = set()
LEGACY_EN = {}   # legacy key -> English text used on work/notes pages


# ---------------------------------------------------------------- helpers
def en(key):
    USED_KEYS.add(key)
    return S[key][0]


def tx(key, tag="span", cls=None, attrs=""):
    """Element whose text switches language: English in HTML, TR/AR via i18n.js."""
    c = f' class="{cls}"' if cls else ""
    a = f" {attrs}" if attrs else ""
    return f'<{tag}{c} data-i18n="{key}"{a}>{en(key)}</{tag}>'


def lx(key, text, tag="span", cls=None, attrs=""):
    """Element using a legacy translation key (work and notes pages)."""
    LEGACY_EN[key] = text
    c = f' class="{cls}"' if cls else ""
    a = f" {attrs}" if attrs else ""
    return f'<{tag}{c} data-i18n="{key}"{a}>{text}</{tag}>'


def esc(s):
    return html.escape(s, quote=True)


def exists(rel):
    return os.path.exists(os.path.join(ROOT, rel))


# ---------------------------------------------------------------- layout
def head(title, desc, root, path="", image="assets/img/hero-twin.webp", extra=""):
    canonical = SITE + path
    person = {"@context": "https://schema.org", "@type": "Person", "name": "Mustafa A. Y. Adam",
              "alternateName": "Mustafa Ali Yahya Adam", "url": SITE,
              "jobTitle": "Chemical Engineering student (B.Sc. expected January 2027)",
              "affiliation": {"@type": "CollegeOrUniversity", "name": "Bolu Abant İzzet Baysal University"},
              "knowsAbout": ["Process design", "Process simulation", "Process control", "Digital twins", "Automation",
                             "AVEVA Process Simulation", "Python"],
              "sameAs": [GITHUB, LINKEDIN]}
    ld = f'<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>' if path == "" else ""
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Mustafa A. Y. Adam">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="alternate icon" href="{root}favicon.ico">
<meta name="theme-color" content="#1A3A8F">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,400;0,500;0,700;0,800;1,700&amp;family=IBM+Plex+Sans+Arabic:wght@400;500;700&amp;family=JetBrains+Mono:wght@500&amp;display=swap" rel="stylesheet">
<link href="{root}assets/css/site.css" rel="stylesheet">
{ld}{extra}
</head>
<body>
<a class="skip" href="#main" data-i18n="nav.skip">{en("nav.skip")}</a>
"""


def nav(root, current=""):
    """current: 'home' on the homepage, 'projects' on project pages, '' elsewhere."""
    home = "" if current == "home" else f"{root}index.html"
    items = [("about", "nav.about"), ("projects", "nav.projects"), ("capabilities", "nav.capabilities"),
             ("leadership", "nav.leadership"), ("education", "nav.education")]
    links = []
    for anchor, key in items:
        cur = ' aria-current="page"' if (anchor == "projects" and current == "projects") else ""
        href = f"{home}#{anchor}"
        if anchor == "projects" and current != "home":
            href = f"{root}projects.html"
        links.append(f'<a href="{href}"{cur} data-i18n="{key}">{en(key)}</a>')
    return f"""<header class="nav"><div class="wrap">
<a class="brand" href="{root or './'}"><b>Mustafa A. Y. Adam</b>{tx("brand.sub")}</a>
<div class="lang" role="group" aria-label="{en('lang.group')}"><button type="button" data-l="en" aria-pressed="true" aria-label="English">EN</button><button type="button" data-l="tr" aria-pressed="false" aria-label="Türkçe" lang="tr">TR</button><button type="button" data-l="ar" aria-pressed="false" aria-label="العربية" lang="ar">ع</button></div>
<button class="menu" type="button" aria-controls="links" aria-expanded="false" data-i18n="nav.menu">{en("nav.menu")}</button>
<nav class="links" id="links" aria-label="Main">
{chr(10).join(links)}
<a class="btn primary" href="{CV_MAIL}" data-i18n="nav.cv">{en("nav.cv")}</a>
</nav>
</div></header>
"""


def footer(root, scripts=("i18n.js", "site.js")):
    js = "\n".join(f'<script src="{root}assets/js/{s}"></script>' for s in scripts)
    return f"""<footer class="foot"><div class="wrap">
<div><b>Mustafa A. Y. Adam</b><br>{tx("foot.line")}</div>
<nav aria-label="Footer">
<a href="{root}projects.html" data-i18n="foot.projects">{en("foot.projects")}</a>
<a href="{root}blog.html" data-i18n="foot.notes">{en("foot.notes")}</a>
<a href="{root}work.html" data-i18n="foot.work">{en("foot.work")}</a>
<a href="{GITHUB}">GitHub</a>
<a href="{LINKEDIN}">LinkedIn</a>
<a href="#top" data-i18n="foot.top">{en("foot.top")}</a>
</nav>
<div>© <span id="year">2026</span> Mustafa A. Y. Adam</div>
</div></footer>
{js}
</body>
</html>
"""


# ---------------------------------------------------------------- components
def figure(f, root, extra_cls="", lightbox=True):
    """Evidence figure. Shows the file at f['src'] if it exists, else a planned slot."""
    ratio = f.get("ratio", "16x10")
    n = f.get("n", "")
    cap = f.get("caption", "")
    label = f.get("label", "Figure")
    cls = f"fig r-{ratio} {extra_cls}".strip()
    src = f["src"]
    if f.get("kind") == "video" and exists(src):
        inner = (f'<video controls muted playsinline preload="none" poster="{root}{f["poster"]}" src="{root}{src}" '
                 f'aria-label="{esc(f.get("alt", cap))}"></video>')
    elif exists(src):
        w = h = ""
        try:
            from PIL import Image  # optional: only for width/height hints
            with Image.open(os.path.join(ROOT, src)) as im:
                w, h = im.size
        except Exception:
            pass
        dims = f' width="{w}" height="{h}"' if w else ""
        img = f'<img src="{root}{src}" alt="{esc(f.get("alt", re.sub("<[^>]+>", "", cap)))}" loading="lazy" decoding="async"{dims}>'
        inner = f'<a class="zoom" href="{root}{src}">{img}</a>' if lightbox else img
    else:
        inner = (f'<!-- planned figure: save the image at {src} and rebuild -->'
                 f'<div class="ph" role="img" aria-label="Planned figure: {esc(re.sub("<[^>]+>", "", label))}, to be added">'
                 f'<span class="ph-card"><span class="ph-k">Fig. {n} · planned figure</span>'
                 f'<span class="ph-t">{label} — to be added</span>'
                 f'<span class="ph-n">Figure in preparation from the project files.</span></span>'
                 f'<span class="ph-tb" aria-hidden="true"><span>{label}</span><span>{esc(f.get("source", ""))}</span></span></div>')
    pending = "" if exists(src) else ' data-planned="true"'
    numtxt = f"<b>Fig. {n}</b> — " if n else ""
    badge = ""
    if f.get("interim") and exists(src):
        # interim evidence: shown, but marked as not final until the file is replaced
        pending = ' data-interim="true"'
        badge = '<span class="interim-badge">Interim screenshot · to be replaced</span>'
        cap = cap + ' <span class="interim-note">Interim image: it will be replaced with a clean export and is not final technical evidence.</span>'
    return (f'<figure class="{cls}"{pending} data-src="{src}"><div class="frame">{badge}{inner}</div>'
            f'<figcaption>{numtxt}{cap}</figcaption></figure>')


def card_figure(p, root):
    """Card image: p['card_fig'] if given, else the first existing figure, else the first planned slot.
    Wide flowsheets are shown as a chosen working region (object-position) - the full figure is on the case page."""
    figs = [f for f in p["figures"] if f.get("kind") != "video"]
    real = [f for f in figs if exists(f["src"]) and not f.get("interim")]  # interim images stay off the cards
    planned = [f for f in figs if not exists(f["src"])]
    f = dict(real[0] if real else (planned or figs)[0])
    if p.get("card_fig"):
        f.update(p["card_fig"])
    f["ratio"] = "16x10"
    f["caption"] = ""
    pos = f.get("pos")
    fig = figure(f, root, "cover" if pos else "", lightbox=False)
    if pos:
        fig = fig.replace("<img ", f'<img style="object-position:{pos}" ', 1)
    return re.sub(r"<figcaption>.*?</figcaption>", "", fig)


def tag_html(p):
    k = p["kind"]
    if k == "ind":
        return tx("tag.ind", cls="tag ind")
    if k == "team":
        return tx("tag.team", cls="tag team")
    if k == "concept":
        return tx("tag.concept", cls="tag concept")
    return f'<span class="tag">{esc(p.get("tag", ""))}</span>'


def card(p, root, feature=False):
    href = f"{root}projects/{p['slug']}.html"
    ck = p.get("card_key")
    title = tx(f"{ck}.t") if ck else esc(p["card_title"])
    body = tx(f"{ck}.p", "p") if ck else f"<p>{esc(p['overview'].split('. ')[0])}.</p>"
    mine = ""
    if ck and f"{ck}.mine" in S:
        mine = f'<p class="mine">{tx("card.mine", "b")} {tx(ck + ".mine")}</p>'
    ids = f' id="{p["anchor"]}"'
    extra = "".join(f'<span id="{a}"></span>' for a in p.get("extra_anchors", []))
    period = f'<span class="tag">{esc(p["period"])}</span>' if p.get("period") else ""
    inner = (f'<div class="body"><div class="tagrow">{tag_html(p)}{period}</div>'
             f'<h3><a href="{href}">{title}</a></h3>{body}{mine}'
             f'<p class="more"><a class="textlink" href="{href}">{tx("card.more")} <span class="arrow" aria-hidden="true"></span></a></p></div>')
    fig = f'<a href="{href}" tabindex="-1" aria-hidden="true">{card_figure(p, root)}</a>'
    cls = "card feature" if feature else "card"
    return f'<article class="{cls}"{ids}>{extra}{fig}{inner}</article>'


def band(num, title_key, desc_key, anchor):
    return (f'<section class="band" id="{anchor}" aria-labelledby="{anchor}-h"><div class="wrap">'
            f'<span class="num" aria-hidden="true">{num}</span>'
            f'<div><h2 id="{anchor}-h"><span class="vh">{num} </span>{tx(title_key)}</h2>{tx(desc_key, "p")}</div>'
            f'</div></section>')


# ---------------------------------------------------------------- home
def build_home():
    r = ""
    out = [head("Mustafa A. Y. Adam — Process Engineering Portfolio",
                "Mustafa A. Y. Adam, Chemical Engineering student (B.Sc. expected January 2027) focused on process design, "
                "process simulation, control, digital twins and automation with AVEVA Process Simulation and Python.", r),
           '<div id="top"></div>', nav(r, "home"), '<main id="main">']

    hero_fig = dict(n="", src="assets/img/hero-twin.webp", ratio="free", caption=en("hero.cap"),
                    alt="Screenshot of the Python–AVEVA digital twin run: live dashboard with level, valve and flow trends, "
                        "the AVEVA Process Simulation tank model, and the Python console with run KPIs.")
    fig_html = figure(hero_fig, r).replace(f"<figcaption>{en('hero.cap')}</figcaption>",
                                            f'<figcaption data-i18n="hero.cap">{en("hero.cap")}</figcaption>')
    out.append(f"""<section class="hero"><div class="wrap">
<div class="hero-grid">
<div>
{tx("hero.status", "p", "status")}
<h1 class="name"><span class="ln">Mustafa</span><span class="ln">A.&#8239;Y. Adam</span></h1>
{tx("hero.identity", "p", "identity")}
{tx("hero.focus", "p", "focus")}
</div>
<div>
{tx("hero.statement", "p", "statement")}
<div class="btns"><a class="btn primary" href="#projects">{tx("hero.btn.projects")}</a><a class="btn" href="{CV_MAIL}">{tx("nav.cv")}</a></div>
</div>
</div>
<div class="hero-fig">{fig_html}</div>
</div></section>
""")
    # contents index
    items = []
    for i, a in enumerate(["about", "projects", "capabilities", "leadership", "education"], 1):
        items.append(f'<li><a href="#{a}"><span class="n">0{i}</span>{tx(f"c{i}.t", cls="t")}{tx(f"c{i}.d", cls="d")}</a></li>')
    out.append(f'<nav class="contents" aria-labelledby="contents-h"><div class="wrap">'
               f'<p class="eyebrow" id="contents-h" data-i18n="contents.label">{en("contents.label")}</p>'
               f'<ol>{"".join(items)}</ol></div></nav>')

    # 01 about
    out.append(band("01", "c1.t", "b1.d", "about"))
    facts = [("f.degree", tx("f.degree.v")), ("f.uni", "Bolu Abant İzzet Baysal University (BAİBÜ)"),
             ("f.grad", tx("f.grad.v")), ("f.based", tx("f.based.v")),
             ("f.tool", "AVEVA Process Simulation"), ("f.areas", tx("f.areas.v"))]
    dl = "".join(f'<div><dt data-i18n="{k}">{en(k)}</dt><dd>{v}</dd></div>' for k, v in facts)
    out.append(f"""<section class="section"><div class="wrap split">
<div class="prose">{tx("about.h", "h3", "h2")}<div style="height:24px"></div>
{tx("about.p1", "p", "lead")}{tx("about.p2", "p")}{tx("about.p3", "p")}{tx("about.p4", "p")}</div>
<dl class="facts">{dl}</dl>
</div></section>""")

    # 02 projects
    out.append(band("02", "c2.t", "b2.d", "projects"))
    cards = [card(BY_SLUG[s], r, feature=(i == 0)) for i, s in enumerate(HOME)]
    out.append(f"""<section class="section"><div class="wrap">
<div class="split"><div>{tx("projects.h", "h3", "h2")}<div style="height:16px"></div>{tx("projects.intro", "p", "lead")}</div></div>
<div class="cards">{"".join(cards)}</div>
<p style="margin-top:48px"><a class="btn" href="projects.html">{tx("projects.all")} <span class="arrow" aria-hidden="true"></span></a></p>
</div></section>""")

    # 03 capabilities
    out.append(band("03", "c3.t", "b3.d", "capabilities"))
    P = lambda s, t: f'<a href="projects/{s}.html">{t}</a>'
    caps = [
        ("design", "AVEVA Process Simulation · AutoCAD (P&amp;ID) · hand calculations",
         [P("green-urea", "Green urea"), P("power-to-methane", "Power-to-Methane"), P("bio-smr", "Bio-SMR")]),
        ("sim", "AVEVA Process Simulation (steady state and dynamic)",
         [P("power-to-methane", "Power-to-Methane"), P("green-urea", "Green urea"), P("bio-smr", "Bio-SMR"), P("biogas-psa", "Biogas PSA")]),
        ("control", "Python · AVEVA dynamics · MATLAB/Simulink (supporting)",
         [P("digital-twin", "Digital twin")]),
        ("twin", "Python · AVEVA Scripting Interface (.NET) · SQLite",
         [P("digital-twin", "Digital twin"), P("biogas-psa", "Biogas PSA (model basis)")]),
        ("auto", "Python · SQLite · matplotlib · Streamlit",
         [P("digital-twin", "Digital twin")]),
    ]
    cap_html = "".join(
        f'<div class="cap">{tx(f"cap.{k}.t", "h3")}{tx(f"cap.{k}.p", "p")}'
        f'{tx("k.tools", "p", "k")}<p class="v">{tools}</p>'
        f'{tx("k.evidence", "p", "k")}<p class="v">{" · ".join(ev)}</p></div>' for k, tools, ev in caps)
    sw = f"""<div class="software">{tx("sw.h", "h3")}<div class="sw">
<div>{tx("sw.k1", "p", "k")}<ul><li><b>AVEVA Process Simulation</b> — {tx("sw.aveva")}</li></ul></div>
<div>{tx("sw.k2", "p", "k")}<ul><li><b>AutoCAD</b> — {tx("sw.autocad")}</li><li><b>SolidWorks</b> — {tx("sw.solidworks")}</li></ul></div>
<div>{tx("sw.k3", "p", "k")}<ul><li><b>Python</b> — {tx("sw.python")}</li><li><b>MATLAB / Simulink</b> — {tx("sw.matlab")}</li></ul></div>
</div></div>"""
    out.append(f'<section class="section"><div class="wrap">{tx("caps.h", "h3", "h2")}<div style="height:40px"></div>'
               f'<div class="caps">{cap_html}</div>{sw}</div></section>')

    # 04 leadership
    out.append(band("04", "c4.t", "b4.d", "leadership"))
    aiche_fig = figure(dict(n="", src="assets/img/aiche-orientation.webp", ratio="4x3", caption=en("aiche.cap"),
                            alt="Mustafa presenting the AIChE BAİBÜ Student Chapter to students in a university auditorium"), r, "cover")
    aiche_fig = aiche_fig.replace(f'<figcaption>{en("aiche.cap")}</figcaption>', f'<figcaption data-i18n="aiche.cap">{en("aiche.cap")}</figcaption>')
    summit_fig = figure(dict(n="", src="assets/img/plastifay-visit.webp", ratio="4x3", caption=en("summit.cap"),
                             alt="Students in hard hats and safety vests outside the GEBKİM Plastifay plant"), r, "cover")
    summit_fig = summit_fig.replace(f'<figcaption>{en("summit.cap")}</figcaption>', f'<figcaption data-i18n="summit.cap">{en("summit.cap")}</figcaption>')
    out.append(f"""<section class="section"><div class="wrap">
<div class="lead-feature">{aiche_fig}
<div>{tx("aiche.when", "p", "when")}{tx("aiche.t", "h3")}{tx("aiche.role", "p", "role")}{tx("aiche.p", "p")}</div></div>
<div class="lead-feature flip">
<div>{tx("summit.when", "p", "when")}{tx("summit.t", "h3")}{tx("summit.role", "p", "role")}
<ul class="pts">{tx("summit.li1", "li")}{tx("summit.li2", "li")}{tx("summit.li3", "li")}</ul></div>{summit_fig}</div>
<div class="acts">
<article class="act">{tx("cop.when", "p", "when")}{tx("cop.t", "h3")}{tx("cop.role", "p", "role")}
<ul class="pts">{tx("cop.li1", "li")}{tx("cop.li2", "li")}</ul></article>
<article class="act">{tx("sports.when", "p", "when")}{tx("sports.t", "h3")}{tx("sports.role", "p", "role")}{tx("sports.p", "p")}</article>
</div></div></section>""")

    # 05 education & experience
    out.append(band("05", "c5.t", "b5.d", "education"))
    out.append(f"""<section class="section"><div class="wrap"><div class="rows">
<div class="row">{tx("bsc.when", "p", "when")}<div>{tx("bsc.type", "p", "type")}{tx("bsc.t", "h3")}{tx("bsc.org", "p", "org")}</div>{tx("bsc.p", "p")}</div>
<div class="row">{tx("int.when", "p", "when")}<div>{tx("int.type", "p", "type")}{tx("int.t", "h3")}{tx("int.org", "p", "org")}</div>
<div><ul class="pts">{tx("int.li1", "li")}{tx("int.li2", "li")}{tx("int.li3", "li")}</ul>{tx("int.note", "p", "note")}</div></div>
<div class="row">{tx("cert.when", "p", "when")}<div>{tx("cert.type", "p", "type")}{tx("cert.t", "h3")}</div>
<ul class="pts">{tx("cert.li1", "li")}{tx("cert.li2", "li")}{tx("cert.li3", "li")}</ul></div>
</div></div></section>""")

    # contact
    out.append(f"""<section class="section" id="contact"><div class="wrap"><div class="contact">
<div>{tx("contact.h", "h2")}<div style="height:16px"></div>{tx("contact.p", "p", "lead")}
<div class="btns"><a class="btn primary" href="{CV_MAIL}">{tx("contact.cv")}</a></div></div>
<ul class="clist">
<li><a href="mailto:{EMAIL}">{EMAIL} {tx("contact.email")}</a></li>
<li><a href="{LINKEDIN}">linkedin.com/in/mustafa-adam <span>LinkedIn</span></a></li>
<li><a href="{GITHUB}">github.com/mustafaChemEng <span>GitHub</span></a></li>
<li><a href="work.html">{tx("contact.work", "b")} <span class="arrow" aria-hidden="true"></span></a></li>
</ul></div></div></section>""")
    out.append("</main>")
    out.append(footer(r))
    return "\n".join(out)


# ---------------------------------------------------------------- case study
def results_table(p):
    rows = [x for x in p["results"] if x[2] in ("checked", "reported")]
    if not rows:
        return ""
    trs = "".join(
        f'<tr><td>{item}<span class="src">{src}</span></td><td class="v">{val}</td>'
        f'<td><span class="st {st}" data-i18n="st.{st}">{en("st." + st)}</span></td></tr>'
        for item, val, st, src in rows)
    return (f'<table class="results"><thead><tr><th data-i18n="cs.th.item">{en("cs.th.item")}</th>'
            f'<th data-i18n="cs.th.value">{en("cs.th.value")}</th><th data-i18n="cs.th.status">{en("cs.th.status")}</th></tr></thead>'
            f'<tbody>{trs}</tbody></table>'
            f'<p class="note" style="margin-top:16px" data-i18n="cs.status.note">{en("cs.status.note")}</p>')


def sim_block():
    return f"""<section aria-label="Interactive level control demonstrator" class="sim" id="sim">
{tx("k12", "h3", "h3")}{tx("k13", "p", "muted")}
<div class="sim-body">
<div class="plant"><svg aria-label="Tank with feed, outlet valve V2 and level controller LIC" role="img" viewBox="0 0 300 285"></svg></div>
<div class="trend"><canvas aria-label="Trend of tank level, set point and valve opening over the last 1200 seconds"></canvas>
<div class="legend"><span><i style="background:#1A3A8F"></i>{tx("k14")}</span><span><i style="background:#64748B"></i>{tx("k15")}</span><span><i style="background:#4A90D9"></i>{tx("k16")}</span></div></div>
</div>
<div class="readout">
<div><b id="rT">0 s</b>{tx("k17")}</div><div><b id="rL">50.0 %</b>{tx("k18")}</div><div><b id="rE">0.0 cm</b>{tx("k19")}</div>
<div><b id="rV">69 %</b>{tx("k20")}</div><div><b id="rF">0.976</b>{tx("k21")}</div><div><b id="rI">0.0</b>{tx("k22")}</div>
</div>
<div class="controls">
<button class="ctl" id="simRun" type="button">{en("k23")}</button>
<button class="ctl warn" id="simUpset" type="button">{en("k24")}</button>
<label class="switch"><input checked id="simPI" type="checkbox">{tx("k25")}</label>
<label class="sp" for="simSP">{tx("k26")} <input id="simSP" max="0.7" min="0.4" step="0.01" type="range" value="0.5"><output id="simSPout">0.50</output></label>
<button class="ctl" id="simReset" type="button">{en("k27")}</button>
</div>
{tx("k28", "p", "note")}
</section>"""


def build_case(p, idx):
    r = "../"
    order = [x["slug"] for x in PROJECTS]
    prev_p = PROJECTS[idx - 1] if idx > 0 else None
    next_p = PROJECTS[idx + 1] if idx + 1 < len(PROJECTS) else None
    meta = "".join(f'<div><dt data-i18n="{k}">{en(k)}</dt><dd>{v}</dd></div>' for k, v in p["meta"])
    figs = p["figures"]
    sec = []
    n = 0

    def H(key):
        nonlocal n
        n += 1
        return f'<h2 class="h2"><span class="i">{n:02d}</span>{tx(key)}</h2>'

    sec.append(f'<section class="cs"><div class="wrap"><div class="case-grid"><div class="body">{H("cs.objective")}{p["objective"]}</div>'
               f'<div></div></div></div></section>')
    proc_fig = ""
    if figs and figs[0].get("kind") != "video":
        proc_fig = f'<div style="margin-top:32px">{figure(figs[0], r)}</div>'
        rest = figs[1:]
    else:
        rest = figs
    sec.append(f'<section class="cs"><div class="wrap">{H("cs.process")}<div class="body">{p["process"]}</div>{proc_fig}</div></section>')
    team = f'<div>{tx("cs.team", "h3")}{p["team"]}</div>' if p.get("team") else ""
    attrib_cls = "attrib" if team else "attrib solo"
    sec.append(f'<section class="cs"><div class="wrap">{H("cs.contrib")}<div class="{attrib_cls}"'
               f'{"" if team else " style=grid-template-columns:1fr"}>'
               f'<div class="me">{tx("cs.mine", "h3")}{p["mine"]}</div>{team}</div></div></section>')
    sec.append(f'<section class="cs"><div class="wrap">{H("cs.method")}<div class="body">{p["method"]}</div></div></section>')
    res = results_table(p)
    if res or p.get("findings"):
        sec.append(f'<section class="cs"><div class="wrap">{H("cs.results")}<div class="body">{res}'
                   f'{"<div style=height:24px></div>" if res and p.get("findings") else ""}{p.get("findings", "")}</div></div></section>')
    if rest:
        cells = "".join(f'<div class="{"wide" if f.get("wide") else ""}">{figure(f, r)}</div>' for f in rest)
        sec.append(f'<section class="cs"><div class="wrap">{H("cs.figures")}<div class="figs">{cells}</div></div></section>')
    if p.get("demo"):
        sec.append(f'<section class="cs"><div class="wrap"><h2 class="h2"><span class="i">B</span>Original implementation vs browser demonstrator</h2>'
                   f'<div class="attrib"><div class="me"><h3>A · Original: Python driving AVEVA</h3><p>The results and figures above come from the original implementation: '
                   f'Python stepping the real AVEVA Process Simulation model through the Scripting Interface. Fig. DT.1 is a screen recording of one run.</p></div>'
                   f'<div><h3>B · Browser demonstrator: a replica for visitors</h3><p>The interactive panel below is a simplified JavaScript replica written for this website. '
                   f'It uses the same PI tuning, but it is not the AVEVA model and its numbers are illustrative only.</p></div></div>'
                   f'{sim_block()}</div></section>')
    if p.get("refs"):
        lis = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in p["refs"])
        sec.append(f'<section class="cs"><div class="wrap">{H("cs.refs")}<ol class="refs">{lis}</ol></div></section>')
    pager = '<nav class="pager" aria-label="Projects">'
    pager += (f'<a class="prev" href="{prev_p["slug"]}.html">{tx("cs.prev")}<b>{esc(prev_p["card_title"])}</b></a>' if prev_p else "<span></span>")
    pager += (f'<a class="next" href="{next_p["slug"]}.html">{tx("cs.next")}<b>{esc(next_p["card_title"])}</b></a>' if next_p else "<span></span>")
    pager += "</nav>"
    sub = f'<p class="sub">{p["subtitle"]}</p>' if p.get("subtitle") else ""
    scripts = ("i18n.js", "site.js", "sim.js") if p.get("demo") else ("i18n.js", "site.js")
    title_plain = re.sub("<[^>]+>", "", p["title"])
    page = [head(f"{title_plain} | Mustafa A. Y. Adam", re.sub("<[^>]+>", "", p["overview"])[:155], r,
                 f"projects/{p['slug']}.html"),
            '<div id="top"></div>', nav(r, "projects"), '<main id="main">',
            f"""<header class="case-head"><div class="wrap">
<p class="crumb"><a href="../" data-i18n="crumb.home">{en("crumb.home")}</a> / <a href="../projects.html" data-i18n="crumb.projects">{en("crumb.projects")}</a></p>
<div class="tagrow" style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px">{tag_html(p)}<span class="tag">{esc(p.get("period", ""))}</span></div>
<h1>{p["title"]}</h1>{sub}
<div class="case-grid" style="margin-top:32px"><div><p class="lead">{p["overview"]}</p><p class="lang-note" hidden></p></div>
<dl class="facts">{meta}</dl></div>
</div></header>""",
            "\n".join(sec),
            f'<div class="wrap">{pager}</div>',
            "</main>", footer(r, scripts)]
    return "\n".join(page)


# ---------------------------------------------------------------- projects index
def build_projects():
    r = ""
    cards = "".join(card(p, r) for p in PROJECTS)
    small = "".join(f'<li><a href="{u}">{t}</a><p>{d}</p></li>' for t, u, d in SMALL)
    return "\n".join([
        head("Projects | Mustafa A. Y. Adam",
             "Engineering case studies by Mustafa A. Y. Adam: Python–AVEVA digital twin, Power-to-Methane, green urea, "
             "Bio-SMR hydrogen, biogas PSA and more, with individual and team contributions stated.", r, "projects.html"),
        '<div id="top"></div>', nav(r, "projects"), '<main id="main">',
        f'<header class="page-head"><div class="wrap">{tx("pi.h", "h1")}{tx("pi.lead", "p", "lead")}<p class="lang-note" hidden></p></div></header>',
        f'<section class="section"><div class="wrap">{tx("pi.case", "h2", "h2")}<div class="cards">{cards}</div></div></section>',
        f'<section class="section"><div class="wrap">{tx("pi.more", "h2", "h2")}<div style="height:24px"></div><ul class="older">{small}</ul></div></section>',
        "</main>", footer(r)])


# ---------------------------------------------------------------- notes
def build_notes():
    r = ""
    posts = [
        ("pi-loop", "November 2026 · Control and digital twins", "Closing a PI loop around a dynamic AVEVA model from Python",
         "The hard part was not the controller. It was getting a steady starting point: the model drifted when switched to Dynamics, so I added an initialisation run that holds the plant until inflow and outflow match, then saves that state as the snapshot every run starts from. With that in place, the SIMC-tuned PI cut the peak level error from 6.5 cm to 0.8 cm.",
         "projects/digital-twin.html"),
        ("ptm-960", "2026 · Graduation Project II (team project)", "A 960 °C warning hidden in the case-study data",
         "While training a surrogate model on 363 Power-to-Methane simulation cases, some first-reactor outlet temperatures reached 925–960 °C, far above the 620 °C catalyst limit. Tracing it back showed the recycle split drives the exotherm, so the recycle loop needs tight control.",
         "projects/power-to-methane.html"),
        ("safawater", "December 2025 · Concept project (paused)", "Modelling SafaWater in AVEVA Process Simulation",
         "I modelled the SafaWater concept, a UF–RO water purification train powered by solar panels, with a battery for the evening and a fuel cell as backup, in AVEVA so the power side and the water side are solved together. SafaWater is a concept; it has not been deployed or funded.",
         "projects/safawater.html"),
        ("sharbot", "July 2025 · Process simulation", "Simulating the lifecycle of Sharbot fermentation",
         "A Simulink model of sugar to ethanol to vinegar, combining yeast and acetic-acid bacteria kinetics with pH inhibition and the switch from anaerobic to aerobic stages.",
         "projects/sharbot.html"),
    ]
    arts = "".join(f'<article class="post" id="{i}"><p class="eyebrow">{w}</p><h2>{t}</h2><p>{b}</p>'
                   f'<a class="textlink" href="{h}">Read the project <span class="arrow" aria-hidden="true"></span></a></article>'
                   for i, w, t, b, h in posts)
    return "\n".join([
        head("Notes | Mustafa A. Y. Adam", "Short engineering write-ups by Mustafa A. Y. Adam: what was built and what was learned.", r, "blog.html"),
        '<div id="top"></div>', nav(r), '<main id="main">',
        f'<header class="page-head"><div class="wrap">{lx("k4", "Notes", "h1")}{lx("k137", "Short write-ups of what I built and what I learned.", "p", "lead")}<p class="lang-note" hidden></p></div></header>',
        f'<section class="section"><div class="wrap">{arts}</div></section>', "</main>", footer(r)])


# ---------------------------------------------------------------- work with me
def build_work():
    r = ""
    L = lx
    svc = lambda h, hk, p, pk, lis: (f'<div class="service">{L(hk, h, "h3")}{L(pk, p, "p")}'
                                     f'<ul class="pts">{"".join(L(k, t, "li") for k, t in lis)}</ul></div>')
    body = f"""<header class="page-head"><div class="wrap">{L("k3", "Work with me", "h1")}
{L("k81", "Simulation projects, collaboration and English coaching. Online, from Türkiye, in English.", "p", "lead")}
<div class="btns"><a class="btn primary" href="#simulation">{L("k82", "Simulation work")}</a><a class="btn" href="#collaborate">{L("k83", "Collaboration")}</a><a class="btn" href="#coaching">{L("k84", "English coaching")}</a></div>
</div></header>
<section class="section" id="simulation"><div class="wrap">
{L("k85", "Process simulation, freelance", "h2", "h2")}<div style="height:12px"></div>{L("k86", "For engineers, start-ups, researchers and student teams who need a model that is right and explained.", "p", "lead")}
<div class="services" style="margin-top:40px">
{svc("Steady-state and dynamic models", "k87", "Mass and energy balances, equipment sizing and dynamic models in Python, or flowsheets built in your own licensed simulator, such as AVEVA Process Simulation or Aspen HYSYS.", "k88", [("k89", "Model built, converged and documented"), ("k90", "Hand checks of the key balances"), ("k91", "Model file plus a short report")])}
{svc("Control loops and tuning", "k92", "PID loop design on a dynamic model, in Python or in your simulator: plant gains from first principles, SIMC tuning, and tests against upsets and set point changes.", "k93", [("k94", "Tuning values with the working shown"), ("k95", "Before and after trends"), ("k96", "Performance figures such as IAE")])}
{svc("Python automation and data", "k97", "Python for engineering calculations and for driving your licensed simulator: case studies, logging to a database, live dashboards and machine-learning surrogate models.", "k98", [("k99", "Runs your cases while you sleep"), ("k100", "Clean data and plots"), ("k101", "Code you can keep and rerun")])}
{svc("Heat integration", "k102", "Pinch analysis and heat exchanger network design to find where waste heat can replace utilities.", "k103", [("k104", "Composite curves and targets"), ("k105", "Exchanger network proposal")])}
</div>
<p class="note" style="margin-top:40px">{L("k141", "<b>About software licences:</b> my own AVEVA Process Simulation licence is for learning and non-commercial work only, so I never use it for paid projects. Paid work runs in Python and open tools, or in software licensed by you.")}</p>
{L("k106", "How a project runs", "h3", "h3", 'style="margin-top:48px"')}
<ol class="steps">
<li><div>{L("k107", "You send the brief", "b")} — {L("k108", "What the process is, what you need to know and by when. A sketch or a PFD is enough to start.")}</div></li>
<li><div>{L("k109", "I scope it", "b")} — {L("k110", "I reply with what I will build, what I need from you, the timeline and a price.")}</div></li>
<li><div>{L("k111", "I build and check", "b")} — {L("k112", "You see progress as it goes, and every key number is checked by hand before you get it.")}</div></li>
<li><div>{L("k113", "You get the results", "b")} — {L("k114", "The model or code, the plots and a short report you can use or present.")}</div></li>
</ol>
<div class="btns"><a class="btn primary" href="mailto:{EMAIL}?subject=Simulation%20project">{L("k115", "Send a simulation brief")}</a></div>
</div></section>
<section class="section" id="collaborate"><div class="wrap">
{L("k83", "Collaboration", "h2", "h2")}<div style="height:12px"></div>{L("k116", "I like building things with other people.", "p", "lead")}
<div class="services" style="margin-top:40px">
<div class="service">{L("k117", "Research", "h3")}{L("k118", "Dynamic modelling, adsorption, Power-to-X, biogas and hydrogen, digital twins. Open to joint work with researchers and labs.", "p")}</div>
<div class="service">{L("k119", "Student teams and chapters", "h3")}{L("k120", "Workshops, bootcamps and hackathons on AVEVA and Python, like the ones I organised with the AIChE BAİBÜ chapter.", "p")}</div>
<div class="service">{L("k121", "Internships", "h3")}{L("k122", "Remote or on site in process simulation, control and digitalisation. Graduating early 2027.", "p")}</div>
</div>
<div class="btns"><a class="btn" href="mailto:{EMAIL}?subject=Collaboration">{L("k123", "Propose a collaboration")}</a></div>
</div></section>
<section class="section" id="coaching"><div class="wrap"><div class="contact">
<div>{L("k124", "English coaching, one to one", "h2", "h2")}</div>
<div>{L("k125", "Online sessions built around what you need English for: study, work or daily life. I took my whole engineering degree in English, lead an English-speaking student chapter and work in English every day.", "p", "lead")}
<ul class="pts">{L("k126", "Teacher Training Certificate (TTC), Sudan, 2022", "li")}{L("k127", "English proficiency certificate, BAİBÜ", "li")}</ul>
{L("k128", "Write with your level, your goal and the times that suit you, and we will plan your first session.", "p")}
<div class="btns"><a class="btn primary" href="mailto:{EMAIL}?subject=English%20coaching">{L("k129", "Book a session")}</a></div></div>
</div></div></section>
<span id="about"></span><span id="education"></span><span id="experience"></span>"""
    return "\n".join([head("Work with me | Mustafa A. Y. Adam",
                           "Freelance process simulation, collaboration and English coaching with Mustafa A. Y. Adam.", r, "work.html"),
                      '<div id="top"></div>', nav(r), '<main id="main">', body, "</main>", footer(r)])


# ---------------------------------------------------------------- 404
def build_404():
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Mustafa A. Y. Adam</title><meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,400;0,500;0,800;1,700&amp;display=swap" rel="stylesheet">
<style>body{margin:0;font:17px/1.65 Barlow,system-ui,sans-serif;color:#0F172A;background:#fff}
.band{background:#1A3A8F;color:#fff;padding:48px 24px}.w{max-width:1200px;margin:0 auto}
h1{font:italic 700 clamp(34px,5vw,56px)/1.07 Barlow,sans-serif;margin:0}p{max-width:60ch}
.e{font:500 13px/1.4 Barlow,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.8);margin:0 0 12px}
main{padding:48px 24px}a{display:inline-flex;align-items:center;min-height:48px;padding:0 24px;border:1.5px solid #1A3A8F;color:#1A3A8F;text-decoration:none;font-weight:500;margin:8px 8px 0 0}
a.p{background:#1A3A8F;color:#fff}</style></head>
<body><div class="band"><div class="w"><p class="e">Error 404</p><h1>This page is not on the flowsheet.</h1></div></div>
<main><div class="w"><p>The link may be old: the portfolio was rebuilt in December 2026.</p>
<a class="p" id="home" href="/">Back to the home page</a><a id="proj" href="/projects.html">See the projects</a></div></main>
<script>/* works on the custom domain and on a github.io project path */
var b=location.pathname.indexOf('/mymaineportofolioweb/')===0?'/mymaineportofolioweb/':'/';
document.getElementById('home').href=b;document.getElementById('proj').href=b+'projects.html';</script>
</body></html>
"""


# ---------------------------------------------------------------- i18n.js
def build_i18n():
    tr, ar = {}, {}
    for k, (e, t, a) in S.items():
        if k == "x_note" or k in USED_KEYS or k.startswith(("k", "x_")):
            tr[k], ar[k] = t, a
    for k in LEGACY_EN:
        tr[k] = LEGACY["tr"].get(k, "")
        ar[k] = LEGACY["ar"].get(k, "")
    en_sim = {k: S[k][0] for k in ("k23", "k24", "x_run", "x_remove", "x_pion", "x_manual", "x_feed")}
    D = json.dumps({"tr": tr, "ar": ar}, ensure_ascii=False, indent=0, sort_keys=True)
    return f"""// GENERATED by tools/build.py from content/strings.py — do not edit by hand.
// Language switcher: English is in the HTML; Turkish and Arabic come from this file.
// Elements carry data-i18n keys. Arabic switches the page to right-to-left.
(function () {{
  var D = {D};
  var EN = {json.dumps(en_sim, ensure_ascii=False)};
  var nodes = Array.prototype.slice.call(document.querySelectorAll('[data-i18n]'));
  nodes.forEach(function (n) {{ n.dataset.en = n.innerHTML; }});
  var lang = 'en';
  try {{ lang = localStorage.getItem('lang') || 'en'; }} catch (e) {{}}
  if (lang !== 'en' && !D[lang]) lang = 'en';
  window.i18n = {{ t: function (k) {{ return (lang !== 'en' && D[lang][k]) || EN[k] || k; }}, lang: function () {{ return lang; }} }};
  function apply(l) {{
    lang = l;
    try {{ localStorage.setItem('lang', l); }} catch (e) {{}}
    document.documentElement.lang = l;
    document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';
    nodes.forEach(function (n) {{
      var v = l === 'en' ? n.dataset.en : D[l][n.dataset.i18n];
      n.innerHTML = v ? v : n.dataset.en;
    }});
    document.querySelectorAll('.lang button').forEach(function (b) {{ b.setAttribute('aria-pressed', b.dataset.l === l ? 'true' : 'false'); }});
    document.querySelectorAll('.lang-note').forEach(function (n) {{ n.hidden = l === 'en'; n.textContent = l === 'en' ? '' : D[l].x_note; }});
    var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
    document.dispatchEvent(new CustomEvent('langchange'));
  }}
  document.querySelectorAll('.lang button').forEach(function (b) {{ b.addEventListener('click', function () {{ apply(b.dataset.l); }}); }});
  apply(lang);
}})();
"""


# ---------------------------------------------------------------- main
def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    write("index.html", build_home())
    write("projects.html", build_projects())
    for i, p in enumerate(PROJECTS):
        write(f"projects/{p['slug']}.html", build_case(p, i))
    write("blog.html", build_notes())
    write("work.html", build_work())
    write("404.html", build_404())
    write("assets/js/i18n.js", build_i18n())
    print(f"built {4 + len(PROJECTS) + 1} pages, {len(USED_KEYS)} interface keys, {len(LEGACY_EN)} legacy keys")
    if "--check" in sys.argv:
        missing = [k for k in USED_KEYS if not (S[k][1] and S[k][2])]
        missing += [k for k in LEGACY_EN if not (LEGACY["tr"].get(k) and LEGACY["ar"].get(k))]
        print("missing translations:", missing or "none")
        planned = [(p["slug"], f["n"], f["src"]) for p in PROJECTS for f in p["figures"] if not exists(f["src"])]
        print(f"planned figure slots ({len(planned)}):")
        for s, n, src in planned:
            print(f"  {s:18} Fig. {n:6} -> {src}")
        interim = [(p["slug"], f["n"], f["src"]) for p in PROJECTS for f in p["figures"] if f.get("interim") and exists(f["src"])]
        print(f"interim figures shown as 'to be replaced' ({len(interim)}):")
        for s, n, src in interim:
            print(f"  {s:18} Fig. {n:6} -> {src}")
        held = [(p["slug"], x[0], x[1]) for p in PROJECTS for x in p["results"] if x[2] == "hold"]
        print(f"figures held back until reconciled ({len(held)}):")
        for s, item, v in held:
            print(f"  {s:18} {item}: {v}")


if __name__ == "__main__":
    main()
