#!/usr/bin/env python3
"""Builds the whole site from content.py. Standard library only.

    python3 _source/build.py          writes every HTML page, sitemap.xml,
                                      robots.txt, llms.txt and publications.bib
"""
import html, json, re
from datetime import date
from pathlib import Path
from content import *

ROOT = Path(__file__).resolve().parent.parent
esc = lambda s: html.escape(s, quote=True)
plain = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s))
UPD = date.fromisoformat(UPDATED)
UPD_H = f"{UPD.day} {UPD:%B %Y}"
PERSON = {"@id": f"{SITE}/#person"}
FULL = {  # full names, as published; anything not listed keeps its initials
    ME: "Vishnu Prasad V", "Murthy, M. D. P.": "Meta Dev Prasad Murthy",
    "Joseph, J.": "Joshy Joseph", "Adhikari, A.": "Atanu Adhikari",
    "Jain, R.": "Rishika Jain", "Sreejesh, S.": "S. Sreejesh",
}
BY = {p["slug"]: p for p in PAPERS}
GUIDE = {g["slug"]: g for g in GUIDES}
SHORTS = {"index.html": "Home", "research-programme.html": "Research", "publications.html": "Publications",
          "policy-industry.html": "Policy and industry", "teaching-service.html": "Teaching", "cv.html": "CV", "topics.html": "Index"}
pages = []  # (path, priority) for the sitemap


# ------------------------------------------------------------ small helpers
def href(t):
    if t == "book": t = BOOK["slug"]
    if t in BY or t == BOOK["slug"]: return f"/publications/{t}.html"
    if t in GUIDE: return f"/research/{t}.html"
    return "/" + t.replace("index.html", "")

def authors(p, bold=True):
    a = [f"<b>{x}</b>" if x == ME and bold else x for x in p["authors"]]
    return a[0] if len(a) == 1 else ", ".join(a[:-1]) + ", &amp; " + a[-1]

def venue(p):
    v = f"<i>{p['journal']}</i>"
    if p.get("volume"): v += f", <i>{p['volume']}</i>({p['issue']})"
    if p.get("pages"): v += f", {p['pages'][0]}–{p['pages'][1]}"
    if p.get("artno"): v += f", {p['artno']}"
    v = re.sub(r"(\d+–\d+)", r'<span class="nb">\1</span>', v)
    return v + "." + (f" {p['detail']}" if p.get("detail") else "")

def doi(p):
    return f'<a href="https://doi.org/{p["doi"]}">doi.org/{p["doi"]}</a>' if p.get("doi") else ""

def apa(p):
    return f"{authors(p, False)} ({p['year']}). {p['title'].rstrip('?')}{'?' if p['title'].endswith('?') else '.'} {venue(p)} {doi(p).replace('>doi.org', '>https://doi.org')}".strip()

def bibtex(p):
    if p is BOOK:
        f = dict(author="Roy, S. and Vishnu Prasad, V.", title="{" + p["title"] + "}", publisher="CRC Press, Taylor \\& Francis", note="Forthcoming")
        kind, key = "book", "roy_responsible_ai"
    else:
        kind, key = "article", f"{re.sub('[^a-z]', '', p['authors'][0].split(',')[0].lower())}{p['y']}{p['slug'].split('-')[0]}"
        f = dict(author=" and ".join(p["authors"]), title="{" + p["title"] + "}", journal=p["journal"], year=str(p["y"]))
        if p.get("volume"): f.update(volume=p["volume"], number=p["issue"])
        if p.get("pages"): f["pages"] = "--".join(p["pages"])
        if p.get("artno"): f["pages"] = p["artno"]
        if p.get("doi"): f["doi"] = p["doi"]
        if p.get("detail"): f["note"] = "In press" if p["year"] == "in press" else p["detail"].rstrip(".")
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in f.items())
    return f"@{kind}{{{key},\n{body}\n}}".replace("×", "x").replace("–", "--")

def figure(slug):
    """A result drawn as a row of steps. Turns into a column on a phone."""
    f = FIGURES.get(slug)
    if not f: return ""
    paths = "".join("<ol>" + "".join(f"<li><b>{h}</b>{f'<span>{d}</span>' if d else ''}</li>" for h, d in p) + "</ol>" for p in f["paths"])
    return f'<figure class="path">{paths}<figcaption>{f["caption"]}</figcaption></figure>'

dot = lambda p: "" if p["title"].endswith("?") else "."

def row(title, body, id=""):
    i = f' id="{id}"' if id else ""
    return f'<section class="row"{i}>\n<h2>{title}</h2>\n<div>\n{body}\n</div>\n</section>'

def dl(items):
    return "<dl>" + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in items) + "</dl>"

def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def dated(items):
    return '<ul class="dated">' + "".join(f"<li><span>{y}</span><div>{t}</div></li>" for y, t in items) + "</ul>"

def jump(items):
    return '<nav class="jump" aria-label="On this page">' + " ".join(f'<a href="#{i}">{t}</a>' for i, t in items) + "</nav>"

mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


# ------------------------------------------------------------ structured data
def person():
    d = {"@type": "Person", **PERSON, "name": NAME, "givenName": "Vishnu Prasad", "familyName": "V",
         "alternateName": ["Vishnu Prasad", "V. Vishnu Prasad", "Dr Vishnu Prasad V"],
         "honorificPrefix": "Dr", "jobTitle": "Assistant Professor of Management", "url": SITE + "/",
         "image": f"{SITE}/profile.jpg", "email": f"mailto:{EMAIL}",
         "description": "Management scholar who studies how artificial intelligence and other emerging technologies change consumer decisions, brand relationships and public opinion.",
         "worksFor": {"@type": "CollegeOrUniversity", "name": "S. P. Jain Institute of Management and Research (SPJIMR)", "alternateName": "SPJIMR",
                      "url": "https://www.spjimr.org/", "address": {"@type": "PostalAddress", "addressLocality": "Mumbai", "addressCountry": "IN"}},
         "alumniOf": [{"@type": "CollegeOrUniversity", "name": n} for n in
                      ("Indian Institute of Management Kozhikode", "Shailesh J. Mehta School of Management, IIT Bombay", "Government College of Technology, Coimbatore")],
         "knowsAbout": ["Artificial intelligence in marketing", "Human–AI interaction", "Consumer behaviour", "Generative engine optimization", "Agentic AI",
                        "Responsible AI", "Brand activism", "Influencer marketing", "Non-fungible tokens", "Metaverse", "Sustainable consumption"],
         "award": [f"{plain(a[1])}, {plain(a[2])}, {a[0]}" for a in AWARDS]}
    same = [u for u in PROFILES.values() if u]
    if same: d["sameAs"] = same
    return d

def ld_paper(p):
    j = {"@type": "Periodical", "name": p["journal"]}
    part = j
    if p.get("volume"):
        part = {"@type": "PublicationIssue", "issueNumber": p["issue"], "isPartOf": {"@type": "PublicationVolume", "volumeNumber": p["volume"], "isPartOf": j}}
    d = {"@type": "ScholarlyArticle", "@id": f"{SITE}{href(p['slug'])}#article", "headline": p["title"][:110], "name": p["title"],
         "author": [{**PERSON, "@type": "Person", "name": NAME} if a == ME else {"@type": "Person", "name": FULL.get(a, a)} for a in p["authors"]],
         "isPartOf": part, "abstract": p["line"], "keywords": p["keywords"], "inLanguage": "en", "url": SITE + href(p["slug"])}
    if p["year"] != "in press": d["datePublished"] = p["year"]
    else: d["creativeWorkStatus"] = "Accepted for publication"
    if p.get("pages"): d.update(pageStart=p["pages"][0], pageEnd=p["pages"][1])
    if p.get("doi"):
        d["sameAs"] = f"https://doi.org/{p['doi']}"
        d["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]}
    return d

def ld_book():
    return {"@type": "Book", "@id": f"{SITE}{href('book')}#book", "name": BOOK["title"], "creativeWorkStatus": "Forthcoming", "inLanguage": "en",
            "author": [{"@type": "Person", "name": "S. Roy"}, {**PERSON, "@type": "Person", "name": NAME}],
            "publisher": {"@type": "Organization", "name": BOOK["publisher"]}, "url": SITE + href("book")}


# -------------------------------------------------------------- page template
def page(path, title, desc, body, graph=None, crumbs=(), head="", kind="WebPage", prio="0.7", index=True, cls=""):
    url = SITE + "/" + path.replace("index.html", "")
    nav = "".join(f'<li><a href="{href(k)}"{" aria-current=page" if k == path or (k == "publications.html" and path.startswith("publications/")) or (k == "research-programme.html" and path.startswith("research/")) else ""}>{v}</a></li>'
                  for k, v in SHORTS.items() if k != "index.html")
    node = {"@type": kind, "@id": url + "#page", "url": url, "name": title, "description": desc, "dateModified": UPDATED,
            "inLanguage": "en", "isPartOf": {"@id": f"{SITE}/#website"}}
    node["mainEntity" if kind == "ProfilePage" else "about"] = PERSON
    g = [{"@type": "WebSite", "@id": f"{SITE}/#website", "url": SITE + "/", "name": NAME, "publisher": PERSON, "inLanguage": "en"}, person(), node] + (graph or [])
    if crumbs:
        trail = [("Home", "")] + list(crumbs)
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{u}"} for i, (n, u) in enumerate(trail)]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, indent=1).replace("</", "<\\/")
    seo = f'<link rel="canonical" href="{url}">\n<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">' if index else '<meta name="robots" content="noindex">'
    prof = "".join(f'<li><a rel="me" href="{u}">{n}</a></li>' for n, u in PROFILES.items() if u)
    verify = "".join(f'<meta name="{k}" content="{v}">\n' for k, v in (("google-site-verification", GOOGLE_VERIFICATION), ("msvalidate.01", BING_VERIFICATION)) if v and path == "index.html")
    body = re.sub(r"\b([Hh]uman–(?:AI|LLM))\b", r'<span class="nb">\1</span>', body)
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{NAME}">
{seo}
<meta property="og:type" content="{'profile' if kind == 'ProfilePage' else 'article' if path.startswith(('publications/', 'research/')) else 'website'}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}, Assistant Professor of Management, SPJIMR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
{verify}{head}<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/libertinus-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body{f' class="{cls}"' if cls else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
<a class="name" href="/">{NAME}</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</header>
<main id="main">
{body}
</main>
<footer>
<div class="foot">
<div><p class="fname">{NAME}</p><p>Assistant Professor of Management<br>SPJIMR, Mumbai, India</p></div>
<div><p>{mail}</p><ul>{prof}</ul></div>
<div><ul class="cols">{"".join(f'<li><a href="{href(k)}">{v}</a></li>' for k, v in SHORTS.items())}</ul></div>
</div>
<p class="upd">Last updated <time datetime="{UPDATED}">{UPD_H}</time></p>
</footer>
</body>
</html>
"""
    f = ROOT / path
    f.parent.mkdir(exist_ok=True)
    f.write_text(out, encoding="utf-8")
    if index: pages.append((path, prio))

def head_block(title, lede, extra="", kicker=""):
    return f'<div class="head">{kicker}<h1>{title}</h1><p class="lede">{lede}</p>{extra}</div>'

def pub_li(p, summary=True):
    d = f' · {doi(p)}' if p.get("doi") else ""
    s = f'<p class="gist">{p["line"]}</p>' if summary else ""
    return (f'<a class="t" href="{href(p["slug"])}">{p["title"]}</a><p class="by">{authors(p)}</p>'
            f'<p class="ven">{venue(p)} <span class="rate">{p["rating"]}</span></p>{s}'
            f'<p class="links"><a href="{href(p["slug"])}">Summary and citation</a>{d}</p>')

def pubs(ps, **k):
    return dated([("In press" if p["year"] == "in press" else p["year"], pub_li(p, **k)) for p in ps])

BIO = (f"{NAME} is an Assistant Professor of Management at SPJIMR, Mumbai. The research examines how artificial intelligence, blockchain and virtual platforms change "
       "consumer decisions, the relationship between brands and consumers, and public opinion, using experiments together with computational methods. "
       "Recent articles appear in the <i>European Journal of Marketing</i> (in press), the <i>Journal of Consumer Behaviour</i>, the <i>Journal of Strategic Marketing</i> and the <i>International Journal of Tourism Research</i>. "
       "Vishnu received the Franco Nicosia Best Paper Award from the Association for Consumer Research in 2025 and research grants from NASMEI and the Sheth Foundation in the same year, "
       "and was selected as a Raisina Young Fellow in 2026. "
       "With S. Roy, Vishnu is co-author of <i>Responsible Artificial Intelligence</i>, forthcoming from CRC Press. "
       "Before the PhD at IIM Kozhikode, Vishnu took an MBA at IIT Bombay and worked as a product manager at Vodafone India.")


# ----------------------------------------------------------------------- home
def guide_links(pid):
    gs = [x for x in GUIDES if x["programme"] == pid]
    return ul([f'<a href="{href(x["slug"])}">{x["nav"]}</a>' for x in gs], "guides") if gs else ""

def home():
    intro = f"""<div class="intro">
<div class="say">
<h1>{NAME}</h1>
<p class="role">Assistant Professor of Management, SPJIMR, Mumbai</p>
<p class="big">I study how people buy, trust and form opinions when an algorithm is part of the exchange.</p>
<p>My current projects look at AI agents that make purchases for customers, at the way large language models describe brands, and at what a conversation with AI does to a person’s political views. I work with experiments and with computational methods, and I combine the two wherever a question allows it.</p>
<p>Before my PhD at IIM Kozhikode I was a product manager at Vodafone India, and I still look for problems that matter to someone outside the university.</p>
<p class="acts">{mail} <a href="/cv.html">Curriculum vitae</a></p>
</div>
<img src="/profile.jpg" width="448" height="448" alt="{NAME}, in a dark jacket with arms folded, standing in front of a Warli painting" fetchpriority="high">
</div>"""
    news = dated([
        ("2026", f'<a href="{href("influencer-disclosure-signal-interference")}">Beyond transparency</a>, on disclosure in influencer marketing, has been accepted at the <i>European Journal of Marketing</i>.'),
        ("Nov 2026", f'The manuscript of <a href="{href("book")}"><i>Responsible Artificial Intelligence</i></a>, written with S. Roy, went to CRC Press.'),
        ("June 2026", "I joined SPJIMR as Assistant Professor."),
        ("2026", 'Selected as a <a href="/policy-industry.html#raisina">Raisina Young Fellow</a> by the Asian Forum on Global Governance.'),
        ("2026", 'Track Chair at the AMA Winter Academic Conference, with <a href="/publications.html#conferences">two papers</a> on the programme.'),
    ])
    prog = "".join(f'<h3><a href="/research-programme.html#{g["id"]}">{g["title"]}</a></h3><p>{g["home"]}</p>' + guide_links(g["id"]) for g in PROGRAMMES)
    sel = [BY[s] for s in ("influencer-disclosure-signal-interference", "nft-signal-coherence-liquidity", "recommerce-norms-emotions-motives", "metaverse-service-competence-warmth")]
    aw = dated([(y, f"<b>{t}</b><br>{o}") for y, t, o, _ in AWARDS])
    work = dl([
        ("Researchers and doctoral students", 'I welcome conversations about joint work on human–AI interaction, brand representations in language models and consumer behaviour in digital markets. The <a href="/research-programme.html">research page</a> shows where each project stands.'),
        ("Companies", 'I work with managers through executive programmes and applied projects on AI, consumer behaviour and marketing analytics. See <a href="/policy-industry.html#industry">topics for organisations</a>.'),
        ("Policy bodies and think tanks", 'My research speaks to disclosure rules, accountability for AI services and sustainable consumption. See <a href="/policy-industry.html#policy">questions for policy</a>.'),
    ])
    body = intro + row("Research", prog, "research") \
        + row("Selected articles", pubs(sel) + '<p class="more"><a href="/publications.html">All publications and work in progress</a></p>', "articles") \
        + row("Recently", news, "news") + row("Awards and grants", aw, "awards") + row("Working together", work) \
        + row("Short biography", f"<p>{BIO}</p><p class=\"note\">Free to use in programmes and introductions.</p>", "biography") \
        + row("Contact", f"<p>The best way to reach me is by email at {mail}. I am based at SPJIMR in Mumbai, India.</p>", "contact")
    page("index.html", f"{NAME} | Assistant Professor of Management, SPJIMR",
         "Vishnu Prasad V is an Assistant Professor of Management at SPJIMR, Mumbai, who studies AI, consumer behaviour and brands. Research, publications and contact.",
         body, kind="ProfilePage", prio="1.0", cls="home")


# ------------------------------------------------------------------- research
def research():
    secs = []
    for g in PROGRAMMES:
        ps = [p for p in PAPERS if p["programme"] == g["id"]]
        related = "<h3>Published work</h3>" + ul([f'<a href="{href(p["slug"])}">{p["title"]}</a>{dot(p)} <i>{p["journal"]}</i>, {p["year"]}.' for p in ps])
        gs = [x for x in GUIDES if x["programme"] == g["id"]]
        if gs: related = "<h3>Guides</h3>" + ul([f'<a href="{href(x["slug"])}">{x["title"]}</a>' for x in gs]) + related
        secs.append(row(g["title"], f'<p class="open">{g["intro"]}</p>' + dl(g["strands"]) + related, g["id"]))
    fund = dated([(y, f"<b>{t}</b><br>{o}<br>{d}") for y, t, o, d in AWARDS if "Fellow" not in t])
    body = head_block("Research", "Three programmes with one shared question: what happens to human judgement when technology changes the setting in which people choose?",
        jump([("virtual", "Virtual environments"), ("algorithms", "Algorithms and AI"), ("ethics", "Brand ethics"), ("funding", "Awards and funding"), ("approach", "Approach"), ("methods", "Methods"), ("pilots", "Pilot projects")])) \
        + "".join(secs) + row("Awards and funding", fund, "funding") + row("Approach", dl(APPROACH), "approach") + row("Methods", dl(METHODS), "methods") \
        + row("Pilot projects", "<p>Computational marketing projects at the pilot stage.</p>" + dl(PILOTS), "pilots")
    page("research-programme.html", f"Research on AI, consumers and brands | {NAME}",
         "Research by Vishnu Prasad V (SPJIMR) on human–AI interaction, brands in large language models, NFTs and the metaverse, brand activism and sustainable consumption.",
         body, crumbs=[("Research", "research-programme.html")], prio="0.9")


# --------------------------------------------------------------- publications
def wip(items):
    out = []
    for t, co, j, st, r in items:
        out.append(f'<span class="t">{t}</span><p class="by">{"With " + co + ". " if co else ""}<i>{j}</i>. {st}. <span class="rate">{r}</span></p>')
    return ul(out, "plain")

def conf_list():
    return dated([(y if i == 0 or CONFERENCES[i-1][0] != y else "", f"{t}{'' if t.endswith('?') else '.'} <i>{c}</i>.") for i, (y, t, c) in enumerate(CONFERENCES)])

def publications():
    book = f'<a class="t" href="{href("book")}">{BOOK["title"]}</a><p class="by">{authors(BOOK)}</p><p class="ven">{BOOK["publisher"]}. {BOOK["detail"]}</p>'
    nav = [("articles", "Journal articles"), ("book", "Book"), ("revise", "Revise and resubmit")] + ([("review", "Under review")] if SHOW_UNDER_REVIEW else []) \
        + [("progress", "In progress"), ("conferences", "Conferences"), ("workshops", "Workshops")]
    body = head_block("Publications", "Journal articles come first, each with a short summary and a citation you can copy. Work at earlier stages follows.",
                      jump(nav) + '<p class="note">Download everything published as <a href="/publications.bib">BibTeX</a>. Journal ratings refer to the Australian Business Deans Council list (ABDC) and the <i>Financial Times</i> list (FT50).</p>') \
        + row("Journal articles", pubs(PAPERS), "articles") + row("Book", dated([("Forth&shy;coming", book)]), "book") \
        + row("Revise and resubmit", wip(REVISE), "revise") + (row("Selected papers under review", wip(REVIEW), "review") if SHOW_UNDER_REVIEW else "") \
        + row("Work in progress", ul([f'<span class="t">{t}</span><p class="by">With {c}.</p>' for t, c in PROGRESS], "plain"), "progress") \
        + row("Selected conference papers", conf_list(), "conferences") + row("Workshops and invited papers", ul(WORKSHOPS), "workshops")
    page("publications.html", f"Publications | {NAME}",
         "Journal articles, book and working papers by Vishnu Prasad V on AI and marketing, influencer disclosure, NFTs, the metaverse and sustainable consumption, with DOIs.",
         body, kind="CollectionPage", crumbs=[("Publications", "publications.html")], prio="0.9",
         graph=[{"@type": "ItemList", "name": "Peer-reviewed journal articles", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + href(p["slug"]), "name": p["title"]} for i, p in enumerate(PAPERS)]}])

COPY = """<script>
document.querySelectorAll('[data-copy]').forEach(function (b) {
  if (!navigator.clipboard) return;
  b.hidden = false;
  b.addEventListener('click', function () {
    navigator.clipboard.writeText(document.getElementById(b.dataset.copy).textContent.trim()).then(function () {
      var t = b.textContent; b.textContent = 'Copied'; setTimeout(function () { b.textContent = t; }, 1600);
    });
  });
});
</script>"""

def cite(p, ref):
    return f'<p id="apa" class="ref">{ref}</p><button type="button" data-copy="apa" hidden>Copy reference</button><pre id="bib" tabindex="0">{esc(bibtex(p))}</pre><button type="button" data-copy="bib" hidden>Copy BibTeX</button>{COPY}'

def paper_pages():
    crumb = '<p class="crumb"><a href="/publications.html">Publications</a></p>'
    for p in PAPERS:
        m = [("citation_title", p["title"])] + [("citation_author", NAME if a == ME else FULL.get(a, a)) for a in p["authors"]]
        m += [("citation_journal_title", p["journal"]), ("citation_language", "en")]
        if p["year"] != "in press": m.append(("citation_publication_date", p["year"]))
        for k, n in (("volume", "volume"), ("issue", "issue"), ("doi", "doi")):
            if p.get(k): m.append((f"citation_{n}", p[k]))
        if p.get("pages"): m += [("citation_firstpage", p["pages"][0]), ("citation_lastpage", p["pages"][1])]
        elif p.get("artno"): m.append(("citation_firstpage", p["artno"]))
        m += [("citation_keywords", k) for k in p["keywords"]]
        head = "".join(f'<meta name="{k}" content="{esc(v)}">\n' for k, v in m)
        g = next(g for g in PROGRAMMES if g["id"] == p["programme"])
        info = f'<p class="by">{authors(p)}</p><p class="ven">{venue(p)} <span class="rate">{p["rating"]}</span></p>'
        # optional extras in content.py: pdf="/papers/x.pdf", data="https://osf.io/..."
        if p.get("pdf"): head += f'<meta name="citation_pdf_url" content="{SITE}{p["pdf"]}">\n'
        more = "".join(f' <a href="{p[k]}">{t}</a>' for k, t in (("pdf", "Accepted manuscript (PDF)"), ("data", "Data and materials")) if p.get(k))
        read = f'<p class="acts"><a href="https://doi.org/{p["doi"]}">Read the article at the publisher</a>{more}</p>' if p.get("doi") else '<p class="note">The link to the article will be added when it is published online.</p>'
        body = f'<article><div class="head paper">{crumb}<h1>{p["title"]}</h1>{info}<p class="lede">{p["line"]}</p>{read}</div>'
        body += row("The question", f'<p>{p["question"]}</p>') + row("How it was studied", f'<p>{p["approach"]}</p>')
        if p["findings"]: body += row("What it found", figure(p["slug"]) + ul(p["findings"]))
        if p.get("early"): body += row("Conference version", f'<p>{p["early"]}</p>')
        body += row("Why it matters", f'<p>{p["matters"]}</p>') + row("Keywords", f'<p>{", ".join(p["keywords"])}</p>') + row("Cite this article", cite(p, apa(p)), "cite")
        others = [q for q in PAPERS if q is not p and q["programme"] == p["programme"]]
        rel = [f'Guide: <a href="{href(x["slug"])}">{x["title"]}</a>' for x in GUIDES if p["slug"] in x["papers"]] + [f'<a href="{href(q["slug"])}">{q["title"]}</a>{dot(q)} <i>{q["journal"]}</i>, {q["year"]}.' for q in others] + [f'Research programme: <a href="/research-programme.html#{g["id"]}">{g["title"]}</a>']
        body += row("Related", ul(rel)) + f'<p class="note end">This summary was written for the website. {"Please cite the published article." if p.get("doi") else "Please cite the article."}</p></article>'
        d = plain(p["line"])
        d = d if len(d) > 110 else f"{d} {p['journal']}, {p['year']}."
        page(f'publications/{p["slug"]}.html', f'{p["short"]} | {NAME}', d, body, graph=[ld_paper(p)], head=head, crumbs=[("Publications", "publications.html"), (p["short"], f'publications/{p["slug"]}.html')], prio="0.8")
    b = BOOK
    body = f'<div class="head paper">{crumb}<h1>{b["title"]}</h1><p class="by">{authors(b)}</p><p class="ven">{b["publisher"]}. {b["detail"]}</p><p class="lede">A book on the principles, methods and governance of responsible artificial intelligence, written for the period in which generative systems became widely used.</p></div>'
    body += row("About the book", "<p>As its subtitle indicates, the book covers three things together: the principles that define responsible AI, the methods used to put them into practice, and the governance needed around generative systems. It is written with S. Roy and is under contract with CRC Press, an imprint of Taylor &amp; Francis.</p><p>The manuscript was submitted in November 2026. The publication date and ordering details will be added here once the publisher confirms them.</p>")
    body += row("Connected work", ul(['<a href="/policy-industry.html#policy">Questions for policy</a>, on accountability for AI services', '<a href="/research-programme.html#algorithms">Research on algorithms and AI</a>', '<a href="/teaching-service.html#courses">Teaching on responsible AI</a>']))
    body += row("Cite this book", cite(b, f'{authors(b, False)} (forthcoming). <i>{b["title"]}</i>. {b["publisher"].replace("&", "&amp;")}.'), "cite")
    page(f'publications/{b["slug"]}.html', f"Responsible Artificial Intelligence (book) | {NAME}",
         "Responsible Artificial Intelligence: Principles, Methods, and Governance for the Generative AI Era, by S. Roy and Vishnu Prasad V. Forthcoming from CRC Press.",
         body, graph=[ld_book()], crumbs=[("Publications", "publications.html"), ("Responsible Artificial Intelligence", f'publications/{b["slug"]}.html')], prio="0.8")


def guides():
    for g in GUIDES:
        prog = next(x for x in PROGRAMMES if x["id"] == g["programme"])
        body = f'<article><div class="head"><p class="crumb"><a href="/research-programme.html">Research</a></p><h1>{g["title"]}</h1><p class="lede">{g["lede"]}</p><p class="note">By {NAME}, SPJIMR. Updated {UPD_H}.</p></div>'
        for t, b in g["sections"]:
            fig = "".join(figure(s) for s in g["papers"]) if t == "What my work adds" else ""
            body += row(t, b + fig)
        body += row("References", ul([f'{t} <a href="{u}">{u.replace("https://", "")}</a>' for t, u in sorted(g["refs"], key=lambda r: plain(r[0]))], "refs"))
        rel = [f'<a href="{href(s)}">{BY[s]["title"]}</a>{dot(BY[s])} <i>{BY[s]["journal"]}</i>, {BY[s]["year"]}.' for s in g["papers"]]
        rel += [f'<a href="{href(x["slug"])}">{x["title"]}</a>' for x in GUIDES if x is not g and x["programme"] == g["programme"]]
        rel += [f'Research programme: <a href="/research-programme.html#{prog["id"]}">{prog["title"]}</a>', f'Questions or a project in mind? Write to {mail}.']
        body += row("Read next", ul(rel)) + "</article>"
        url = SITE + href(g["slug"])
        ld = {"@type": "Article", "@id": url + "#article", "headline": g["title"], "description": g["desc"], "url": url, "mainEntityOfPage": url, "inLanguage": "en",
              "author": {**PERSON, "@type": "Person", "name": NAME, "url": SITE + "/"}, "datePublished": GUIDES_PUBLISHED, "dateModified": UPDATED, "image": f"{SITE}/assets/share.jpg",
              "citation": [{"@type": "CreativeWork", "name": plain(t), "url": u} for t, u in g["refs"]]}
        page(f'research/{g["slug"]}.html', f'{g["nav"]} | {NAME}', g["desc"], body, graph=[ld], crumbs=[("Research", "research-programme.html"), (g["nav"], f'research/{g["slug"]}.html')], prio="0.8",
             head=f'<meta property="article:published_time" content="{GUIDES_PUBLISHED}">\n<meta property="article:modified_time" content="{UPDATED}">\n')


# ------------------------------------------------------------ policy, industry
def policy():
    q = dl([(a, b + (f' See <a href="{href(s)}">{(GUIDE[s]["nav"] if s in GUIDE else BY[s]["short"]).rstrip("?")}</a>.' if s else "")) for a, b, s in POLICY])
    body = head_block("Policy and industry", "Much of my research starts from a practical problem that a regulator or a manager also has to solve. This page sets out where the two meet.",
        jump([("policy", "Questions for policy"), ("raisina", "Raisina Young Fellowship"), ("industry", "For organisations"), ("background", "Industry background"), ("enquiries", "Enquiries")])) \
        + row("Questions for policy", q, "policy") \
        + row("Raisina Young Fellowship", "<p>In 2026 I was selected as a Raisina Young Fellow by the Asian Forum on Global Governance, run by the Observer Research Foundation with Stiftung Mercator. The programme brings together emerging leaders in policy, geopolitics and global governance.</p>", "raisina") \
        + row("For organisations", dl([(a, b + (f' See <a href="{href(s)}">{GUIDE[s]["nav"].rstrip("?")}</a>.' if s else "")) for a, b, s in INDUSTRY]), "industry") \
        + (row("Media and talks", dated(MEDIA), "media") if MEDIA else "") \
        + row("Industry background", dl([
            ("Vodafone India, product manager, 2017 to 2018", "Managed the postpaid portfolio for Madhya Pradesh and Chhattisgarh: 150,000 active customers and 11 per cent of circle revenue. Ran multi-channel campaigns and designed upselling and retention products from usage analytics."),
            ("Executive programmes", "Programmes for healthcare, manufacturing, retail and financial services, and for Axis Bank, during my time at Jio Institute."),
            ("Johnson &amp; Johnson", "Industry project on manufacturing process flow, with a workforce model and predictive maintenance systems for the Mulund plant."),
            ("Bennett Coleman &amp; Co. (Times Group)", "Industry project on warehousing capacity. Recommended savings of INR 54 lakh through a better mill-to-plant network."),
        ]), "background") \
        + row("Enquiries", f"<p>I am glad to hear about research partnerships, executive sessions, talks and requests for expert input. Write to {mail} with the question you are trying to answer, your timeline and any data you already have. That is usually enough for me to say whether I can help.</p>", "enquiries")
    page("policy-industry.html", f"AI and consumer policy, industry work | {NAME}",
         "Vishnu Prasad V on AI accountability, influencer disclosure rules, brands in AI answers and executive education: research for policymakers and organisations.",
         body, crumbs=[("Policy and industry", "policy-industry.html")], prio="0.9")


# ------------------------------------------------------------------- teaching
COURSES = [("Introduction to AI", "Postgraduate (PGP)"), ("Marketing Research Methods", "Postgraduate (PGP)"), ("Principles of Management", "Postgraduate (PGP)"),
           ("AI and LLM Applications", "Postgraduate (PGP) and executive"), ("Agentic AI for Business", "Executive")]
TABLE = '<table><thead><tr><th scope="col">Course</th><th scope="col">Level</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in COURSES) + "</tbody></table>"
CAN = "<p>I also teach Marketing Management I and II, Services Marketing and Marketing Analytics, with electives in Marketing in the Age of AI, AI Product Development, Responsible AI and Social Media Analytics.</p>"
CAN = CAN.replace("I also teach", "I can also offer").replace("with electives in", "and electives in")
EXEC = ["<b>AI Classroom.</b> I led content and planning for this Jio programme, run on the idea of “AI for All”. It has reached more than 600,000 participants.",
        "<b>AI for Children (Shapers) and AI for Youth (TechTrek).</b> Programmes for school-age and young learners.",
        "<b>Sector programmes.</b> Executive education for healthcare, manufacturing, retail and financial services, and for Axis Bank.",
        "<b>Deloitte.</b> Institutional tie-ups for executive education and applied projects."]
REVIEWS = ["<i>European Journal of Marketing</i>", "<i>Journal of Consumer Behaviour</i>", "<i>IIM Kozhikode Society &amp; Management Review</i>",
           "Academy of Marketing Science Annual Conference and World Congress, programme committee member", "Australian &amp; New Zealand Marketing Academy Conference",
           "Academy of Management Conference", "European Marketing Academy Conference"]
ADMIN = ["Led pedagogical innovation, including the alignment of course structures with emerging technologies", "Coordinated institutional processes for disciplinary hearings and the Academic Council",
         "Supported student careers by liaising with industry partners and Career Services", "Strengthened engagement with RIL, Hotstar, T-Hub and other partners"]
INTL = ["Partnership initiatives with Singapore Management University (SMU)", "Course-level tie-ups with Singapore University of Social Sciences (SUSS)",
        "Academic coordination with the University of New Haven", "Collaboration discussions with Nanyang Technological University (NTU)"]

def teaching():
    body = head_block("Teaching and service", "I teach artificial intelligence and marketing research to postgraduate students and working managers. The two subjects belong together, because a model’s output is only as useful as the question behind it.",
        jump([("courses", "Courses"), ("executive", "Executive and public education"), ("academic", "Academic service"), ("university", "University service")])) \
        + row("Courses", TABLE + CAN, "courses") + row("Executive and public education", ul(EXEC, "plain"), "executive") \
        + row("Academic service", "<h3>Conference leadership</h3><p>Track Chair, American Marketing Association (AMA) Winter Academic Conference, 2026.</p><h3>Reviewing</h3>" + ul(REVIEWS), "academic") \
        + row("University service", "<p>At Jio Institute, July 2024 to June 2026.</p><h3>Administration</h3>" + ul(ADMIN) + "<h3>International collaboration</h3>" + ul(INTL), "university")
    page("teaching-service.html", f"Teaching and academic service | {NAME}",
         "Courses in AI, agentic AI, LLM applications and marketing research taught by Vishnu Prasad V, with executive education, reviewing and academic service.",
         body, crumbs=[("Teaching", "teaching-service.html")])


# ------------------------------------------------------------------------- cv
def cv():
    ref = lambda p: f'{authors(p)} ({p["year"]}). {p["title"]}{"" if p["title"].endswith("?") else "."} {venue(p)} {doi(p)} <span class="rate">{p["rating"]}</span>'
    w = lambda items: "".join(f'<li>{t}{"" if t.endswith("?") else "."} {"With " + c + ". " if c else ""}<i>{j}</i>. {s}. <span class="rate">{r}</span></li>' for t, c, j, s, r in items)
    pub = "<h3>Journal articles</h3><ol>" + "".join(f"<li>{ref(p)}</li>" for p in PAPERS) + "</ol>" \
        + f'<h3>Book</h3><p>{authors(BOOK)} (forthcoming). <i>{BOOK["title"]}</i>. {BOOK["publisher"].replace("&", "&amp;")}. {BOOK["detail"]}</p>' \
        + f"<h3>Revise and resubmit</h3><ol>{w(REVISE)}</ol>" + (f"<h3>Selected papers under review</h3><ol>{w(REVIEW)}</ol>" if SHOW_UNDER_REVIEW else "") \
        + "<h3>Work in progress</h3><ol>" + "".join(f"<li>{t}. With {c}.</li>" for t, c in PROGRESS) + "</ol><h3>Workshops and invited papers</h3>" + ul(WORKSHOPS)
    appts = dated([
        ("2026 to present", "<b>SPJIMR</b>, Mumbai<br>Assistant Professor of Management, from June 2026"),
        ("2024 to 2026", "<b>Jio Institute</b>, Navi Mumbai<br>Assistant Professor, Marketing Area, July 2024 to June 2026" + ul(["Course management for the PGP Marketing and Digital Marketing specialization", "Teaching: Marketing Research Methods, Advanced Data Analytics, AI in Management", "Executive education and international collaborations portfolio"]))])
    edu = dated([
        ("2019 to 2024", "<b>PhD, Management (Consumer Research)</b><br>Indian Institute of Management Kozhikode. CGPA 3.519/4.33"),
        ("2015 to 2017", "<b>Master of Management (MBA)</b><br>Shailesh J. Mehta School of Management, IIT Bombay. CGPA 7.99/10"),
        ("2011 to 2015", "<b>BTech, Industrial Biotechnology</b><br>Government College of Technology, Coimbatore. CGPA 8.32/10")])
    exp = dated([("2017 to 2018", "<b>Vodafone India</b>, Madhya Pradesh and Chhattisgarh<br>Product Manager, June 2017 to September 2018" + ul([
        "Managed the postpaid portfolio and a base of 150,000 active customers contributing 11 per cent of circle revenue", "Planned and ran multi-channel campaigns using customer usage analytics to raise voice and data revenue",
        "Designed upselling and retention products from competitor benchmarking and usage analysis; set go-to-market strategy and managed roll-outs"]))])
    hon = dated([(y, f"<b>{t}</b>, {o}<br>{d}") for y, t, o, d in AWARDS] + [("2017", "<b>India’s Most Employable Management Graduate</b>, Class of 2017, InsideIIM"), ("2012", "<b>Prime Minister’s Scholarship</b>, Ministry of Defence")])
    co = ul(["Vodafone Voyage case study, national winner (4G telecom strategy)", "Economic Times Quiz, winner (national business quiz)", "Eureka Forbes case study, national winner (defect reduction in water purifiers)",
             "BPCL Khandelwal case study, national finalist among more than 400 teams", "Marico Over the Wall case study, winner, campus round, 2016–17", "Asian Paints case study, second place, campus round",
             "ICICI StockMIND4, second place, campus round", "Tata Crucible Campus Edition, third place, regional final", "Rotaract Club, water conservation awareness with Green NGO Coimbatore"])
    body = f'<div class="head"><h1>{NAME}</h1><p class="lede">Curriculum vitae. Assistant Professor of Management, SPJIMR, Mumbai. {mail}</p><p class="acts noprint"><a href="/vishnu-prasad-v-cv.pdf">Download as PDF</a></p>' \
        + jump([("appointments", "Appointments"), ("education", "Education"), ("honours", "Honours"), ("publications", "Publications"), ("conferences", "Conferences"), ("teaching", "Teaching"), ("service", "Service"), ("experience", "Industry"), ("methods", "Methods")]) + "</div>" \
        + row("Appointments", appts, "appointments") + row("Education", edu, "education") + row("Honours, awards and grants", hon, "honours") + row("Publications", pub, "publications") \
        + row("Selected conference papers", conf_list(), "conferences") + row("Teaching", TABLE + CAN + "<h3>Executive and public education</h3>" + ul(EXEC), "teaching") \
        + row("Service", "<h3>Conference leadership</h3><p>Track Chair, AMA Winter Academic Conference, 2026</p><h3>Reviewing</h3>" + ul(REVIEWS) + "<h3>Jio Institute</h3>" + ul(ADMIN + INTL), "service") \
        + row("Industry experience", exp + "<h3>Industry projects</h3>" + ul(["<b>Johnson &amp; Johnson.</b> Optimized manufacturing process flow; developed a workforce model and predictive maintenance systems for the Mulund plant.", "<b>Bennett Coleman &amp; Co. Ltd. (Times Group).</b> Remodelled warehousing capacity; recommended savings of INR 54 lakh through an optimized mill-to-plant network."]), "experience") \
        + row("Methods", dl(METHODS), "methods") + row("Competitions and activities", co, "activities") + row("References", "<p>Available on request.</p>")
    page("cv.html", f"Curriculum vitae | {NAME}",
         "Curriculum vitae of Vishnu Prasad V, Assistant Professor of Management at SPJIMR: appointments, education, awards, publications, teaching and service.",
         body, crumbs=[("CV", "cv.html")], prio="0.8", cls="cv")


# ---------------------------------------------------------------------- index
def topics():
    terms = sorted(INDEX, key=lambda t: t.lower())
    letters = {}
    for t in terms: letters.setdefault(t[0].upper(), []).append(t)
    out = "".join(f'<section class="letter" id="{l.lower()}"><h2>{l}</h2><ul>' + "".join(
        f"<li>{esc(t)}, " + ", ".join(f'<a href="{href(u)}">{esc(n)}</a>' for n, u in INDEX[t]) + "</li>" for t in ts) + "</ul></section>" for l, ts in letters.items())
    body = head_block("Index", "Every subject covered on this site, arranged as in the back of a book.", '<nav class="jump abc" aria-label="Letters">' + " ".join(f'<a href="#{l.lower()}">{l}</a>' for l in letters) + "</nav>") + f'<div class="index">{out}</div>'
    page("topics.html", f"Index of topics | {NAME}",
         "Alphabetical index of research topics, methods, papers and teaching by Vishnu Prasad V, from agentic AI and brand activism to recommerce and well-being.",
         body, crumbs=[("Index", "topics.html")], prio="0.6")


# ----------------------------------------------------- 404, redirects, machine
def rest():
    page("404.html", f"Page not found | {NAME}", "This page does not exist.",
         head_block("Page not found", 'That address does not lead anywhere on this site. The <a href="/topics.html">index</a> lists every subject covered here, or you can start again from the <a href="/">home page</a>.'), index=False)
    for old, new in {"vision-values.html": "research-programme.html#approach", "working-projects.html": "research-programme.html#pilots"}.items():
        (ROOT / old).write_text(f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Moved to Research | {NAME}</title>\n<meta http-equiv="refresh" content="0; url=/{new}">\n<link rel="canonical" href="{SITE}/{new.split("#")[0]}">\n</head>\n<body><p>This page is now part of <a href="/{new}">Research</a>.</p></body>\n</html>\n', encoding="utf-8")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{SITE}/{p.replace('index.html', '')}</loc><lastmod>{UPDATED}</lastmod><priority>{pr}</priority></url>\n" for p, pr in pages) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"# All crawlers are welcome, including those used by AI search and assistants.\nUser-agent: *\nDisallow: /_source/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    (ROOT / "publications.bib").write_text("\n\n".join(bibtex(p) for p in PAPERS + [BOOK]) + "\n", encoding="utf-8")
    (ROOT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    md = lambda s: plain(re.sub(r"</?i>", "*", s))
    L = [f"# {NAME}", "", "> Assistant Professor of Management at SPJIMR (S. P. Jain Institute of Management and Research), Mumbai, India. Studies how artificial intelligence and other emerging technologies change consumer decisions, brand relationships and public opinion.",
         "", md(BIO), "", f"Contact: {EMAIL}", f"Last updated: {UPD_H}", "", "## Main pages", ""]
    names = {"research-programme.html": "three research programmes, methods, awards and pilot projects", "publications.html": "all publications, with work in progress", "policy-industry.html": "research for policymakers and organisations",
             "teaching-service.html": "courses, executive education and service", "cv.html": "full curriculum vitae", "topics.html": "alphabetical index of subjects"}
    L += [f"- [{SHORTS[k]}]({SITE}/{k}): {v}" for k, v in names.items()] + ["", "## Journal articles", ""]
    L += [f"- [{p['title']}]({SITE}{href(p['slug'])}): {p['journal']}, {p['year']}." + (f" DOI {p['doi']}." if p.get("doi") else "") + f" {p['line']}" for p in PAPERS]
    L += ["", "## Guides", ""] + [f"- [{g['title']}]({SITE}{href(g['slug'])}): {g['desc']}" for g in GUIDES]
    L += ["", "## Book", "", f"- [{BOOK['title']}]({SITE}{href('book')}): with S. Roy. {BOOK['publisher']}, forthcoming.", "", "## Awards and grants", ""]
    L += [f"- {plain(t)}, {plain(o)}, {y}. {plain(d)}" for y, t, o, d in AWARDS]
    (ROOT / "llms.txt").write_text("\n".join(L) + "\n", encoding="utf-8")


home(); research(); guides(); publications(); paper_pages(); policy(); teaching(); cv(); topics(); rest()
print(f"Built {len(pages)} indexed pages.")
