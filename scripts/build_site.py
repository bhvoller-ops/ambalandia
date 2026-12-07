from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

NAV = [
    ("Institution", "/institution/"),
    ("Magazine", "/magazine/"),
    ("Publishing", "/publishing/"),
    ("News Flash", "/news-flash/"),
    ("Spotlight", "/spotlight/"),
    ("Digital Library", "/library/"),
    ("Multimedia", "/multimedia/"),
    ("Cooperation", "/cooperation/"),
    ("Terrapromessa", "/terrapromessa/"),
]

GATEWAYS = [
    {"name":"Magazine", "tag":"The review", "text":"A cultural-diplomatic review shaped by history, ideas, and international perspective.", "href":"/magazine/", "image":"/assets/magazine-preview.webp", "tone":"photo"},
    {"name":"Publishing", "tag":"Books & records", "text":"Books, scholarly works, dossiers, and institutional publications, presented with verified edition records.", "href":"/publishing/", "image":"/assets/publishing-mark.webp", "tone":"mark"},
    {"name":"News Flash", "tag":"Editorial desk", "text":"Verified briefs, original dispatches, documentary reporting, and attributed analysis.", "href":"/news-flash/", "image":"/assets/newsflash-mark.webp", "tone":"mark"},
    {"name":"Spotlight", "tag":"People & ideas", "text":"Profiles, conversations, exploration, and discovery across cultures and institutions.", "href":"/spotlight/", "image":"", "tone":"media", "symbol":"✦"},
    {"name":"Digital Library", "tag":"The archive", "text":"A growing, carefully described collection of historical and documentary resources.", "href":"/library/", "image":"/assets/institution-vision.webp", "tone":"photo"},
    {"name":"Multimedia", "tag":"Watch & listen", "text":"Interviews, documentaries, podcasts, and audiovisual cultural narratives.", "href":"/multimedia/", "image":"", "tone":"media", "symbol":"▶"},
]

PAGES = {
    "institution": {
        "title":"The Institution", "eyebrow":"Identity · Vision · Values",
        "intro":"Preserving historical memory, advancing knowledge, connecting cultures and institutions, and creating pathways for dialogue, understanding and development.",
        "image":"/assets/institution-vision.webp", "image_alt":"AMBALANDIA Jurisdiction Vision diagram supplied in the identity package.",
        "sections":[
            {"title":"An independent cultural-diplomatic, editorial & publishing institution", "text":"AMBALANDIA brings together cultural preservation, documentary work, publishing, editorial inquiry, and institutional cooperation. Its work connects memory with intellectual exchange and public understanding.", "cards":[]},
            {"title":"Four foundations", "text":"The Cultural Value System gives the institution a shared vocabulary for its work.", "cards":[("Heritage","The continuity of civilization"),("Social Identity","The integrity of collective existence"),("Humanity","The primacy of human dignity"),("Sovereignty","The authority to determine one’s future")]},
            {"title":"Three operational dimensions", "text":"Distinct areas of work, joined by a commitment to documentary integrity and constructive engagement.", "cards":[("Cultural-Diplomatic Record","Knowledge, memory, documentation, and publishing."),("Cultural Logistics Engine","Ideas, initiatives, visibility, cooperation, and development."),("Dialogue & Constructive Engagement","Cultural diplomacy, independent interlocution, and facilitation.")]},
        ], "note":"The approved full About narrative and expanded value descriptions are still to be confirmed before public release."
    },
    "magazine": {
        "title":"AMBALANDIA Magazine", "eyebrow":"Culture · History · International perspective",
        "intro":"A cultural-diplomatic review for ideas, perspectives, features, and a wider global outlook.",
        "image":"/assets/magazine-preview.webp", "image_alt":"AMBALANDIA Magazine Issue 1 visual supplied in the publication resources.",
        "sections":[
            {"title":"A publication with its own identity", "text":"The magazine is the flagship review within the AMBALANDIA Universe. Each edition should have a permanent record, an authentic cover, verified metadata, and a clear path to its authorized edition.", "cards":[]},
            {"title":"Edition architecture", "text":"The working register describes six principal annual editions. Names, cadence, and the distinction between autonomous language editions and translations need final confirmation.", "cards":[("Southern Cameroons Standard","Proposed annual edition"),("International","Proposed annual edition"),("Africa","Proposed annual edition"),("Special Editions","Two editions in the proposed architecture"),("Report Edition","One edition in the proposed architecture")]},
        ], "note":"Issue Nº1 (2026) is shown as a supplied visual reference. Confirm the final edition master, pagination, cover rights, metadata, and acquisition link before publication."
    },
    "publishing": {
        "title":"AMBALANDIA Publishing", "eyebrow":"Books · Research · Institutional works",
        "intro":"A publishing environment for books, scholarly works, documentary dossiers, and institutional publications.",
        "image":"/assets/galactic-audit-reference.webp", "image_alt":"The Galactic Audit promotional visual supplied in the publication resources; edition cover status requires confirmation.",
        "sections":[
            {"title":"A clear record for every edition", "text":"Each work receives its own landing page with an accurate synopsis, author, format, language, publication date, rights status, and authorized acquisition links. Digital and print editions remain separate records when their details differ.", "cards":[]},
            {"title":"Titles listed for catalog review", "text":"These titles appear in the working register. Confirm each record’s publication status and metadata before it appears in the public catalog.", "cards":[("THE NEXT ORDER OF BUSINESS","Prof. Carlson Anyangwe · metadata to confirm"),("AMBALANDIA FORENSIC DOSSIER Nº001","The Nolan Xavier Wells Investigation · verify record and permissions"),("AMBALANDIA – Edizione Italiana Nº 1","Autonomous Italian edition · metadata to confirm"),("HABEMUS MEDIATORIUM","Special Record Edition 2026 · confirm classification"),("CONSTITUTIONAL FRAMING","An Inquiry into Political Vocabulary and the Southern Cameroons–Ambazonia Question"),("The Galactic Audit: Volume I","Paperback and digital editions · confirm covers and acquisition details") ]},
        ], "note":"THE AMBAS MATRIX is in production and is deliberately excluded from the public catalog. No price or purchase link is published in this draft."
    },
    "news-flash": {
        "title":"News Flash", "eyebrow":"Verified reporting · Documentary context",
        "intro":"A disciplined editorial desk for original reporting and carefully attributed coverage. The website is the permanent record; outside channels extend its reach.",
        "image":"/assets/newsflash-mark.webp", "image_alt":"Official AMBALANDIA News Flash mark supplied in the identity package.",
        "sections":[
            {"title":"One desk, two reporting paths", "text":"Original reporting begins with evidence gathered and examined by the newsroom. Curated coverage summarizes a source’s reporting with clear attribution and a link to the original. Every item identifies what is confirmed, what is alleged, and what remains uncertain.", "cards":[("Original reporting","Report from documents, direct observation, and attributable interviews. Explain the evidence and its limits."),("Curated & verified","Summarize credible outside reporting, compare available accounts, and link readers to the original source."),("Analysis","Separate documented facts from interpretation and make the reasoning visible.")]},
            {"title":"The editorial sequence", "text":"A consistent process protects accuracy even when the news cycle is fast.", "cards":[("Acquire","Log source, originator, time, rights, and evidence."),("Examine","Check claims, names, dates, quotations, and context."),("Authorize","A human editor approves text, assets, and distribution."),("Correct & preserve","Publish corrections visibly and retain version history.")]},
            {"title":"Coverage desk", "text":"Planned coverage areas in the working specification.", "cards":[("Southern Cameroons","Developing coverage"),("Africa","Regional coverage"),("Institutions","Official notices and institutional records"),("Global","Developments with clear relevance to the readership"),("Analysis","Context and evidence-led interpretation")]},
        ], "note":"No current news reports were supplied in the handover. The dispatch images on the home page are archive references, not presented as current reporting. Dates, sourcing, permissions, and publication status must be confirmed before they are archived."
    },
    "spotlight": {
        "title":"Spotlight", "eyebrow":"Profiles · Conversations · Exploration · Discovery",
        "intro":"A space for thoughtful profiles, interviews, institutional stories, initiatives, and curated editions.",
        "image":"", "image_alt":"",
        "sections":[
            {"title":"People and ideas in context", "text":"Spotlight gives readers room to understand the people, institutions, and ideas behind a story. Each feature should identify its sources, distinguish direct quotation from paraphrase, and make consent and image rights clear.", "cards":[("Profiles","People whose work illuminates a wider story."),("Conversations","Interviews with clear attribution and context."),("Exploration","Ideas, places, and cultural narratives."),("Discovery","Initiatives and records selected for their public value.")]},
            {"title":"A considered editorial record", "text":"Features can connect to related News Flash reporting, magazine editions, publications, and archival material. Sponsored features and professional services must be visibly distinguished from independent editorial work.", "cards":[]},
        ], "note":"The supplied Spotlight visual is a creative reference. Use only after confirming image rights, factual claims, and the final approved feature artwork."
    },
    "library": {
        "title":"Digital Library", "eyebrow":"Preserving the record · Advancing knowledge",
        "intro":"A curated collection of historical records, maps, photographs, treaties, oral histories, and authorized research resources.",
        "image":"/assets/institution-vision.webp", "image_alt":"AMBALANDIA Jurisdiction Vision diagram supplied as an institutional source visual.",
        "sections":[
            {"title":"Find the record behind the story", "text":"Every resource should carry enough context to assess what it is, where it came from, who created it, and how it may be used. Related records help readers move from a single document to a wider documentary trail.", "cards":[("Provenance","Originator, source, date, and custody."),("Description","Title, subject, geography, language, and context."),("Rights & access","Permissions, access status, and use restrictions."),("Connections","Related records, publications, and reporting.")]},
            {"title":"A collection built with care", "text":"The library will grow as items are reviewed, described, and cleared for access. Digitization and OCR can improve discovery over time, while original masters and access conditions remain controlled.", "cards":[]},
        ], "note":"No public collection records or rights-cleared archive inventory were included in the delivery. The vision graphic shown here is an institutional source asset, not a library item."
    },
    "multimedia": {
        "title":"Multimedia", "eyebrow":"Watch · Listen · Explore",
        "intro":"Interviews, documentaries, podcasts, video reports, shorts, and cultural narratives connected to permanent editorial records.",
        "image":"", "image_alt":"",
        "sections":[
            {"title":"Stories across formats", "text":"Selected, approved work can travel from article to video, audio, and short-form formats. Each version should link back to its canonical record and identify its sources, contributors, credits, transcript, and rights.", "cards":[("Interviews","First-person conversations with context and consent."),("Documentaries","Evidence-led visual storytelling."),("Podcasts","Narrated reporting and cultural conversations."),("Short-form video","Concise excerpts linked to the complete record.")]},
            {"title":"A reliable media record", "text":"For every production, preserve the transcript, duration, contributors, credits, publication date, rights, and playback URL. Verify pronunciation and factual claims; identify synthetic media when used.", "cards":[]},
        ], "note":"No licensed video or audio files, playback links, or production credits were supplied. This gateway is ready for records once those materials are approved."
    },
    "cooperation": {
        "title":"Dialogue & Cooperation", "eyebrow":"Connecting institutions, ideas, and cultures across borders",
        "intro":"An independent platform for cultural diplomacy, intellectual exchange, and constructive engagement.",
        "image":"", "image_alt":"",
        "sections":[
            {"title":"A clear path from inquiry to engagement", "text":"Institutional cooperation begins with a well-defined purpose, transparent responsibilities, and appropriate consent. Publication alone does not imply endorsement, formal mediation authority, or agreement by any party.", "cards":[("01 · Inquiry","Organization, representative, contact, objective, and proposed area of engagement."),("02 · Preliminary review","Examine the request, capacity, interests, and relevant context."),("03 · Structured consultation","Agree on scope, responsibilities, and any public communication."),("04 · Implementation & review","Document outcomes and review the engagement together.")]},
            {"title":"Ways to work together", "text":"The working protocol identifies institutional visibility, global distribution, narrative development, collaborative dossiers, and cultural and intellectual exchange. The broader website plan also provides room for publishing, knowledge development, multimedia cooperation, and institutional initiatives.", "cards":[]},
        ], "note":"Formal mediation depends on party consent and appropriate institutional capacity. Confirm the approved protocol language and authorized inquiry recipients before launch."
    },
    "terrapromessa": {
        "title":"Terrapromessa", "eyebrow":"Independent professional services",
        "intro":"A distinct professional identity within the AMBALANDIA website, with its own service descriptions, portfolio permissions, and inquiry route.",
        "image":"", "image_alt":"",
        "sections":[
            {"title":"Two professional domains", "text":"Terrapromessa’s proposed service areas are described in the supplied professional register.", "cards":[("Institutional Document Architecture & Publication Structuring","Document design, publication structure, typography, and multilingual preparation."),("Commercial Pathway Facilitation","Introductions, instrument coordination, commodity support, documentation, networks, and execution support.")]},
            {"title":"Engagement with defined scope", "text":"Each engagement should establish deliverables, timeline, responsibilities, fees, and confidentiality. Demonstrations should use authorized examples only; confidential client documents do not belong in a public portfolio.", "cards":[("Defined deliverables","Agree what will be produced and what falls outside scope."),("Clear responsibilities","Identify the parties and decision-makers."),("Documented terms","Confirm timeline, fees, and any applicable disclosures.")]},
        ], "note":"The site must not imply bank authority, instrument issuance, guaranteed transaction outcomes, or client endorsement. Confirm all service claims, legal disclosures, portfolio permissions, and the inquiry address before publication.", "accent":"gold"
    },
    "contact": {
        "title":"Contact AMBALANDIA", "eyebrow":"Institutional · Editorial · Professional inquiries",
        "intro":"Choose the right route so your message reaches the appropriate desk.",
        "image":"", "image_alt":"",
        "sections":[
            {"title":"Institutional & editorial correspondence", "text":"For institutional engagement and editorial correspondence, the working specification lists info@ambalandia.com. Confirm the mailbox is active and identify its authorized recipients before launch.", "cards":[("Institutional correspondence","info@ambalandia.com · Rome – Italy"),("Professional services","Terrapromessa inquiry route: inspire3000@gmail.com · confirm before launch")]},
            {"title":"What to include", "text":"For a cooperation inquiry, identify your organization, your role, the purpose of the request, and the type of engagement you have in mind. Do not send confidential documents until a secure and appropriate process has been agreed.", "cards":[]},
        ], "note":"Contact destinations and operational ownership are pending confirmation. No form collects or stores visitor information in this preview."
    },
}

def nav(active=""):
    links = ''.join(f'<a class="nav-link{" active" if label == active else ""}" href="{href}">{escape(label)}</a>' for label, href in NAV)
    return f'''<header class="site-header"><div class="utility"><span>INDEPENDENT CULTURAL-DIPLOMATIC · EDITORIAL · PUBLISHING</span><span class="utility-right">ROME · ITALY <i></i> ENGLISH EDITION</span></div><div class="header-main"><a class="brand" href="/" aria-label="AMBALANDIA home"><img src="/assets/brand-wordmark.webp" alt="AMBALANDIA" width="160" height="94"><span class="brand-caption">Where Culture, Humanity & History Meet the Future</span></a><button class="menu-toggle" aria-expanded="false" aria-controls="primary-nav"><span></span><span></span><span></span><b class="sr-only">Open navigation</b></button><nav class="primary-nav" id="primary-nav" aria-label="Main navigation">{links}</nav><button class="search-toggle" aria-label="Search this site" data-search-open><span class="search-icon"></span></button></div><div class="nav-rule"></div></header>'''

def footer():
    return '''<footer class="site-footer"><div class="footer-top"><div class="footer-brand"><span class="footer-seal">A</span><div><strong>AMBALANDIA</strong><p>Where Culture, Humanity & History Meet the Future</p></div></div><p class="footer-statement">Preserving historical memory.<br>Advancing knowledge.<br>Connecting cultures and institutions.</p><div class="footer-contact"><span class="eyebrow">CORRESPONDENCE</span><a href="mailto:info@ambalandia.com">info@ambalandia.com</a><span>Rome – Italy</span></div></div><div class="footer-links"><div><span class="eyebrow">EXPLORE</span><a href="/institution/">The Institution</a><a href="/magazine/">Magazine</a><a href="/publishing/">Publishing</a></div><div><span class="eyebrow">THE UNIVERSE</span><a href="/news-flash/">News Flash</a><a href="/spotlight/">Spotlight</a><a href="/library/">Digital Library</a><a href="/multimedia/">Multimedia</a></div><div><span class="eyebrow">ENGAGE</span><a href="/cooperation/">Dialogue & Cooperation</a><a href="/terrapromessa/">Terrapromessa</a><a href="/contact/">Contact</a></div><div class="footer-note">This first-release preview uses supplied materials. Editorial records, rights, and contact routes require owner confirmation before public launch.</div></div><div class="footer-bottom"><span>© 2026 AMBALANDIA · www.ambalandia.com</span><span>MEMORY · HUMANITY · UNDERSTANDING</span></div></footer><div class="search-backdrop" data-search-backdrop hidden><section class="search-panel" role="dialog" aria-modal="true" aria-labelledby="search-title"><button class="search-close" data-search-close aria-label="Close search">×</button><span class="eyebrow">DISCOVER THE UNIVERSE</span><h2 id="search-title">What are you looking for?</h2><label class="sr-only" for="site-search">Search AMBALANDIA</label><input id="site-search" type="search" placeholder="Search sections and topics"><div class="search-results" data-search-results><a href="/news-flash/">News Flash <small>Verified reporting & documentary context</small></a><a href="/magazine/">Magazine <small>Culture, history & international perspective</small></a><a href="/library/">Digital Library <small>Historical and documentary resources</small></a><a href="/cooperation/">Dialogue & Cooperation <small>Institutional engagement</small></a></div><p class="search-hint">Search this site’s sections and editorial environments.</p></section></div><script src="/assets/site.js" defer></script>'''

def base(title, description, active, content):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="description" content="{escape(description, quote=True)}"><meta name="theme-color" content="#073e70"><title>{escape(title)} | AMBALANDIA</title><link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/site.css"></head><body>{nav(active)}<main id="main">{content}</main>{footer()}</body></html>'''

def home():
    tiles=[]
    for g in GATEWAYS:
        visual = f'<img src="{g["image"]}" alt="" loading="lazy">' if g["image"] else f'<span class="media-symbol {"star" if g.get("symbol") == "✦" else "play"}" aria-hidden="true">{escape(g.get("symbol", "✦"))}</span>'
        tiles.append(f'''<a class="gateway-card {g['tone']}" href="{g['href']}"><div class="gateway-visual">{visual}<span class="gateway-index">AMB / {len(tiles)+1:02d}</span></div><div class="gateway-copy"><span class="eyebrow">{escape(g['tag'])}</span><h3>{escape(g['name'])}</h3><p>{escape(g['text'])}</p><span class="text-link">Explore {escape(g['name'])}</span></div></a>''')
    archive = [
        ("/assets/dispatch-010.webp","Editorial Dispatch Nº010","Archive reference · confirm record and rights"),
        ("/assets/dispatch-011.webp","Editorial Dispatch Nº011","Archive reference · confirm record and rights"),
        ("/assets/dispatch-012.webp","Editorial Dispatch Nº012","Archive reference · confirm record and rights"),
    ]
    records=''.join(f'<article class="archive-card"><div class="archive-image"><img src="{src}" alt="Supplied cover visual for {escape(name,quote=True)}" loading="lazy"><span>ARCHIVE REFERENCE</span></div><div class="archive-meta"><span>{escape(name)}</span><small>{escape(note)}</small></div></article>' for src,name,note in archive)
    content=f'''<section class="hero"><div class="hero-grid"><div class="hero-copy"><span class="eyebrow light">AN INDEPENDENT CULTURAL-DIPLOMATIC · EDITORIAL · PUBLISHING INSTITUTION</span><h1>Where Culture,<br>Humanity & History<br><em>Meet the Future.</em></h1><p class="hero-lede">Preserving historical memory, advancing knowledge, connecting cultures and institutions, and creating pathways for dialogue, understanding and development.</p><div class="hero-actions"><a class="button button-light" href="#universe">Explore the Universe</a><a class="button button-outline-light" href="/institution/">Discover AMBALANDIA</a></div><div class="hero-footnote"><span class="seal-small">A</span><span>MEMORY <b>·</b> HUMANITY <b>·</b> UNDERSTANDING</span></div></div><div class="hero-art"><div class="hero-globe"></div><div class="vision-card"><img src="/assets/institution-vision.webp" alt="AMBALANDIA Jurisdiction Vision diagram" fetchpriority="high"><span>THE JURISDICTION VISION</span></div><div class="orbit-label orbit-one">HERITAGE</div><div class="orbit-label orbit-two">HUMANITY</div><div class="orbit-label orbit-three">SOVEREIGNTY</div><div class="hero-seal">A<span>AMB</span></div></div></div><div class="hero-bottom"><span>ROME — ITALY</span><span class="hero-line"></span><span>AN INDEPENDENT RECORD · A SHARED UNIVERSE</span><a href="#institution">SCROLL TO EXPLORE</a></div></section>
    <section class="intro-band" id="institution"><div class="section-kicker"><span>01</span><span>THE INSTITUTION</span></div><div class="intro-band-copy"><h2>A place for memory,<br><em>knowledge, and dialogue.</em></h2><p>AMBALANDIA connects cultural preservation with editorial work, publishing, documentary resources, and institutional cooperation. Each environment has a distinct role, joined by a commitment to clarity, dignity, and responsible engagement.</p><a class="text-link dark" href="/institution/">Learn about the institution</a></div><div class="value-stamps"><div><span>H</span><small>HERITAGE</small></div><div><span>S</span><small>SOCIAL IDENTITY</small></div><div><span>H</span><small>HUMANITY</small></div><div><span>S</span><small>SOVEREIGNTY</small></div></div></section>
    <section class="universe-section" id="universe"><div class="section-heading"><div><div class="section-kicker"><span>02</span><span>THE AMBALANDIA UNIVERSE</span></div><h2>Many doors.<br><em>One universe.</em></h2></div><p>Explore the magazine, editorial desk, archive, and audiovisual work. Each has its own voice and a permanent place in the record.</p></div><div class="gateway-grid">{''.join(tiles)}</div></section>
    <section class="newsroom-section"><div class="newsroom-copy"><div class="section-kicker light"><span>03</span><span>THE EDITORIAL STANDARD</span></div><h2>Evidence first.<br><em>Context always.</em></h2><p>News Flash is designed for original reporting and carefully attributed coverage. Every report should show its sources, distinguish fact from allegation and analysis, and correct the record openly when needed.</p><a class="button button-light" href="/news-flash/">Explore News Flash</a><div class="workflow"><span>ACQUIRE</span><i></i><span>EXAMINE</span><i></i><span>AUTHORIZE</span><i></i><span>PRESERVE</span></div></div><div class="newsroom-side"><span class="eyebrow light">BUILT FOR A PERMANENT RECORD</span><div class="principle"><b>01</b><div><strong>Source every claim</strong><p>Keep the path from assertion to evidence visible.</p></div></div><div class="principle"><b>02</b><div><strong>Attribute the original</strong><p>Curated coverage points readers back to its source.</p></div></div><div class="principle"><b>03</b><div><strong>Correct with care</strong><p>Make changes visible and retain the record.</p></div></div></div></section>
    <section class="archive-section"><div class="section-heading archive-heading"><div><div class="section-kicker"><span>04</span><span>FROM THE SUPPLIED ARCHIVE</span></div><h2>Editorial dispatches<br><em>for review.</em></h2></div><p>These covers came with the handover as editorial references. They are displayed here as archive examples while publication details, underlying copy, and reuse permissions are confirmed.</p></div><div class="archive-grid">{records}</div><a class="text-link dark" href="/news-flash/">Visit the News Flash desk</a></section>
    <section class="cooperation-band"><div class="cooperation-emblem"><span>A</span></div><div><div class="section-kicker light"><span>05</span><span>DIALOGUE & COOPERATION</span></div><h2>Connecting institutions,<br><em>ideas, and cultures.</em></h2><p>An independent platform for intellectual exchange and constructive engagement, grounded in consent, clarity, and defined responsibilities.</p><a class="button button-outline-light" href="/cooperation/">Explore cooperation</a></div><div class="cooperation-aside"><span class="eyebrow light">AN OPEN DOOR</span><p>Institutional visibility<br>Narrative development<br>Collaborative dossiers<br>Cultural exchange</p></div></section>
    <section class="professional-band"><div class="professional-mark">TP</div><div><div class="section-kicker"><span>06</span><span>INDEPENDENT PROFESSIONAL SERVICES</span></div><h2>Terrapromessa</h2><p>A separate professional identity and inquiry path for document architecture and commercial pathway facilitation.</p><a class="text-link dark" href="/terrapromessa/">Explore Terrapromessa</a></div><div class="professional-note"><span class="eyebrow">CLEAR BOUNDARIES</span><p>Editorial independence is distinct from paid services. Engagements require clear scope, appropriate permissions, and transparent terms.</p></div></section>
    <section class="closing-cta"><span class="eyebrow light">EXPLORE THE AMBALANDIA UNIVERSE</span><h2>Discover a record<br>taking shape.</h2><p>Move from the institution to the stories, publications, and resources that connect its work.</p><div class="hero-actions"><a class="button button-light" href="/magazine/">Explore the magazine</a><a class="button button-outline-light" href="/contact/">Contact AMBALANDIA</a></div></section>'''
    return base("Where Culture, Humanity & History Meet the Future", "AMBALANDIA connects cultural preservation, editorial work, publishing, documentary resources, and institutional cooperation.", "", content)

def page_html(slug, data):
    active = {"magazine":"Magazine","news-flash":"News Flash","library":"Digital Library","terrapromessa":"Terrapromessa"}.get(slug,data["title"])
    image = f'''<figure class="inner-visual"><img src="{data['image']}" alt="{escape(data['image_alt'],quote=True)}"><figcaption>SUPPLIED SOURCE VISUAL · OWNER REVIEW PENDING</figcaption></figure>''' if data.get("image") else '<div class="inner-visual abstract-visual"><span class="abstract-seal">A</span><span class="abstract-caption">MEMORY · HUMANITY · UNDERSTANDING</span></div>'
    cards=[]
    for section in data["sections"]:
        entries=''.join(f'<article class="detail-card"><span class="detail-rule"></span><h3>{escape(title)}</h3><p>{escape(text)}</p></article>' for title,text in section.get("cards",[]))
        cards.append(f'''<section class="content-section"><div class="content-section-heading"><span class="eyebrow">{escape(data['eyebrow'])}</span><h2>{escape(section['title'])}</h2><p>{escape(section['text'])}</p></div>{f'<div class="detail-grid">{entries}</div>' if entries else ''}</section>''')
    caution=f'''<aside class="review-note"><span class="review-mark">i</span><div><strong>Owner review before public release</strong><p>{escape(data['note'])}</p></div></aside>'''
    content=f'''<section class="inner-hero {'gold' if data.get('accent')=='gold' else ''}"><div class="inner-hero-copy"><div class="breadcrumb"><a href="/">Home</a><span>/</span><span>{escape(data['title'])}</span></div><span class="eyebrow light">{escape(data['eyebrow'])}</span><h1>{escape(data['title'])}</h1><p>{escape(data['intro'])}</p><a class="button button-light" href="#content">Explore this section</a></div>{image}<div class="inner-hero-index">AMBALANDIA UNIVERSE <span>·</span> {escape(data['title']).upper()}</div></section><div class="inner-content" id="content">{''.join(cards)}{caution}<section class="next-step"><span class="eyebrow">CONTINUE EXPLORING</span><h2>One universe.<br><em>Many ways in.</em></h2><div class="next-links"><a href="/news-flash/">News Flash <span>Editorial desk</span></a><a href="/magazine/">Magazine <span>Culture & ideas</span></a><a href="/library/">Digital Library <span>Documentary record</span></a></div></section></div>'''
    return base(data["title"], data["intro"], active, content)

def main():
    DIST.mkdir(exist_ok=True)
    (DIST / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (DIST / "index.html").write_text(home(), encoding="utf-8")
    paths={"institution":"institution","magazine":"magazine","publishing":"publishing","news-flash":"news-flash","spotlight":"spotlight","library":"library","multimedia":"multimedia","cooperation":"cooperation","terrapromessa":"terrapromessa","contact":"contact"}
    for slug, folder in paths.items():
        destination=DIST/folder
        destination.mkdir(parents=True,exist_ok=True)
        destination.joinpath("index.html").write_text(page_html(slug,PAGES[slug]),encoding="utf-8")
    print(f"Generated homepage and {len(paths)} institutional sections in {DIST}")

if __name__ == "__main__":
    main()
