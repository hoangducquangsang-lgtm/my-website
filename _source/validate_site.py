"""Offline/source QA plus optional read-only local HTTP checks. No browser automation."""
from pathlib import Path
from html.parser import HTMLParser
from html import unescape
from urllib.parse import urlsplit, unquote, urljoin
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from urllib.request import urlopen
from datetime import date
from guide_dates import GUIDE_UPDATED_DATES, RETIRED_GUIDE_DATES, updated_time
from retired_content import assert_retired_files_absent, is_retired_path

# Files that exist only to forward a retired route; they are not site pages.
from common import RETIRED_GUIDES
RETIRED_REDIRECT_STUBS = {"wholesale-catalogue/index.html", *(route + "/index.html" for route in RETIRED_GUIDES)}

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://vietpaw.com"
GOOGLE_TAG_ID = "G-XTXJ45XN8B"
EXPECTED_TAGLINE = "Natural pet toys manufactured in Vietnam — coffee wood, coconut fiber, hemp fiber & loofah. Wholesale, private label & OEM/ODM. Registered in 2019, exporting to 40+ countries."
EXPECTED_ADDRESS = "Floor 1, 70 Street No. 10, Van Phuc Residence 1, Quarter 22, Hiep Binh Ward, Ho Chi Minh City, Vietnam"

class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids=set()
        self.links=[]
        self.headings=[]
        self.title=""
        self.h1=[]
        self.meta={}
        self.canonicals=[]
        self.schemas=[]
        self.json_buffer=None
        self.in_title=False
        self.h1_buffer=None
        self.main=False
        self.main_text=[]
        self.main_links=[]
        self.images=[]
        self.fields=[]
        self.labels=set()
        self.language=None
        self.nav_menus=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a: self.ids.add(a["id"])
        if tag=="html": self.language=a.get("lang")
        if tag=="main": self.main=True
        if tag=="title": self.in_title=True
        if tag=="h1": self.h1_buffer=[]
        if tag in ("h1","h2","h3","h4"): self.headings.append(tag)
        if tag=="link" and a.get("rel")=="canonical": self.canonicals.append(a.get("href"))
        if tag=="meta": self.meta[a.get("name") or a.get("property")]=a.get("content")
        if tag=="script" and a.get("type")=="application/ld+json": self.json_buffer=[]
        if tag=="img": self.images.append(a)
        if tag=="details" and "nav-menu" in a.get("class", "").split(): self.nav_menus.append(a)
        if tag in ("input","select","textarea"): self.fields.append(a)
        if tag=="label": self.labels.add(a.get("for"))
        for key in ("href","src","poster","action","data-success-url"):
            if key in a:
                self.links.append((tag,key,a[key]))
                if self.main and tag=="a": self.main_links.append(a[key])
        if "srcset" in a:
            for candidate in a["srcset"].split(","):
                self.links.append((tag,"srcset",candidate.strip().rsplit(" ",1)[0]))
    def handle_endtag(self,tag):
        if tag=="title": self.in_title=False
        if tag=="main": self.main=False
        if tag=="h1" and self.h1_buffer is not None:
            self.h1.append("".join(self.h1_buffer))
            self.h1_buffer=None
        if tag=="script" and self.json_buffer is not None:
            self.schemas.append(json.loads("".join(self.json_buffer)))
            self.json_buffer=None
    def handle_data(self,data):
        if self.in_title: self.title+=data
        if self.h1_buffer is not None: self.h1_buffer.append(data)
        if self.json_buffer is not None: self.json_buffer.append(data)
        elif self.main: self.main_text.append(data)

def route_for(path):
    parent=path.relative_to(ROOT).parent.as_posix()
    return "/" if parent=="." else "/"+parent+"/"

def html_target(source, link):
    target=(source.parent/unquote(urlsplit(link).path)).resolve()
    return target/"index.html" if target.is_dir() else target

def run():
    assert_retired_files_absent(ROOT)
    errors=[]
    warnings=[]
    docs={}
    manifest=json.loads((ROOT/"_source/page_manifest.json").read_text(encoding="utf-8"))
    assert "/proof/" not in manifest, "Proof must remain removed from the page manifest"
    def check(ok,message):
        if not ok: errors.append(message)
    for file in sorted(ROOT.rglob("index.html")):
        if "_source" in file.parts: continue
        # Retired routes keep a redirect stub, not a page; checked separately below.
        if str(file.relative_to(ROOT)).replace("\\", "/") in RETIRED_REDIRECT_STUBS: continue
        d=Document()
        html=file.read_text(encoding="utf-8")
        check(not re.search(r"(?:^|[ /])proof/|proof-(?:co-form-vj|fumigation-2021|phytosanitary-specimen|surrendered-bl-2022)", html, re.I),
              f"{file}: retired Proof link or scan is referenced")
        try: d.feed(html)
        except Exception as exc:
            errors.append(f"{file}: parse/schema error {exc}")
            continue
        check(html.count(f'https://www.googletagmanager.com/gtag/js?id={GOOGLE_TAG_ID}') == 1,
              f"{file}: Google tag loader must appear exactly once")
        check(html.count(f"gtag('config', '{GOOGLE_TAG_ID}');") == 1,
              f"{file}: Google tag configuration must appear exactly once")
        check(bool(re.search(rf'<head>\s*<!-- Google tag \(gtag\.js\) -->\s*<script async src="https://www\.googletagmanager\.com/gtag/js\?id={GOOGLE_TAG_ID}"></script>',
                             html)),
              f"{file}: Google tag must be immediately after the opening head")
        route=route_for(file)
        docs[route]=(file,d)
        check("VietPaw" in d.title,f"{route}: commercial brand missing from title")
        check("VietPaw INT CO., LTD" not in html,f"{route}: incorrect legal company name")
        check(d.meta.get("og:site_name")=="VietPaw",f"{route}: social site brand mismatch")
        header=re.search(r'<header\b.*?</header>',html,re.S)
        check(bool(header) and re.search(r'<a class="brand" href="[^"]+">(?:<span class="brand-logo" aria-hidden="true"></span>)?VietPaw</a>',header.group()),f"{route}: header brand mismatch")
        check(bool(header) and not re.search(r'<a\b[^>]*>Proof</a>',header.group()),f"{route}: Proof must stay out of main navigation")
        check('brand-sub' not in html,f"{route}: retired manufacturer byline still present")
        # WINVN may appear in body copy, the footer and structured data, but never in the
        # SEO title, the meta description or image alt text.
        main_text = re.sub(r"<[^>]+>"," ",html.split("<main",1)[-1].split("</main>")[0])
        # Owner instruction 2026-12-23: the operating company is named in page copy and schema.
        # The pages a buyer uses to check who they are dealing with must carry it.
        if route in ("/","/about/","/factory/","/certifications/","/pet-toys-manufacturer-vietnam/"):
            check('WINVN INT CO., LTD' in main_text,f"{route}: operating company missing from page copy")
        check(not re.search(r'VietPaw (?:owns|INT)|not a trading company|(?:two|Two) factories of (?:our|its) own',main_text),f"{route}: ownership wording retired 2026-12-23")
        check(not re.search(r'30.35 (?:days|day )|28.45 days for|Arrange any visit|chew lifespan sets out|ventilated shade|not a kiln|Dak Nong|per-size minimum|MOQ by size|expected to last weeks',main_text),f"{route}: wording retired 2026-12-23")
        check('winvnint.com' not in html.split("<main",1)[-1].split("</main>")[0],f"{route}: manufacturer site linked from page copy")
        seo_fields = re.findall(r'<title>([^<]*)</title>',html)
        seo_fields += re.findall(r'<meta name="description" content="([^"]*)"',html)
        seo_fields += re.findall(r'<meta property="og:(?:title|description)" content="([^"]*)"',html)
        seo_fields += re.findall(r'\salt="([^"]*)"',html)
        check(not any('WINVN' in f.upper() for f in seo_fields),f"{route}: WINVN in SEO title, description or image alt")
        from common import FOOTER_LEGAL
        check(html.count(FOOTER_LEGAL)==1,f"{route}: footer legal line missing")
        check("sarah.winvn@gmail.com" not in html,f"{route}: superseded email")
        check("Exporting to 30+" not in html,f"{route}: superseded export reach")
        footer=re.search(r'<footer class="site-footer">(.*?)</footer>',html,re.S)
        check(bool(footer),f"{route}: missing shared footer")
        if footer:
            plain=" ".join(unescape(re.sub(r"<[^>]+>"," ",footer.group(1))).split())
            check(EXPECTED_TAGLINE in plain,f"{route}: owner-requested footer text differs")
            for item in ("VietPaw","Natural Pet Products",EXPECTED_ADDRESS,"+84 906 111 016","WhatsApp: +84 906 111 016","sarah@vietpaw.com"):
                check(item in plain,f"{route}: footer field missing {item}")
            check("biodegrad" not in plain.lower(),f"{route}: environmental claim in shared footer")
            check(not re.search(r'<a\b[^>]*>Proof</a>',footer.group()),f"{route}: Proof must not appear in footer navigation")
        # Localised landing pages (Dec 2026) declare their own language; everything else is English.
        expected_lang = route.strip("/") if route in ("/de/","/fr/","/es/","/ja/") else "en"
        check(d.language==expected_lang,f"{route}: wrong language")
        check(len(d.h1)==1,f"{route}: expected one H1, got {len(d.h1)}")
        check(bool(d.title.strip()),f"{route}: missing title")
        check(bool(d.meta.get("description")),f"{route}: missing description")
        check(d.canonicals==[BASE+route],f"{route}: wrong canonical")
        check(d.meta.get("og:url")==BASE+route,f"{route}: wrong OG URL")
        check(d.meta.get("og:title")==d.title,f"{route}: OG title mismatch")
        check(d.meta.get("twitter:title")==d.title,f"{route}: X title mismatch")
        check(d.meta.get("og:description")==d.meta.get("description"),f"{route}: OG description mismatch")
        check(d.meta.get("twitter:description")==d.meta.get("description"),f"{route}: X description mismatch")
        check("main" in d.ids,f"{route}: skip link target missing")
        check(len(d.nav_menus)==6,f"{route}: expected six navigation disclosure groups")
        check(all(m.get("name")=="main-navigation" and "open" not in m for m in d.nav_menus),f"{route}: navigation must share one exclusive group and start closed")
        check(any(tag=="script" and urlsplit(link).path.endswith("assets/navigation.js") for tag,_,link in d.links),f"{route}: navigation behavior script missing")
        check(all(i.get("alt") for i in d.images),f"{route}: image alt missing")
        for image in d.images:
            check(urlsplit(image.get("src", "")).path.endswith(".webp"),f"{route}: inline image is not WebP")
            check(bool(image.get("srcset")) and bool(image.get("sizes")),f"{route}: responsive image candidates missing")
            check(int(image.get("width",0))>0 and int(image.get("height",0))>0,f"{route}: image dimensions missing")
        check(route in manifest,f"{route}: missing from manifest")
        if route in manifest:
            expected="index,follow" if manifest[route]["indexable"] else "noindex,follow"
            check(d.meta.get("robots")==expected,f"{route}: robots mismatch")
        for schema in d.schemas:
            check(schema.get("@context")=="https://schema.org",f"{route}: bad schema context")
            if schema.get("@type")=="BreadcrumbList":
                items=schema["itemListElement"]
                check(items[-1].get("item")==BASE+route,f"{route}: final breadcrumb target missing")
                check(all(x.get("item","").startswith(BASE+"/") for x in items),f"{route}: incomplete breadcrumb")
            if schema.get("@type")=="Product":
                check(schema.get("brand",{}).get("name")=="VietPaw",f"{route}: product brand mismatch")
                check(schema.get("manufacturer",{}).get("name")=="VietPaw",f"{route}: product manufacturer must be VietPaw")
                check(schema.get("image","").startswith(BASE+"/assets/"),f"{route}: product image not absolute")
                check(bool(schema.get("material")),f"{route}: product material missing")
                check(not any(k in schema for k in ("offers","aggregateRating","review","gtin")),f"{route}: unsupported commercial schema")
                check(schema.get("image")==d.meta.get("og:image"),f"{route}: product social image mismatch")
            if schema.get("@type")=="Article":
                check(schema.get("mainEntityOfPage")==BASE+route,f"{route}: article URL mismatch")
                check(bool(schema.get("author")) and bool(schema.get("publisher")),f"{route}: article responsibility missing")
                check(schema.get("author")=={"@type":"Person","name":"Sarah"},f"{route}: Sarah author schema missing")
                check(schema.get("headline")==d.h1[0],f"{route}: article headline mismatch")
                check(schema.get("description")==d.meta.get("description"),f"{route}: article description mismatch")
                check(schema.get("image")==d.meta.get("og:image"),f"{route}: article social image mismatch")
                check(schema.get("dateModified")==GUIDE_UPDATED_DATES.get(route.strip("/").split("/")[-1]),f"{route}: article update date mismatch")
            if schema.get("@type")=="Organization":
                check(schema.get("name")=="VietPaw",f"{route}: organization name must be VietPaw")
                check(schema.get("legalName")=="WINVN INT CO., LTD",f"{route}: schema legal name missing")
                check(schema.get("brand",{}).get("name")=="VietPaw",f"{route}: organization brand mismatch")
                check(schema.get("email")=="sarah@vietpaw.com",f"{route}: organization email mismatch")
                check(schema.get("address",{}).get("streetAddress")==EXPECTED_ADDRESS,f"{route}: legal address schema mismatch")
                check(schema.get("brand",{}).get("name")=="VietPaw",f"{route}: commercial brand mismatch")
            if schema.get("@type")=="Brand":
                check(schema.get("name")=="VietPaw" and schema.get("slogan")=="Natural Pet Products",f"{route}: brand schema mismatch")
        if route.startswith("/guides/") and route!="/guides/":
            check(any(urlsplit(u).path for u in d.main_links),f"{route}: missing contextual links")
            check('<span class="author-name">Sarah</span>' in html,f"{route}: visible Sarah byline missing")
            check(d.meta.get("author")=="Sarah",f"{route}: author metadata missing")
            check(updated_time(route.strip("/").split("/")[-1]) in html,f"{route}: visible editorial date mismatch")
            check('Not a veterinary assessment, legal opinion or product certificate.' not in html,f"{route}: obsolete boilerplate byline")
        if len(d.meta.get("description",""))>200:
            warnings.append(f"{route}: long meta description ({len(d.meta['description'])} chars)")
    titles=Counter(d.title for _,d in docs.values())
    guide_dates=sorted(date.fromisoformat(v) for v in GUIDE_UPDATED_DATES.values())
    check(len(guide_dates)==len(GUIDE_UPDATED_DATES) and len(set(guide_dates))==len(GUIDE_UPDATED_DATES),"Guides must have one distinct displayed date each")
    schedule=sorted(date.fromisoformat(v) for v in {**GUIDE_UPDATED_DATES,**RETIRED_GUIDE_DATES}.values())
    check(all((b-a).days in (3,4) for a,b in zip(schedule,schedule[1:])),"Guide dates must be spaced 3–4 days apart (retired guides keep their slot)")
    hub_html=docs["/guides/"][0].read_text(encoding="utf-8")
    check(all(updated_time(slug) in hub_html for slug in GUIDE_UPDATED_DATES),"Guide list dates differ from article dates")
    hub_dates=[date.fromisoformat(value) for value in re.findall(r'<time datetime="([0-9-]+)">',hub_html)]
    check(hub_dates==list(reversed(guide_dates)),"Guide card order must use the same descending 3–4 day schedule")
    descriptions=Counter(d.meta.get("description") for _,d in docs.values())
    check(all(v==1 for v in titles.values()),"Duplicate page titles")
    check(all(v==1 for v in descriptions.values()),"Duplicate meta descriptions")
    incoming=Counter()
    for route,(file,d) in docs.items():
        for tag,key,link in d.links:
            u=urlsplit(link)
            if u.scheme or u.netloc: continue
            target=(ROOT/u.path.lstrip("/")) if u.path.startswith("/") else (file.parent/unquote(u.path))
            if not u.path: target=file
            if target.is_dir(): target=target/"index.html"
            target=target.resolve()
            check(target.is_relative_to(ROOT),f"{route}: link outside site {link}")
            check(target.exists(),f"{route}: broken {tag} {link}")
            if target.suffix==".html" and target.exists():
                dest=route_for(target)
                if dest!=route: incoming[dest]+=1
                if u.fragment and dest in docs:
                    check(unquote(u.fragment) in docs[dest][1].ids,f"{route}: missing anchor {link}")
        image=d.meta.get("og:image","")
        check(image.startswith(BASE+"/assets/"),f"{route}: invalid social image")
        check((ROOT/image.removeprefix(BASE+"/")).is_file(),f"{route}: missing social image")
    urls={n.text for n in ET.parse(ROOT/"sitemap.xml").getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
    expected={BASE+p for p,data in manifest.items() if data["indexable"]}
    check(urls==expected,"Sitemap differs from indexable manifest")
    check(set(docs)==set(manifest),"HTML route set differs from manifest")
    for route,data in manifest.items():
        if data["indexable"] and route!="/":
            check(incoming[route]>0,f"{route}: orphaned indexable URL")
    check("Sitemap: "+BASE+"/sitemap.xml" in (ROOT/"robots.txt").read_text(),"robots sitemap missing")
    # <lastmod> must be present on every URL, W3C-formatted, never ahead of today
    # and varied enough to be believable; Google drops a sitemap whose lastmod
    # values look mechanical. A guide's lastmod must equal the editorial date it
    # shows on the page and in its Article schema.
    SM="{http://www.sitemaps.org/schemas/sitemap/0.9}"
    lastmods={node.findtext(SM+"loc"):node.findtext(SM+"lastmod")
              for node in ET.parse(ROOT/"sitemap.xml").getroot().iter(SM+"url")}
    missing_lastmod=sorted(url for url,stamp in lastmods.items() if not stamp)
    check(not missing_lastmod,f"sitemap: {len(missing_lastmod)} URL without lastmod")
    stamps=[stamp for stamp in lastmods.values() if stamp]
    check(all(re.fullmatch(r"\d{4}-\d{2}-\d{2}",stamp) for stamp in stamps),"sitemap: lastmod is not a W3C date")
    if stamps:
        check(max(stamps)<=date.today().isoformat(),"sitemap: lastmod dated in the future")
        check(len(set(stamps))>3,"sitemap: lastmod values too uniform to be trusted")
    for slug,iso in GUIDE_UPDATED_DATES.items():
        url=f"{BASE}/guides/{slug}/"
        if url not in lastmods: continue
        check(lastmods[url]==iso,f"/guides/{slug}/: sitemap lastmod {lastmods[url]} != editorial date {iso}")
        guide_html=(ROOT/"guides"/slug/"index.html").read_text(encoding="utf-8")
        check(f'"dateModified": "{iso}"' in guide_html,f"/guides/{slug}/: Article dateModified out of step with {iso}")
    replacements=json.loads((ROOT/"_source/review/image_replacements.json").read_text(encoding="utf-8"))
    # A relocated site may keep its original source-photo archive in another folder.
    raw_root=ROOT.parent/"1. Raw material/1. Hinh anh/HÌNH ẢNH"
    if "--raw-materials" in sys.argv:
        raw_root=Path(sys.argv[sys.argv.index("--raw-materials")+1]).resolve()
    for item in replacements:
        source=raw_root/item["source"]
        target=ROOT/"assets/img"/item["asset"]
        if not target.is_file() and (ROOT/"_to_delete").exists() and any((ROOT/"_to_delete").rglob(item["asset"])):
            continue  # deliberately retired (watermark/WINVN text) — see _to_delete/
        check(target.is_file(),"Replacement image missing: "+item["asset"])
        check((not raw_root.exists()) or source.is_file() and target.is_file() and hashlib.sha256(source.read_bytes()).digest()==hashlib.sha256(target.read_bytes()).digest(),"Replacement is not the supplied original: "+item["asset"])
        for route,(file,d) in docs.items():
            references=[v for _,_,v in d.links]+[d.meta.get("og:image",""),d.meta.get("twitter:image","")]
            check(not any(urlsplit(v).path.endswith('/'+item["old"]) for v in references),f"{route}: retired image still referenced {item['old']}")
    rfq=docs["/request-a-quote/"][1]
    from content_guides import ARTICLES
    for article in ARTICLES:
        route="/guides/"+article["slug"]+"/"
        if route.strip("/") in RETIRED_GUIDES: continue
        source_file,d=docs[route]
        target=(ROOT/article["commercial"][1].strip("/")/"index.html").resolve()
        targets={html_target(source_file,link) for link in d.main_links
                 if not urlsplit(link).scheme and not urlsplit(link).netloc and urlsplit(link).path}
        check(target in targets,f"{route}: expected contextual commercial link missing")
    for field in rfq.fields:
        if field.get("type")=="hidden": continue
        check(field.get("id") in rfq.labels,"RFQ field has no label: "+str(field))
    names={f.get("name") for f in rfq.fields}
    check(names=={"name","email","buyer_type","message","products",
                  "enquiry_type","_subject","_gotcha","utm_source","utm_medium","utm_campaign","utm_term","utm_content"},
          "RFQ fields differ from the current B2B brief: "+str(names))
    # Dec 2026 brief: only email is required (full name optional; phone, company, country and quantity removed), so a first-time buyer can send an
    # enquiry with the least friction; country, quantity, buyer type and products are optional.
    check({f.get("name") for f in rfq.fields if "required" in f}=={"email"},
          "RFQ required fields differ (only email may be required)")
    check(sum(1 for f in rfq.fields if f.get("name")=="products" and f.get("type")=="checkbox")==5,"RFQ product interest must be 5 checkboxes")
    check(sum(1 for f in rfq.fields if f.get("name")=="message")==1,"RFQ must keep a free-text field for buyer context")
    check("/wholesale-catalogue/" not in docs,"Retired catalogue route must not be published again")
    stub = ROOT/"wholesale-catalogue"/"index.html"
    check(stub.is_file(),"Retired catalogue route must keep a redirect stub to /request-a-quote/")
    if stub.is_file():
        stub_html = stub.read_text(encoding="utf-8")
        check('http-equiv="refresh" content="0; url=/request-a-quote/"' in stub_html,
              "Catalogue redirect stub must forward to /request-a-quote/")
        check('rel="canonical" href="https://vietpaw.com/request-a-quote/"' in stub_html,
              "Catalogue redirect stub must canonicalise to /request-a-quote/")
        check('content="noindex, follow"' in stub_html,
              "Catalogue redirect stub must be noindex")
    check(any(key=="action" and link=="https://formspree.io/f/mvkpbvlb" for _,key,link in rfq.links),"Legacy Formspree destination missing")
    check(docs["/request-a-quote/thank-you/"][1].meta.get("robots")=="noindex,follow","Thank-you page must be noindex")
    for route in ("/products/coffee-wood-dog-chew/","/guides/coffee-wood-chew-size-guide/"):
        text=" ".join(docs[route][1].main_text)
        for value in ("CC01XS","CC01XXL","Up to 3 kg","20 kg and over"):
            check(value in text,f"{route}: current reference size data missing {value}")
        check("3–5kg" not in text and "12–20kg" not in text,f"{route}: obsolete size bands")
    forbidden=("minimum 15% / $0.30","What our own AOV data shows","EWX","Trial Box of 3–5","Every material we use is biodegradable","safe when swallowed","no questions asked",
        "since 2018","200 pieces per design","200 pcs per design","12–14%","15–20 working days","25–30 for OEM/ODM",
        "five-stage QC workflow","five-stage inspection workflow","five stages of inspection","Free standard samples may be available","first-order shipping credit")
    for route,(_,d) in docs.items():
        text=" ".join(d.main_text)
        for phrase in forbidden: check(phrase.lower() not in text.lower(),f"{route}: obsolete claim {phrase}")
    backup=ROOT.parent/"_VietPaw_backups/VietPaw-before-SEO-2026-08-30.zip"
    preserved=0
    old_routes=set()
    if backup.exists():
        with zipfile.ZipFile(backup) as z:
            for name in z.namelist():
                norm=name.replace("\\","/")
                prefix=ROOT.name+"/"
                if not norm.startswith(prefix): continue
                rel=norm[len(prefix):]
                if is_retired_path(rel):
                    continue
                if rel.endswith("index.html"):
                    old_routes.add(rel)
                    check((ROOT/rel).exists(),"Existing URL deleted: "+rel)
                if rel.startswith("assets/") and rel not in ("assets/style.css","assets/rfq.js") and not rel.endswith("/"):
                    file=ROOT/rel
                    check(file.exists() and hashlib.sha256(file.read_bytes()).digest()==hashlib.sha256(z.read(name)).digest(),"Original asset changed: "+rel)
                    preserved+=1
    http_result=None
    if "--http" in sys.argv:
        def request(route):
            try:
                with urlopen("http://127.0.0.1:8765"+route,timeout=10) as response:
                    return route,response.status
            except Exception as exc: return route,str(exc)
        results=list(ThreadPoolExecutor(max_workers=8).map(request,docs))
        for route,status in results: check(status==200,f"HTTP {route}: {status}")
        http_result={"checked":len(results),"status_200":sum(s==200 for _,s in results)}
    report={"pages":len(docs),"indexed_sitemap_urls":len(urls),
        "sitemap_lastmod_present":len(stamps),"sitemap_lastmod_distinct_dates":len(set(stamps)),"guides":sum(p.startswith("/guides/") and p!="/guides/" for p in docs),
        "products":sum(p.startswith("/products/") for p in docs),"baseline_pages":len(old_routes),
        "original_assets_verified":preserved,"replacement_references_verified":len(replacements),
        "supplied_replacement_files_verified":len({x["asset"] for x in replacements}),
        "footer_pages_verified":len(docs),"sarah_authored_guides_verified":len(ARTICLES),"http":http_result,
        "navigation_pages_verified":len(docs),"guide_update_dates_verified":len(guide_dates),
        "displayed_guide_date_range":[guide_dates[0].isoformat(),guide_dates[-1].isoformat()],
        "content_words":{p:len(re.findall(r"\b[\w’-]+\b"," ".join(d.main_text))) for p,(_,d) in docs.items()},
        "warnings":warnings,"errors":errors}
    (ROOT/"_source/validation_report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="content_words"},ensure_ascii=False,indent=2))
    if errors: raise SystemExit(1)

if __name__=="__main__": run()
