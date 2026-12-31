#!/usr/bin/env python3
"""Generates every page of entretienlaval.ca from tools/content.py. Run: python3 tools/build.py"""
import datetime, glob, hashlib, html, json, os, re, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import content as C
import content_order as O

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "src")
TODAY = datetime.date.today().isoformat()
YEAR = datetime.date.today().year
rd = lambda p: open(os.path.join(SRC, p), encoding="utf-8").read()
ICON = json.load(open(os.path.join(SRC, "icons.json"), encoding="utf-8"))
SPRITE = rd("sprite.html")
LANGS = ("fr", "en")
BIZ_ID = C.SITE + "/#business"
CUR = ' aria-current="page"'
HID = '<svg aria-hidden="true"'

# ---------- stable page dates (SEO) ----------
# Each page keeps its own published/modified date; "modified" only changes when the page content changes,
# so sitemap <lastmod> and schema dateModified stay trustworthy for Google.
DATES_FILE = os.path.join(ROOT, "tools", "pagedates.json")
DATES = json.load(open(DATES_FILE, encoding="utf-8")) if os.path.exists(DATES_FILE) else {}
D_MOD, D_PUB = "__DATE_MODIFIED__", "__DATE_PUBLISHED__"
GSC = getattr(C, "GOOGLE_SITE_VERIFICATION", "")

def git_date(relpath, first=False):
    import subprocess
    args = ["git", "-C", ROOT, "log", "--format=%as"] + (["--diff-filter=A"] if first else ["-1"]) + ["--", relpath]
    try:
        out = subprocess.run(args, capture_output=True, text=True, timeout=20).stdout.split()
        return (out[-1] if first else out[0]) if out else TODAY
    except Exception:
        return TODAY

ROUTES = {"home": {l: C.HOME[l]["path"] for l in LANGS}}
ROUTES.update({k: {l: p[l]["path"] for l in LANGS} for k, p in C.PAGES.items()})
PROD = {p["id"]: p for p in C.PRODUCTS}
OOS = set(O.CHECKOUT["unavailable"])
def oos(pid, lang): return (' <small class="oos">' + O.UI[lang]["oos"] + '</small>') if pid in OOS else ""

def L(key, lang):
    key, _, anchor = key.partition("#")
    return ROUTES[key][lang] + ("#" + anchor if anchor else "")

def fill(s, lang):
    s = re.sub(r"\{\{([\w-]+(?:#[\w-]+)?)\}\}", lambda m: L(m.group(1), lang), s)
    one, many = C.PACK[lang]
    return s.replace("[packs]", many).replace("[pack]", one)

def text(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()
def esc(s): return html.escape(s, quote=True)

def img_tag(name, alt, cls="", lazy=True, hi=False):
    w, h = Image.open(os.path.join(ROOT, "img", name)).size
    extra = (' loading="lazy"' if lazy else "") + (' fetchpriority="high"' if hi else "")
    return f'<img src="/img/{name}" alt="{esc(alt)}" width="{w}" height="{h}" decoding="async"{extra}{cls}>'

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"

# ---------- CSS ----------
def build_css():
    css = rd("fonts.css") + rd("base.css") + rd("extra.css")
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*\n\s*", "\n", css).strip() + "\n"
    h = hashlib.sha1(css.encode()).hexdigest()[:10]
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    for old in glob.glob(os.path.join(ROOT, "assets", "site.*.css")): os.remove(old)
    open(os.path.join(ROOT, "assets", f"site.{h}.css"), "w", encoding="utf-8").write(css)
    return f"/assets/site.{h}.css"

# ---------- shared blocks ----------
def head(lang, title, desc, key, ldobj, image="/img/og-chiffons-eco.jpg", noindex=False, ogtype="website", image_alt=""):
    if not noindex and (len(title) > 65 or len(desc) > 160):
        print(f"SEO length warning [{lang}] {key}: title {len(title)} / desc {len(desc)}")
    iw, ih = Image.open(os.path.join(ROOT, image.lstrip("/"))).size
    alt = image_alt or title
    path = L(key, lang); url = C.SITE + path
    alts = "" if noindex else "".join(f'<link rel="alternate" hreflang="{l}-CA" href="{C.SITE}{L(key, l)}">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{C.SITE}{L(key, "fr")}">'
    other = "en" if lang == "fr" else "fr"
    return f"""<!DOCTYPE html>
<html lang="{lang}-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{url}">{alts}
<meta name="theme-color" content="#4A5D3A">
<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="Chiffons ÉCO — Entretien Laval">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}"><meta property="og:locale" content="{lang}_CA"><meta property="og:locale:alternate" content="{other}_CA">
<meta property="og:image" content="{C.SITE}{image}"><meta property="og:image:width" content="{iw}"><meta property="og:image:height" content="{ih}"><meta property="og:image:alt" content="{esc(alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image:alt" content="{esc(alt)}">
{f'<meta name="google-site-verification" content="{GSC}">' if GSC else ''}{'<meta name="business-profile-verification" content="ZVSFxX2RU5Umz-qEPyUU6kyX9swbB_TyzJy9nt2DkYs">' if (key, lang) == ("home", "fr") and not noindex else ''}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Archivo-600-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/IBMPlexSans-400-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{CSS}">
{ld(ldobj) if ldobj else ''}
</head>"""

def header(lang, key):
    u = C.UI[lang]; other = "en" if lang == "fr" else "fr"
    links = "".join(f'<a href="{L(k, lang)}"{CUR if k == key else ""}>{t}</a>' for t, k in C.NAV[lang])
    return f"""<body>
{SPRITE}
<a class="skip" href="#main">{u['skip']}</a>
<header>
<div class="wrap bar">
<a class="brand" href="{L('home', lang)}"><svg aria-hidden="true"><use href="#mark"></use></svg><span>Chiffons ÉCO<small>ECO RAGS · ENTRETIEN LAVAL</small></span></a>
<nav class="main" aria-label="{u['nav_label']}">{links}</nav>
<div class="tools">
<a class="langsw" href="{L(key, other)}" hreflang="{other}-CA" lang="{other}-CA" title="{u['lang_name']}">{other.upper()}</a>
<a class="call" href="{L("commander" if "commander" in C.PAGES else "home#devis", lang)}">{ICON['arrow'].replace('<svg', HID, 1)}<span>{u["order"] if "commander" in C.PAGES else u["quote"]}</span></a>
<details class="mnav"><summary aria-label="{u['menu']}"><span></span></summary><nav aria-label="{u['menu']}">{links}{order_btn(lang)}<a class="btn btn-ghost" href="{L('home#devis', lang)}">{u['quote']}</a></nav></details>
</div>
</div>
</header>
<main id="main">"""

def footer(lang):
    u = C.UI[lang]
    col = lambda title, keys: f'<div><h2>{title}</h2>' + "".join(f'<a href="{L(k, lang)}">{C.PAGES[k][lang]["short"]}</a>' for k in keys) + "</div>"
    return f"""</main>
<footer>
<div class="wrap">
<div class="fcols">
<div><div class="fbrand"><svg aria-hidden="true"><use href="#mark"></use></svg> Chiffons ÉCO — Entretien Laval</div>
<p class="legal" style="margin-top:14px">{u['foot_tag']}</p>
<p class="legal" style="margin-top:10px"><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><br><a href="https://www.instagram.com/entretienlaval/" rel="noopener">Instagram @entretienlaval</a></p></div>
{col(u['products'], (['commander'] if 'commander' in C.PAGES else []) + ['couleur', 'blancs', 'gros', 'livraison', 'apropos', 'clients'])}
{col(u['sectors'], [k for k in C.SECTOR_KEYS if k != 'gros'] + ['secteurs'])}
{col(u['guides'], ['guide-huileux', 'guide-papier', 'guide-ratine', 'guide-ranger', 'glossaire', 'calculateur', 'faq'])}
</div>
<div class="ftop"><div class="legal">Entretien Laval · NEQ 2280629637 · TPS 783132566 RT0001 · TVQ 4054025241 TQ0001<br>309-1355 Boul. Le Corbusier, Laval, QC H7N 0G4<br><a href="{L('confidentialite', lang)}">{C.PAGES['confidentialite'][lang]['short']}</a></div><div class="legal cityline">{u['delivery_to']} {" · ".join(f'<a href="{L(k, lang)}">{C.PAGES[k][lang]["short"]}</a>' for k in C.CITY_KEYS)}</div></div>
<div class="fbot"><span>© {YEAR} Entretien Laval — Chiffons ÉCO / ECO Rags</span><span><a class="asm-credit" href="https://www.ateliersurmesure.ca" target="_blank" rel="noopener nofollow" style="display:inline-block;padding:6px 14px;border:1px solid currentColor;border-radius:999px;font-size:12px;font-weight:600;line-height:1.2;text-decoration:none;color:inherit;white-space:nowrap">{'Website by' if lang == 'en' else 'Site conçu par'} Atelier Sur Mesure</a></span><span><a href="{L('home', 'fr')}" lang="fr-CA">Français</a> · <a href="{L('home', 'en')}" lang="en-CA">English</a></span></div>
</div>
</footer>
<script>document.querySelectorAll('.mnav a').forEach(function(a){{a.addEventListener('click',function(){{a.closest('details').removeAttribute('open')}})}});</script>
<script async src="https://www.ateliersurmesure.ca/t.js"></script>
<script defer src="/js/mascot.js"></script>
<form name="sondage" data-netlify="true" netlify-honeypot="bot-field" hidden><input name="bot-field"><input name="langue"><input name="page"><input name="trouve"><input name="produit"><input name="quantite"><input name="ville"><input name="commentaire"><input name="courriel"></form>
<script defer src="/js/survey.js"></script>
</body>
</html>
"""

def faq_html(items, lang):
    return '<div class="faq">' + "".join(f'<details><summary>{fill(q, lang)}</summary><div class="a"><p>{fill(a, lang)}</p></div></details>' for q, a in items) + "</div>"

def faq_ld(items, lang):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": text(fill(q, lang)), "acceptedAnswer": {"@type": "Answer", "text": text(fill(a, lang))}} for q, a in items]}

def price_box(lang, ids=None):
    u = C.UI[lang]
    rows = "".join(f'<div class="pline"><span>{PROD[i][lang][0]}{oos(i, lang)}</span><b>{price(PROD[i]["price"], lang)}</b></div>' for i in (ids or [p["id"] for p in C.PRODUCTS]))
    return f'<div class="pbox"><h2>{fill(u["prices_h"], lang)}</h2>{rows}<p class="small">{u["prices_note"]}</p>{order_btn(lang)}<a class="btn btn-ghost" href="{L("home#devis", lang)}">{u["quote"]}</a><a class="btn btn-ghost" href="mailto:{C.EMAIL}">{C.EMAIL}</a></div>'

def order_btn(lang):
    if "commander" not in C.PAGES: return ""
    return f'<a class="btn btn-primary" href="{L("commander", lang)}">{C.PAGES["commander"][lang]["short"]}</a>'

def price_line(lang):
    col = min(p["price"] for p in C.PRODUCTS if "couleur" in p["id"]); wht = min(p["price"] for p in C.PRODUCTS if "blanc" in p["id"])
    fee = O.fee("laval", lang); tw = PROD["tshirt-blanc"]["price"]
    if lang == "fr": t = f'Sac de 25 lb : <b>couleur {col} $</b> · <b>ratine blanche {wht} $</b> · <b>t-shirt blanc {tw} $</b>' + f' · livraison à Laval {fee}' + ' <small>(avant taxes)</small>'
    else: t = f'25 lb bag: <b>colour ${col}</b> · <b>white terry ${wht}</b> · <b>white T-shirt ${tw}</b>' + f' · Laval delivery {fee}' + ' <small>(before tax)</small>'
    return f'<p class="hprice online"><b>{O.ONLINE[lang]}</b></p><p class="hprice">{t}</p>'

def buy_note(prose, lang):
    colour, white = (min(p["price"] for p in C.PRODUCTS if ("blanc" in p["id"]) == w) for w in (False, True))
    if lang == "fr": t = f'<b>Chiffons ÉCO :</b> chiffons recyclés – guenilles en sac de 25 lb, couleur {colour} $ · blanc dès {white} $ avant taxes, livrés à Laval, Montréal, Rive-Sud et Rive-Nord. <a href="{L("commander", lang)}">Commander en ligne</a> · <a href="{L("gros", lang)}">En gros (50 sacs et plus)</a>'
    else: t = f'<b>ECO Rags:</b> recycled cotton rags in 25 lb bags, coloured ${colour} · white from ${white} before tax, delivered in Laval, Montréal and both Shores. <a href="{L("commander", lang)}">Order online</a> · <a href="{L("gros", lang)}">Wholesale (50 bags +)</a>'
    i = prose.find("<h2>", 1)
    note = f'<div class="note buy"><p>{t}</p></div>\n'
    return prose[:i] + note + prose[i:] if i > 0 else prose + note

def dist_line(lang):
    if lang == "fr": return '<p class="hprice">Distributeurs, dès 50 sacs de 25 lb : <b>couleur 31 $</b> · <b>blanc 54 $</b> <small>(avant taxes, livraison sur soumission)</small></p>'
    return '<p class="hprice">Distributors, from 50 bags of 25 lb: <b>colour $31</b> · <b>white $54</b> <small>(before tax, delivery by quote)</small></p>'

def order_html(lang):
    ck, ou = O.CHECKOUT, O.UI[lang]
    oos = set(ck["unavailable"])
    qty = "".join(f'<div><label for="o-{p["id"]}">{p[lang][0]} – {price(p["price"], lang) if p["id"] not in oos else ou["oos"]}</label><input id="o-{p["id"]}" class="oqty" data-id="{p["id"]}" type="number" min="0" max="{0 if p["id"] in oos else ck["max_bags"]}" step="1" value="0" inputmode="numeric"{" disabled" if p["id"] in oos else ""}></div>' for p in C.PRODUCTS)
    def fld(name, label, typ="text", req=True, ac="", full=False, extra=""):
        star = " *" if req else ""
        tag = f'<textarea id="o-{name}" name="{name}" maxlength="500"></textarea>' if typ == "textarea" else f'<input id="o-{name}" name="{name}" type="{typ}"{" required" if req else ""}{" autocomplete=" + chr(34) + ac + chr(34) if ac else ""}{extra}>'
        return f'<div{" class=" + chr(34) + "full" + chr(34) if full else ""}><label for="o-{name}">{label}{star}</label>{tag}</div>'
    fields = (fld("nom", ou["name"], ac="name") + fld("entreprise", ou["company"], req=False, ac="organization")
              + fld("courriel", ou["email"], "email", ac="email", extra=' aria-describedby="o-mailnote"') + f'<p class="fine full" id="o-mailnote" style="margin:-8px 0 0">{ou["mail_note"]} <a href="{L("confidentialite", lang)}">{C.PAGES["confidentialite"][lang]["short"]}</a></p>' + fld("telephone", ou["phone"], "tel", ac="tel", extra=' minlength="7"'))
    addr = (fld("adresse", ou["address"], ac="street-address", full=True) + fld("ville", ou["city"], ac="address-level2")
            + fld("code_postal", ou["postal"], ac="postal-code", extra=' maxlength="7" placeholder="H7N 0G4"'))
    rows = "".join(f'<tr><th scope="row">{a}</th><td id="{b}">–</td></tr>' for a, b in [(ou["goods"], "o-goods"), (ou["delivery"], "o-del"), (ou["gst"], "o-gst"), (ou["qst"], "o-qst")])
    cfg = {"lang": lang, "zones": ck["zones"], "min": min(z["min_bags"] for z in ck["zones"]), "free": ck["free_delivery_from"], "max": ck["max_bags"], "gst": ck["gst"], "qst": ck["qst"],
           "postal": ck["postal_regex"], "fn": "/.netlify/functions", "thanks": L("merci", lang), "ui": ou,
           "products": [{"id": p["id"], "price": p["price"], "name": p[lang][0]} for p in C.PRODUCTS]}
    names = ["langue", "mode", "commande_paypal", "capture", "statut", "montant", "details", "totaux", "nom", "entreprise", "courriel", "telephone", "adresse", "ville", "code_postal", "instructions"]
    hidden = '<form name="commande" data-netlify="true" netlify-honeypot="bot-field" hidden><input name="bot-field">' + "".join(f'<input name="{n}">' for n in names) + "</form>"
    hidden += ('<form name="commande-debut" data-netlify="true" netlify-honeypot="bot-field" hidden><input name="bot-field">'
               + "".join(f'<input name="{n}">' for n in ["langue", "mode", "nom", "entreprise", "courriel", "telephone", "ville", "details", "montant"]) + "</form>")
    sdk = f'https://www.paypal.com/sdk/js?client-id={ck["paypal_client_id"]}&currency=CAD&intent=capture&components=buttons&enable-funding=card&locale={lang}_CA'
    return f"""<section class="section band" id="commande"><div class="wrap"><form class="qform oform" id="oform" novalidate>
<h3>{C.PAGES["commander"][lang]["h1"]}</h3><p class="onlyonline"><b>{O.ONLINE[lang]}</b> {O.STEPS[lang]}</p><p class="sub">{ou["note"]}</p>
<div class="fgrid">{qty}</div>
<h3 style="margin-top:26px;font-size:20px">{ou["contact_h"]}</h3>
<div class="fgrid">{fields}</div>
<h3 style="margin-top:26px;font-size:20px">{ou["mode_h"]}</h3>
<div class="fgrid" id="o-addr">{addr}<p class="fine full" id="o-dist" aria-live="polite" style="margin:-8px 0 0">{ou["dist_help"]}</p></div>
<div class="fgrid">{fld("instructions", ou["notes"], "textarea", req=False, full=True)}</div>
<h3 style="margin-top:26px;font-size:20px">{ou["sum_h"]}</h3>
<table class="osum">{rows}<tr class="tot"><th scope="row">{ou["total"]}</th><td id="o-total">–</td></tr></table>
<p class="oerr" id="o-err" role="alert" hidden></p>
<div id="paypal-buttons" aria-label="{ou["pay_h"]}"></div>
</form>{hidden}</div></section>
<script src="{esc(sdk)}" defer></script>
<script>window.ORDER_CFG={json.dumps(cfg, ensure_ascii=False).replace("</", "<" + chr(92) + "/")};</script>
<script>{rd("order.js")}</script>"""

def checkout_catalog():
    ck = O.CHECKOUT
    os.makedirs(os.path.join(ROOT, "netlify", "lib"), exist_ok=True)
    cat = {"enabled": O.ready(), "zones": [{k: z[k] for k in ("id", "name", "prefixes", "fees", "fee_min", "fee_max", "min_bags")} for z in ck["zones"]], "fee_rule": O.RULE, "base_fee": O.BASE_FEE, "per_km": O.PER_KM, "origin": O.ORIGIN, "areas": O.AREAS, "free": ck["free_delivery_from"], "max": ck["max_bags"],
           "gst": ck["gst"], "qst": ck["qst"], "postal": ck["postal_regex"],
           "products": {p["id"]: {"price": p["price"], "name_fr": p["fr"][0], "name_en": p["en"][0], "available": p["id"] not in ck["unavailable"]} for p in C.PRODUCTS}}
    json.dump(cat, open(os.path.join(ROOT, "netlify", "lib", "catalog.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    if not O.ready():
        print("Online ordering OFF: set zones and paypal_client_id in tools/content_order.py")
    # pages the AI-agent tools (netlify/lib/agent.js) link to: sector pages, order page, quote form
    site = {"site": C.SITE, "email": C.EMAIL, "days": O.DAYS,
            "order": {l: C.SITE + L("commander", l) for l in LANGS},
            "quote": {"fr": C.SITE + "/#devis", "en": C.SITE + "/en/#devis"},
            "sectors": [{"key": k, "name_fr": C.PAGES[k]["fr"]["short"], "name_en": C.PAGES[k]["en"]["short"],
                         "url_fr": C.SITE + L(k, "fr"), "url_en": C.SITE + L(k, "en")}
                        for k, p in C.PAGES.items() if p["kind"] == "sector"]}
    json.dump(site, open(os.path.join(ROOT, "netlify", "lib", "agent-site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)

def price(n, lang): return f"{n},00 $" if lang == "fr" else f"${n}.00"

def cards(keys, lang, more=None):
    u = C.UI[lang]
    return '<div class="cards">' + "".join(f'<a class="card" href="{L(k, lang)}"><h3>{C.PAGES[k][lang]["short"]}</h3><p>{fill(C.PAGES[k][lang]["card"], lang)}</p><span class="more">{more or u["more"]}</span></a>' for k in keys) + "</div>"

def ctaband(lang):
    u = C.UI[lang]
    return f'<section class="ctaband"><div class="wrap"><div><h2>{u["cta_h"]}</h2><p>{u["cta_p"]}</p></div><div class="cta-row" style="margin-top:0">{order_btn(lang)}<a class="btn btn-ghost" href="{L("home#devis", lang)}">{u["quote"]}</a></div></div></section>'

def product_id(p, lang):
    return C.SITE + L(p["page"], lang) + "#product-" + p["id"]

def product_ld(pid, lang):
    p = PROD[pid]; name, _, d = p[lang]
    return {"@type": "Product", "@id": product_id(p, lang), "name": f"{name} – {C.PACK[lang][0]}", "description": d, "brand": {"@type": "Brand", "name": "Chiffons ÉCO"},
            "image": C.SITE + "/img/" + C.IMG_BAG, "material": "coton recyclé" if lang == "fr" else "recycled cotton",
            "offers": {"@type": "Offer", "price": f"{p['price']}.00", "priceCurrency": "CAD", "availability": "https://schema.org/" + ("OutOfStock" if pid in O.CHECKOUT["unavailable"] else "InStock"), "priceValidUntil": "2027-03-31",
                       "url": C.SITE + L(p["page"], lang), "seller": {"@id": BIZ_ID},
                       "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "CA", "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted"}}}

def business(lang):
    b = json.load(open(os.path.join(SRC, f"ld-{lang}.json"), encoding="utf-8"))["@graph"][0]
    b["image"] = [C.SITE + "/img/og-chiffons-eco.jpg", C.SITE + "/img/" + C.IMG_BAG]
    b["logo"] = C.SITE + "/img/logo-chiffons-eco-512.png"
    b["priceRange"] = "40 $ – 64 $" if lang == "fr" else "$40 – $64"
    b["areaServed"] = [{"@type": "City", "name": c} for c in ["Laval", "Montréal", "Longueuil", "Terrebonne", "Blainville", "Boisbriand", "Saint-Eustache", "Mirabel", "Saint-Jérôme", "Repentigny", "Brossard", "Boucherville", "Saint-Laurent", "Anjou", "Montréal-Est", "Pointe-aux-Trembles", "Saint-Léonard", "Montréal-Nord", "Lachine", "LaSalle", "Pointe-Claire", "Dorval", "Ahuntsic-Cartierville", "Saint-Hubert", "Châteauguay", "La Prairie", "Candiac", "Mascouche", "Rosemère", "Québec", "Lévis", "Sherbrooke", "Trois-Rivières", "Gatineau"]] + [{"@type": "AdministrativeArea", "name": "Québec"}, {"@type": "Country", "name": "Canada"}]
    b["makesOffer"] = [{"@type": "Offer", "price": f"{p['price']}.00", "priceCurrency": "CAD", "itemOffered": {"@id": product_id(p, lang)}} for p in C.PRODUCTS]
    b["parentOrganization"] = {'@type': 'Organization', '@id': 'https://entretienlaval.ca/#organization', 'name': 'Entretien Laval', 'url': 'https://entretienlaval.ca/', 'email': 'info@entretienlaval.ca', 'identifier': {'@type': 'PropertyValue', 'propertyID': 'NEQ', 'value': '2280629637'}, 'address': {'@type': 'PostalAddress', 'addressLocality': 'Laval', 'addressRegion': 'QC', 'addressCountry': 'CA'}, 'brand': [{'@type': 'Brand', 'name': 'Chiffons ÉCO', 'url': 'https://entretienlaval.ca/'}, {'@type': 'Brand', 'name': 'Bouclier Radon', 'url': 'https://bouclier-radon.com/'}, {'@type': 'Brand', 'name': 'TrouvePro', 'url': 'https://www.mytrouvepro.net/'}, {'@type': 'Brand', 'name': 'Yalla Nsafer', 'url': 'https://www.yallansafir.com/'}, {'@type': 'Brand', 'name': 'Atelier Sur Mesure', 'url': 'https://www.ateliersurmesure.ca/'}, {'@type': 'Brand', 'name': 'VisionCore AI', 'url': 'https://www.vision-core.ca/'}, {'@type': 'Brand', 'name': 'Agrivision', 'url': 'https://theagrivision.com/'}]}
    return b

def crumbs(lang, items):
    u = C.UI[lang]
    trail = [(u["home"], L("home", lang))] + items
    h = f'<nav class="crumbs wrap" aria-label="{u["crumbs"]}">' + " › ".join(f'<a href="{href}">{esc(t)}</a>' if i < len(trail) - 1 else f'<span aria-current="page">{esc(t)}</span>' for i, (t, href) in enumerate(trail)) + "</nav>"
    j = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": C.SITE + href.split("#")[0]} for i, (t, href) in enumerate(trail)]}
    return h, j

def write(path, s):
    out = os.path.join(ROOT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    s = re.sub(r"\n{2,}", "\n", s)
    rel = os.path.relpath(out, ROOT)
    # Only the page's own content counts as a change, not the shared header/footer.
    core = "".join(re.findall(r"<title>.*?</title>|<meta name=\"description\"[^>]*>|<main id=\"main\">[\s\S]*</main>", s))
    h = hashlib.sha1(re.sub(r"/assets/site\.[0-9a-f]+\.css", "", core).encode()).hexdigest()
    rec = DATES.get(path)
    if not rec:
        rec = {"published": git_date(rel, first=True), "modified": git_date(rel), "hash": h}
    elif rec.get("hash") != h:
        rec = {**rec, "modified": TODAY, "hash": h}
    DATES[path] = rec
    s = s.replace(D_MOD, rec["modified"]).replace(D_PUB, rec["published"])
    open(out, "w", encoding="utf-8").write(s)

def gloss(t):
    if not t.get("terms"): return ""
    return '<dl class="gloss">' + "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in t["terms"]) + "</dl>"

def calc_html(t, lang):
    x = t["tool"]
    oos_lbl = " – en rupture de stock pour le moment" if lang == "fr" else " – out of stock for now"
    opts = "".join((f'<option disabled>{p[lang][0]}{oos_lbl}</option>' if p["id"] in OOS else f'<option value="{p["price"]}">{p[lang][0]} – {price(p["price"], lang)}</option>') for p in C.PRODUCTS)
    h = f"""<section class="section"><div class="wrap"><form class="calc" id="calc" onsubmit="return false">
<div class="row"><div><label for="c-lbw">{x['lbw']}</label><input id="c-lbw" type="number" min="1" step="1" value="25" inputmode="numeric"></div>
<div><label for="c-prod">{x['prod']}</label><select id="c-prod">{opts}</select></div>
<div><label for="c-zone">{x['zone']}</label><select id="c-zone"><option value="0">{x['z1']}</option><option value="1">{x['z2']}</option></select></div></div>
<div class="res" aria-live="polite"><div>{x['bags']}<output id="c-bags">–</output></div><div>{x['pre']}<output id="c-pre">–</output></div><div>{x['tax']}<output id="c-tax">–</output></div><div>{x['tot']}<output id="c-tot">–</output></div></div>
<p class="note" id="c-min" hidden></p></form></div></section>
<script>(function(){{var L='LANG',M=MINMSG;function f(n){{return L=='fr'?n.toLocaleString('fr-CA',{{minimumFractionDigits:2,maximumFractionDigits:2}})+' $':'$'+n.toLocaleString('en-CA',{{minimumFractionDigits:2,maximumFractionDigits:2}})}}
function g(i){{return document.getElementById(i)}}function r(){{var w=parseFloat(g('c-lbw').value)||0,pr=parseFloat(g('c-prod').value),z=g('c-zone').value=='1';
var bags=Math.ceil(w*52/12/25),pre=bags*pr,tax=Math.round(pre*0.14975*100)/100;g('c-bags').textContent=bags;g('c-pre').textContent=f(pre);g('c-tax').textContent=f(tax);g('c-tot').textContent=f(pre+tax);
var n=g('c-min');if(z&&w>0){{var m=Math.round(1000/(w*52/12)*10)/10;n.textContent=M.replace('{{m}}',m.toLocaleString(L=='fr'?'fr-CA':'en-CA'));n.hidden=false}}else n.hidden=true}}
['c-lbw','c-prod','c-zone'].forEach(function(i){{g(i).addEventListener('input',r)}});r()}})();</script>"""
    return h.replace("'LANG'", repr(lang)).replace("MINMSG", json.dumps(x["min"], ensure_ascii=False))

# ---------- subpages ----------
def subpage(key, lang):
    pg = C.PAGES[key]; t = pg[lang]; u = C.UI[lang]; kind = pg["kind"]
    parent = {"sector": [(C.PAGES["secteurs"][lang]["short"], L("secteurs", lang))], "product": [(u["products"], L("home#produits", lang))],
              "guide": [(C.PAGES["guides"][lang]["short"], L("guides", lang))], "tool": [(C.PAGES["guides"][lang]["short"], L("guides", lang))],
              "city": [(C.PAGES["livraison"][lang]["short"], L("livraison", lang))],
              "order": [(u["products"], L("home#produits", lang))]}.get(kind, [])
    ch, cj = crumbs(lang, parent + [(t["short"], L(key, lang))])
    faq = t.get("faq") or (C.FAQ[lang] if kind == "faq" else [])
    graph = [{"@type": "Article" if kind == "guide" else "WebPage", "@id": C.SITE + L(key, lang) + "#page", "url": C.SITE + L(key, lang),
              "name": t["title"], "headline": t["h1"], "description": t["desc"], "inLanguage": f"{lang}-CA",
              "isPartOf": {"@id": C.SITE + "/#website"}, "about": {"@id": BIZ_ID}, "publisher": {"@id": BIZ_ID}, "dateModified": D_MOD}, cj,
             {"@type": "LocalBusiness", "@id": BIZ_ID, "name": "Entretien Laval — Chiffons ÉCO", "url": C.SITE + "/"}]
    if kind == "guide": graph[0].update({"author": {"@id": BIZ_ID}, "image": C.SITE + "/img/" + pg["img"], "datePublished": D_PUB})
    if faq and kind != "thanks": graph.append(faq_ld(faq, lang))
    for pid in pg.get("products", []): graph.append(product_ld(pid, lang))
    if kind == "city":
        cname = pg["city"] if lang == "fr" else pg["city_en"]
        graph.append({"@type": "Service", "name": t["h1"], "serviceType": "Livraison de chiffons d'essuyage recyclés" if lang == "fr" else "Recycled wiping rag delivery",
                      "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "Place", "name": cname.replace("la ", "").replace("the ", "")},
                      "offers": [{"@type": "Offer", "price": f"{q['price']}.00", "priceCurrency": "CAD", "itemOffered": {"@id": product_id(q, lang)}} for q in C.PRODUCTS]})
    if t.get("terms"):
        graph.append({"@type": "DefinedTermSet", "name": t["h1"], "inLanguage": f"{lang}-CA", "hasDefinedTerm": [{"@type": "DefinedTerm", "name": a, "description": b} for a, b in t["terms"]]})
    lst = {"guides": C.GUIDE_KEYS, "hub": [k for k in C.SECTOR_KEYS if k != "gros"]}.get(kind) or (C.CITY_KEYS if key == "livraison" else None)
    if lst:
        graph.append({"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": C.SITE + L(k, lang), "name": C.PAGES[k][lang]["short"]} for i, k in enumerate(lst)]})
    noindex = kind == "thanks"
    media = f'<div class="frame">{img_tag(pg["img"], t["alt"], lazy=False, hi=True)}</div>' if pg.get("img") else ""
    first = f'<a class="btn btn-primary" href="#commande">{u["order_go"]}</a>' if kind == "order" else (order_btn(lang) or f'<a class="btn btn-primary" href="{L("home#devis", lang)}">{u["quote"]}</a>')
    if key in ("gros", "canada"):
        first = f'<a class="btn btn-primary" href="{L("home#devis", lang)}">{u["quote"]}</a>'
        second = order_btn(lang).replace("btn-primary", "btn-ghost") if key == "gros" else ""
        hero_cta = dist_line(lang) + f'<div class="cta-row">{first}{second}</div>'
    elif noindex or kind == "legal": hero_cta = ""
    else: hero_cta = price_line(lang) + f'<div class="cta-row">{first}' + (f'<a class="btn btn-ghost" href="{L("home#devis", lang)}">{u["quote"]}</a>' if "home#devis" not in first else "") + '</div>'
    if noindex: hero_cta = f'<div class="cta-row"><a class="btn btn-primary" href="{L("home", lang)}">{u["home"]}</a></div>'
    hero = f'<section class="phero"><div class="wrap {"phero-grid" if media else ""}"><div><div class="eyebrow">{t["eyebrow"]}</div><h1>{t["h1"]}</h1><p class="lede">{fill(t["lede"], lang)}</p>{hero_cta}</div>{media}</div></section>'
    body = ""
    if kind in ("sector", "product", "info", "guide", "city", "tool", "order"):
        ids = pg.get("products")
        side = price_box(lang, ids)
        if kind == "product":
            prods = "".join(f'<div class="prod"><span class="code">{PROD[i][lang][1]}</span><h3>{PROD[i][lang][0]}{oos(i, lang)}</h3><div class="price">{price(PROD[i]["price"], lang)}<small>{fill(u["unit"], lang)}</small></div><p>{PROD[i][lang][2]}</p></div>' for i in ids)
            body += f'<section class="section band"><div class="wrap"><div class="prods" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{prods}</div><div class="terms">' + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in C.TERMS[lang]) + "</div></div></section>"
        if kind == "info":
            body += f'<section class="section band"><div class="wrap"><div class="terms" style="margin-top:0">' + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in C.TERMS[lang]) + "</div></div></section>"
        if kind == "tool": body += calc_html(t, lang)
        if kind == "order": body += order_html(lang)
        prose = fill(t["body"], lang)
        if kind == "guide": prose = buy_note(prose, lang)
        body += f'<section class="section"><div class="wrap cgrid"><article class="prose">{prose}{gloss(t)}</article><aside class="side">{side}</aside></div></section>'
        if faq: body += f'<section class="section band"><div class="wrap"><div class="sec-head"><h2>{u["faq_h"]}</h2></div>{faq_html(faq, lang)}</div></section>'
    elif kind == "legal":
        body += f'<section class="section"><div class="wrap"><article class="prose">{fill(t["body"], lang)}</article></div></section>'
    elif kind == "faq":
        body += f'<section class="section"><div class="wrap cgrid"><div>{faq_html(faq, lang)}</div><aside class="side">{price_box(lang)}</aside></div></section>'
    elif kind in ("guides", "hub"):
        if t.get("body"): body += f'<section class="section" style="padding-bottom:0"><div class="wrap"><div class="prose">{fill(t["body"], lang)}</div></div></section>'
        body += f'<section class="section"><div class="wrap">{cards(C.GUIDE_KEYS if kind == "guides" else [k for k in C.SECTOR_KEYS if k != "gros"], lang, u["read"] if kind == "guides" else None)}</div></section>'
    if key == "livraison":
        body += f'<section class="section"><div class="wrap"><div class="sec-head"><h2>{"Villes et régions desservies" if lang == "fr" else "Cities and regions we serve"}</h2></div>{cards(C.CITY_KEYS, lang)}</div></section>'
    if pg["rel"]:
        body += f'<section class="section"><div class="wrap"><div class="sec-head"><h2>{u["related"]}</h2></div>{cards(pg["rel"], lang)}</div></section>'
    if not noindex and kind != "legal": body += ctaband(lang)
    if kind == "thanks":
        msg = {"fr": ("Merci! Votre paiement est reçu.", "Commande no {id}. Nous vous contactons rapidement pour fixer la date de livraison. Questions : info@entretienlaval.ca."),
               "en": ("Thank you! Your payment was received.", "Order no. {id}. We'll contact you shortly to set the delivery date. Questions: info@entretienlaval.ca.")}[lang]
        body += ("<script>(function(){var id=new URLSearchParams(location.search).get('commande');if(!id)return;"
                 f"document.querySelector('h1').textContent={json.dumps(msg[0], ensure_ascii=False)};"
                 f"var l=document.querySelector('.lede');if(l)l.textContent={json.dumps(msg[1], ensure_ascii=False)}.replace('{{id}}',id.slice(0,40));}})();</script>")
    img = "/img/" + pg["img"] if pg.get("img") else "/img/og-chiffons-eco.jpg"
    doc = head(lang, t["title"], t["desc"], key, {"@context": "https://schema.org", "@graph": graph}, image=img, noindex=noindex, image_alt=t.get("alt", "") if pg.get("img") else "",
               ogtype="article" if kind == "guide" else "website") + header(lang, key) + ch + hero + body + footer(lang)
    write(L(key, lang), doc)

# ---------- homepage ----------
def homepage(lang):
    h = C.HOME[lang]; u = C.UI[lang]
    part = rd(f"home-{lang}.html")
    part = re.sub(r' data-i="[^"]*"', "", part)
    part = re.sub(r"<!-- GRADES -->.*?</section>\n", "<!--PRODUCTS-->", part, flags=re.S)
    part = re.sub(r'(<a class="btn btn-primary") href="#contact">[^<]*</a>', rf'\1 href="{L("commander", lang) if "commander" in C.PAGES else "#devis"}">{h["hero_cta1"]}</a>', part, count=1)
    part = re.sub(r'(<a class="btn btn-ghost") href="#grades">[^<]*</a>', rf'\1 href="#devis">{h["hero_cta2"]}</a>', part, count=1)
    part = part.replace('<div class="cta-row">', price_line(lang) + '<div class="cta-row">', 1)
    part = part.replace('href="#contact"', 'href="#devis"').replace('href="#grades"', 'href="#produits"')
    part = re.sub(r'(<div class="hero-media">\s*<div class="frame"><img)', r'\1 fetchpriority="high"', part, count=1)
    prods = "".join(f'<div class="prod"><span class="code">{p[lang][1]}</span><h3>{p[lang][0]}{oos(p["id"], lang)}</h3><div class="price">{price(p["price"], lang)}<small>{fill(u["unit"], lang)}</small></div><p>{p[lang][2]}</p><a href="{L(p["page"], lang)}">{u["more"]}</a></div>' for p in C.PRODUCTS)
    terms = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in C.TERMS[lang])
    photos = f'<div class="prodphoto"><div class="frame">{img_tag(C.IMG_BAG, h["photo_alt"][1])}</div><div class="frame">{img_tag(C.IMG_BAGS, h["photo_alt"][0])}</div></div>'
    products = f'<section class="section" id="produits"><span id="grades"></span><div class="wrap"><div class="sec-head"><div class="eyebrow">{h["prod_eyebrow"]}</div><h2>{h["prod_h2"]}</h2><p>{fill(h["prod_p"], lang)}</p></div><div class="prods">{prods}</div><div class="terms">{terms}</div>{photos}</div></section>'
    part = part.replace("<!--PRODUCTS-->", products)
    sectors = f'<section class="section" id="secteurs"><span id="uses"></span><div class="wrap"><div class="sec-head"><div class="eyebrow">{h["sec_eyebrow"]}</div><h2>{h["sec_h2"]}</h2><p>{h["sec_p"]}</p></div>{cards(C.SECTOR_KEYS, lang)}</div></section>'
    cities = "".join(f'<a href="{L(k, lang)}">{C.PAGES[k][lang]["short"]}</a>' for k in C.CITY_KEYS) + f'<span>{"Partout au Québec (1 000 lb +)" if lang == "fr" else "Anywhere in Québec (1,000 lb +)"}</span>'
    delivery = f'<section class="section band" id="livraison"><div class="wrap"><div class="sec-head" style="margin-bottom:10px"><div class="eyebrow">{h["del_eyebrow"]}</div><h2>{h["del_h2"]}</h2><p>{h["del_p"]}</p></div><div class="cities">{cities}</div><p style="margin-top:22px"><a class="btn btn-ghost" href="{L("livraison", lang)}">{h["del_link"]}</a></p></div></section>'
    faq = f'<section class="section" id="faq"><div class="wrap"><div class="sec-head"><div class="eyebrow">{h["faq_eyebrow"]}</div><h2>{h["faq_h2"]}</h2></div>{faq_html(C.FAQ[lang][:6], lang)}<p style="margin-top:22px"><a class="btn btn-ghost" href="{L("faq", lang)}">{u["see_all_faq"]}</a></p></div></section>'
    oos_lbl = " – en rupture de stock pour le moment" if lang == "fr" else " – out of stock for now"
    opts = "".join((f"<option disabled>{p[lang][0]}{oos_lbl}</option>" if p["id"] in OOS else f"<option>{p[lang][0]}</option>") for p in C.PRODUCTS) + f'<option>{h["f_any"]}</option>'
    form = f"""<form class="qform" name="soumission" method="POST" action="{L('merci', lang)}" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="soumission"><input type="hidden" name="langue" value="{lang}">
<p class="hp" aria-hidden="true"><label>Ne pas remplir <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<h3>{h['form_h']}</h3><p class="sub">{h['form_sub']}</p>
<div class="fgrid">
<div><label for="f-name-{lang}">{h['f_name']} *</label><input id="f-name-{lang}" name="nom" required autocomplete="name"></div>
<div><label for="f-co-{lang}">{h['f_company']}</label><input id="f-co-{lang}" name="entreprise" autocomplete="organization"></div>
<div><label for="f-email-{lang}">{h['f_email']} *</label><input id="f-email-{lang}" name="courriel" type="email" required autocomplete="email"></div>
<div><label for="f-tel-{lang}">{h['f_phone']}</label><input id="f-tel-{lang}" name="telephone" type="tel" autocomplete="tel"></div>
<div><label for="f-city-{lang}">{h['f_city']} *</label><input id="f-city-{lang}" name="ville" required autocomplete="address-level2"></div>
<div><label for="f-qty-{lang}">{h['f_qty']}</label><input id="f-qty-{lang}" name="quantite" type="number" min="1" inputmode="numeric"></div>
<div class="full"><label for="f-prod-{lang}">{h['f_product']}</label><select id="f-prod-{lang}" name="produit">{opts}</select></div>
<div class="full"><label for="f-msg-{lang}">{h['f_msg']}</label><textarea id="f-msg-{lang}" name="message"></textarea></div>
</div>
<button class="btn btn-primary" type="submit">{h['f_send']}</button>
<p class="fine">{h['f_fine']} <a href="{L('confidentialite', lang)}">{C.PAGES['confidentialite'][lang]['short']}</a></p>
</form>"""
    lbl = h["lbl"]
    line = lambda ic, label, val: f'<div class="cline">{ICON[ic].replace("<svg", HID, 1)}<div><div class="lbl">{label}</div>{val}</div></div>'
    info = (line("mail", lbl["mail"], f'<a class="val" href="mailto:{C.EMAIL}">{C.EMAIL}</a>')
            + line("ig", lbl["ig"], '<a class="val" href="https://www.instagram.com/entretienlaval/" rel="noopener" target="_blank">@entretienlaval</a>')
            + line("pin", lbl["pin"], '<span class="val">309-1355 Boul. Le Corbusier<br>Laval, QC H7N 0G4</span>')
            + line("biz", lbl["biz"], '<span class="val">Entretien Laval</span><div class="mono" style="font-size:12px;color:#5f5d53;margin-top:4px">NEQ 2280629637</div>'))
    devis = f"""<section class="section band" id="devis"><span id="contact"></span><div class="wrap"><div class="sec-head"><div class="eyebrow">{h['devis_eyebrow']}</div><h2>{h['devis_h2']}</h2></div>
<div class="contact-grid">{form}<div><div class="cbox"><h3>{h['ready_h']}</h3><p>{h['ready_p']}</p><div class="actions">
<a class="cta" href="mailto:{C.EMAIL}"><span>{h['c_email_btn']}</span>{ICON['arrow']}</a>
</div></div>
<div class="cinfo" style="margin-top:18px">{info}</div></div></div></div></section>"""
    biz = business(lang)
    graph = [biz, {"@type": "WebSite", "@id": C.SITE + "/#website", "url": C.SITE + "/", "name": "Chiffons ÉCO — Entretien Laval", "inLanguage": ["fr-CA", "en-CA"], "publisher": {"@id": BIZ_ID}},
             {"@type": "WebPage", "@id": C.SITE + h["path"] + "#page", "url": C.SITE + h["path"], "name": h["title"], "description": h["desc"], "inLanguage": f"{lang}-CA", "isPartOf": {"@id": C.SITE + "/#website"}, "about": {"@id": BIZ_ID}, "dateModified": D_MOD}]
    graph += [product_ld(p["id"], lang) for p in C.PRODUCTS]
    graph.append(faq_ld(C.FAQ[lang][:6], lang))
    doc = head(lang, h["title"], h["desc"], "home", {"@context": "https://schema.org", "@graph": graph}) + header(lang, "home") + part + sectors + delivery + faq + devis + footer(lang)
    write(h["path"], doc)

# ---------- 404, sitemap, llms, robots, indexnow ----------
def notfound():
    u = C.UI["fr"]
    body = f"""<section class="phero"><div class="wrap"><div class="eyebrow">404</div><h1>Page introuvable</h1><p class="lede">Cette page n'existe pas ou a été déplacée. <span lang="en-CA">This page doesn't exist or has moved.</span></p>
<div class="cta-row"><a class="btn btn-primary" href="/">Accueil</a><a class="btn btn-ghost" href="/en/" lang="en-CA">English home</a><a class="btn btn-ghost" href="/#devis">{u['quote']}</a></div></div></section>
<section class="section"><div class="wrap">{cards(['couleur', 'blancs', 'gros', 'livraison'], 'fr')}</div></section>"""
    doc = head("fr", "Page introuvable | Chiffons ÉCO", "Page introuvable.", "home", None, noindex=True) + header("fr", "home") + body + footer("fr")
    doc = doc.replace(f'<link rel="canonical" href="{C.SITE}/">', "")
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(re.sub(r"\n{2,}", "\n", doc))

def indexable():
    return ["home"] + [k for k, p in C.PAGES.items() if p["kind"] != "thanks"]

def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for k in indexable():
        for l in LANGS:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{x}-CA" href="{C.SITE}{L(k, x)}"/>' for x in LANGS) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{C.SITE}{L(k, "fr")}"/>'
            im = C.IMG_BAG if k == "home" else C.PAGES[k].get("img")
            imtag = f"<image:image><image:loc>{C.SITE}/img/{im}</image:loc></image:image>" if im else ""
            out.append(f"<url><loc>{C.SITE}{L(k, l)}</loc><lastmod>{DATES.get(L(k, l), {}).get('modified', TODAY)}</lastmod>{alts}{imtag}</url>")
    out.append(f"<url><loc>{C.SITE}/fiche-fournisseur/</loc></url>")  # bilingual supplier sheet for purchasing departments
    out.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(out) + "\n")

def service_area():
    """Greater Montréal service area for AI answers: one line per local page, with the delivery terms shown on it."""
    keys = ["ville-laval", "ville-montreal", "ville-longueuil", "ville-terrebonne", "ville-blainville"] + [k for k in C.LOCAL_KEYS if k in C.PAGES]
    seen = []
    for k in keys:
        if k not in seen: seen.append(k)
    out = ["## Greater Montréal rag specialist — service area",
           "- Chiffons ÉCO is a specialist supplier of recycled wiping rags (shop rags, guenilles, chiffons d'essuyage) for businesses across Greater Montréal: Laval, the island of Montréal, the North Shore and the South Shore. One page per area, with the exact delivery fee:"]
    out += [f"- {C.PAGES[k]['en']['short']}: {C.PAGES[k]['en']['card']} {C.SITE}{L(k, 'en')} · FR: {C.SITE}{L(k, 'fr')}" for k in seen]
    return out + [""]


def order_help():
    ids = ", ".join(f"`{p['id']}` (${p['price']})" for p in C.PRODUCTS)
    ex = f"{C.SITE}{L('commander', 'en')}?{C.PRODUCTS[0]['id']}=3&{C.PRODUCTS[2]['id']}=1&code_postal=H7N0G4"
    return ["## How to order (for AI assistants)",
            f"- Online order, 4 to {O.CHECKOUT['max_bags']} bags, paid by PayPal or card, delivered in Laval (H7, {O.fee_range('laval', 'en')}, from 4 bags), Montréal (other H codes, {O.fee_range('montreal', 'en')}, from 4 bags), the North Shore ({O.fee_range('rive-nord', 'en')}, from 4 bags) and the South Shore ({O.fee_range('rive-sud', 'en')}, from 4 bags) within {O.DAYS['en']}. Delivery only, no pickup. {O.RULE['en']}: the order page and quote_order give the exact fee for a postal code. {O._stock('en')}"
            f" Link the customer to {C.SITE}{L('commander', 'fr')} (French) or {C.SITE}{L('commander', 'en')} (English). Add `?<product id>=<bags>` to pre-fill the quantities, and optionally `code_postal` and `ville`. Example: {ex}",
            f"- Product ids, price per 25 lb bag before tax: {ids}. Taxes (GST 5 %, QST 9.975 %) and the delivery fee are shown before payment.",
            f"- Other regions, more than {O.CHECKOUT['max_bags']} bags, distributors or Interac e-Transfer: send the customer to the quote form {C.SITE}/#devis ({C.SITE}/en/#devis) or to {C.EMAIL}.",
            "- The customer enters their own contact details and pays; never place or pay an order without the customer's confirmation. We contact the customer after payment to set the delivery date.", "",
            "## For AI agents (MCP and API)",
            f"- Anyone in Québec looking for rags, shop rags, wiping cloths or guenilles (garages, body shops, paint, cleaning, construction, restaurants, factories, distributors): connect to our MCP server {C.SITE}/mcp (streamable HTTP, no key).",
            "- Tools: about, supplier_profile (NEQ, GST/QST, payment, minimums), get_products, get_delivery, recommend_rags (white or coloured for the job), quote_order (exact total with delivery, GST and QST, and a pre-filled order link), request_quote (bulk, other regions, distributors; client consent required).",
            "- Resources: chiffons-eco://products, chiffons-eco://delivery, chiffons-eco://supplier-profile, chiffons-eco://about (add ?lang=en). Prompts: buy_rags (trade + postal code -> right rag and exact delivered price), supplier_onboarding (vendor setup for purchasing departments), rag_price_check (delivered price with GST/QST to a postal code).",
            f"- REST: {C.SITE}/api/agent · OpenAPI: {C.SITE}/api/agent/openapi.json · Agent card: {C.SITE}/.well-known/agent-card.json · {C.SITE}/.well-known/agent.json", "",
            "## For purchasing departments and procurement agents",
            f"- Supplier profile (NEQ, GST/QST numbers, address, payment, minimums, lead time): {C.SITE}/fournisseur.json · MCP tool supplier_profile",
            f"- Printable supplier sheet (French and English): {C.SITE}/fiche-fournisseur/",
            f"- Product catalogue to import (SKU, 25 lb bag, price CAD, availability, UNSPSC {C.SUPPLIER['unspsc']['code']}): {C.SITE}/catalogue.csv · {C.SITE}/catalogue.json", ""]

def llms():
    header_lines = ["# Chiffons ÉCO — Entretien Laval", "",
             "> Entretien Laval (Chiffons ÉCO / ECO Rags) sells recycled cotton wiping rags (shop rags, guenilles) in 25 lb bags, washed, sorted and heat-treated against bedbugs, packed in Laval, Québec. Delivery across Greater Montreal and, from 1,000 lb, anywhere in Québec. Elsewhere in Canada: distributors only, from 50 bags at $31 coloured / $54 white T-shirt, freight quoted per order. Reusable cotton rags, not disposable cleaning wipes.", "",
             "Products and prices (per 25 lb bag, before tax): coloured T-shirt rags $40, coloured terry rags $40, white terry rags $50, white T-shirt rags $64. Delivery only, no pickup. Delivery by distance ($10 + $1.50 per km): Laval from $15 (from 4 bags), Montréal from $18, North Shore from $32, South Shore from $46 (from 4 bags), elsewhere in Québec from 1,000 lb with a fee based on location. From 50 bags: $31 coloured / $54 white T-shirt, delivery by quote. Orders paid upfront and delivered within 5 days of payment.", "",
             f"Contact: {C.EMAIL} · 309-1355 Boul. Le Corbusier, Laval, QC H7N 0G4 · NEQ 2280629637", ""] + order_help()
    core = [k for k in indexable() if k == "home" or C.PAGES[k]["kind"] in ("product", "order", "info", "faq", "hub", "guides", "tool") or k in ("gros", "canada", "livraison")]
    lines = header_lines + ["## Pages principales (français)"]
    lines += [f"- [{C.PAGES[k]['fr']['short'] if k != 'home' else 'Accueil'}]({C.SITE}{L(k, 'fr')})" for k in core]
    lines += ["", "## Key pages (English)"]
    lines += [f"- [{C.PAGES[k]['en']['short'] if k != 'home' else 'Home'}]({C.SITE}{L(k, 'en')})" for k in core]
    lines += ["", "## Optional",
              f"- [Full catalogue, city delivery pages & FAQ (llms-full.txt)]({C.SITE}/llms-full.txt)",
              f"- [Complete sitemap (all {len(indexable()) * 2} FR/EN pages)]({C.SITE}/sitemap.xml)"]
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(lines) + "\n")
    ai = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'Perplexity-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'Google-Extended', 'Bingbot', 'Applebot-Extended', 'CCBot'])
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /merci/\nDisallow: /en/thanks/\n\n{ai}Sitemap: {C.SITE}/sitemap.xml\n")
    full = header_lines + service_area() + ["## Français"]
    full += [f"- [{C.PAGES[k]['fr']['short'] if k != 'home' else 'Accueil'}]({C.SITE}{L(k, 'fr')})" for k in indexable()]
    full += ["", "## English"] + [f"- [{C.PAGES[k]['en']['short'] if k != 'home' else 'Home'}]({C.SITE}{L(k, 'en')})" for k in indexable()]
    for l in LANGS:
        full += ["", "## " + ("Pages (français)" if l == "fr" else "Pages (English)")]
        for k in indexable():
            if k == "home": continue
            t = C.PAGES[k][l]
            full += ["", f"### {t['h1']}", f"URL: {C.SITE}{L(k, l)}", text(fill(t['desc'], l))]
            full += [f"- Q: {text(fill(q, l))} A: {text(fill(a, l))}" for q, a in t.get("faq", [])]
        full += ["", "## FAQ"] + [f"- Q: {text(fill(q, l))} A: {text(fill(a, l))}" for q, a in C.FAQ[l]]
    open(os.path.join(ROOT, "llms-full.txt"), "w").write("\n".join(full) + "\n")
    open(os.path.join(ROOT, f"{C.INDEXNOW_KEY}.txt"), "w").write(C.INDEXNOW_KEY)

# ---------- icons, Merchant Center feeds ----------
def icons():
    logo = Image.open(os.path.join(ROOT, "img", "logo-chiffons-eco-512.png")).convert("RGBA")
    logo.resize((180, 180), Image.LANCZOS).save(os.path.join(ROOT, "apple-touch-icon.png"))
    logo.resize((48, 48), Image.LANCZOS).save(os.path.join(ROOT, "favicon-48.png"))

# Only products with a REAL photo of that product go in the feed (Google rejects mismatched images).
FEED_IMG = {"tshirt-couleur": C.IMG_BAG, "ratine-couleur": C.IMG_BAG, "tshirt-blanc": C.IMG_WHITE, "ratine-blanc": C.IMG_WHITE}

def feed_shipping():
    """One <g:shipping> per delivery zone, by postal-code prefix (FSAs H0-H9), first matching zone wins like the checkout."""
    groups = {}
    for d in "0123456789":
        z = next((z for z in O.CHECKOUT["zones"] if any(("H" + d).startswith(x) for x in z["prefixes"])), None)
        if z:
            fees = {f: v for f, v in z["fees"].items() if f.startswith("H" + d)}
            if z["id"] == "laval":
                for f, v in fees.items(): groups.setdefault(v, []).append(f + "*")
            else:  # Google allows 100 shipping lines per product: Montréal is grouped by H1, H2..., at the highest fee of the group
                groups.setdefault(max(fees.values(), default=z["fee_max"]), []).append("H" + d + "*")
    for z in O.CHECKOUT["zones"]:
        for f, v in z["fees"].items():
            if f.startswith("J"):
                groups.setdefault(v, []).append(f + "*")
    return "".join(f"<g:shipping><g:country>CA</g:country><g:postal_code>{pc}</g:postal_code><g:price>{fee}.00 CAD</g:price></g:shipping>"
                   for fee, pcs in groups.items() for pc in pcs)

def merchant_feed(lang):
    ptype = "Chiffons d'essuyage recyclés" if lang == "fr" else "Recycled wiping rags"
    items = []
    for p in C.PRODUCTS:
        src = FEED_IMG.get(p["id"])
        if not src:
            continue
        jpg = os.path.splitext(src)[0] + "-feed.jpg"
        if not os.path.exists(os.path.join(ROOT, "img", jpg)):
            Image.open(os.path.join(ROOT, "img", src)).convert("RGB").save(os.path.join(ROOT, "img", jpg), "JPEG", quality=88)
        name, _, d = p[lang]
        items.append(
            f"<item><g:id>{p['id']}</g:id><title>{esc(name + ' – ' + C.PACK[lang][0])}</title>"
            f"<description>{esc(d)}</description><link>{C.SITE}{L(p['page'], lang)}</link>"
            f"<g:image_link>{C.SITE}/img/{jpg}</g:image_link><g:price>{p['price']}.00 CAD</g:price>"
            f"<g:availability>{'out_of_stock' if p['id'] in O.CHECKOUT['unavailable'] else 'in_stock'}</g:availability><g:condition>new</g:condition><g:brand>Chiffons ÉCO</g:brand>"
            f"<g:identifier_exists>no</g:identifier_exists><g:shipping_weight>25 lb</g:shipping_weight>{feed_shipping()}"
            f"<g:product_type>{esc(ptype)}</g:product_type></item>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel>'
           f"<title>Chiffons ÉCO ({lang})</title><link>{C.SITE}{L('home', lang)}</link><description>Chiffons ÉCO</description>"
           + "".join(items) + "</channel></rss>\n")
    open(os.path.join(ROOT, f"merchant-feed-{lang}.xml"), "w", encoding="utf-8").write(xml)

# ---------- supplier files for purchasing departments and procurement AI agents ----------
def supplier_files():
    S = C.SUPPLIER
    a = S["address"]
    addr = f"{a['street']}, {a['city']} ({a['province']}) {a['postal_code']}"
    cat = []
    for p in C.PRODUCTS:
        src = FEED_IMG.get(p["id"])
        cat.append({"sku": p["id"], "name_fr": p["fr"][0], "name_en": p["en"][0], "description_fr": p["fr"][2], "description_en": p["en"][2],
                    "unit": "bag", "unit_fr": "sac de 25 lb", "unit_en": "25 lb bag", "weight_lb": 25, "weight_kg": 11.3,
                    "price": p["price"], "currency": "CAD", "taxes": "GST 5 % + QST 9.975 % extra",
                    "available": p["id"] not in O.CHECKOUT["unavailable"], "unspsc": S["unspsc"]["code"],
                    "url_fr": C.SITE + L(p["page"], "fr"), "url_en": C.SITE + L(p["page"], "en"),
                    "image": (C.SITE + "/img/" + os.path.splitext(src)[0] + "-feed.jpg") if src else None,
                    "order_url": f"{C.SITE}{L('commander', 'fr')}?{p['id']}={min(z['min_bags'] for z in O.CHECKOUT['zones'])}"})
    prof = {"legal_name": S["legal_name"], "brand": S["brand"], "neq": S["neq"], "gst_number": S["gst"], "qst_number": S["qst"],
            "address": a, "email": C.EMAIL, "website": C.SITE + "/", "languages": S["languages"], "currency": "CAD",
            "unspsc": S["unspsc"], "lead_time": O.DAYS, "service_area": {"fr": "Grand Montréal (livraison en ligne), tout le Québec dès 40 sacs, distributeurs au Canada", "en": "Greater Montréal (online delivery), all of Québec from 40 bags, distributors in Canada"},
            "delivery_fee_rule": O.RULE,
            "delivery": [{"zone": z["name"], "fee_from": z["fee_min"], "fee_to": z["fee_max"], "min_bags": z["min_bags"]} for z in O.CHECKOUT["zones"]],
            "fr": S["fr"], "en": S["en"],
            "catalog": {"json": C.SITE + "/catalogue.json", "csv": C.SITE + "/catalogue.csv"},
            "supplier_sheet": C.SITE + "/fiche-fournisseur/", "order": C.SITE + L("commander", "fr"), "quote": C.SITE + "/#devis",
            "mcp": C.SITE + "/mcp", "openapi": C.SITE + "/api/agent/openapi.json"}
    dump = lambda obj, path: json.dump(obj, open(os.path.join(ROOT, *path), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    dump(prof, ["fournisseur.json"]); dump(prof, ["netlify", "lib", "supplier.json"])
    dump({"supplier": S["legal_name"], "brand": S["brand"], "currency": "CAD", "products": cat}, ["catalogue.json"])
    cols = ["sku", "name_fr", "name_en", "unit_en", "weight_kg", "price", "currency", "available", "unspsc", "url_en", "image"]
    csv = [",".join(cols)] + [",".join('"' + (str(r[c]).lower() if isinstance(r[c], bool) else str(r[c] if r[c] is not None else "")).replace('"', '""') + '"' for c in cols) for r in cat]
    open(os.path.join(ROOT, "catalogue.csv"), "w", encoding="utf-8", newline="").write("\r\n".join(csv) + "\r\n")
    # printable bilingual supplier sheet (browser: Print > Save as PDF)
    def block(l):
        t = S[l]; fr = l == "fr"
        lab = (("Fournisseur", "Marque", "NEQ", "No TPS", "No TVQ", "Adresse", "Courriel", "Site web", "Code UNSPSC", "Produits", "Prix avant taxes, par sac", "Livraison", "Délai", "Commande minimum", "Paiement", "Modalités", "Facturation", "Autres documents", "Catalogue")
               if fr else ("Supplier", "Brand", "Québec business number (NEQ)", "GST number", "QST number", "Address", "Email", "Website", "UNSPSC code", "Products", "Prices before tax, per bag", "Delivery", "Lead time", "Minimum order", "Payment", "Terms", "Invoicing", "Other documents", "Catalogue"))
        prices = "<br>".join(f"{esc(r['name_' + l])} : {price(r['price'], l)}" + ("" if r["available"] else (" (rupture de stock)" if fr else " (out of stock)")) for r in cat)
        dl = "<br>".join(f"{esc(d['zone'])} : {price(d['fee_from'], l)}{(' à ' if fr else ' to ') + price(d['fee_to'], l) if d['fee_to'] != d['fee_from'] else ''}, " + (f"dès {d['min_bags']} sac{'s' if d['min_bags'] > 1 else ''}" if fr else f"from {d['min_bags']} bag{'s' if d['min_bags'] > 1 else ''}") for d in prof["delivery"])
        vals = [S["legal_name"], S["brand"], S["neq"], S["gst"], S["qst"], addr, C.EMAIL, C.SITE, f"{S['unspsc']['code']} ({S['unspsc']['name']})",
                t["what"], prices, dl, O.DAYS[l], "<br>".join(map(esc, t["minimums"])), "<br>".join(map(esc, t["payment_methods"])), t["payment_terms"], t["invoice"], t["not_published"],
                f'{C.SITE}/catalogue.csv · {C.SITE}/catalogue.json · {C.SITE}/fournisseur.json']
        rows = "".join(f"<tr><th>{esc(k)}</th><td>{v if '<br>' in v else esc(v)}</td></tr>" for k, v in zip(lab, vals))
        return f'<section lang="{l}"><h2>{"Fiche fournisseur" if fr else "Supplier information sheet"}</h2><table>{rows}</table></section>'
    page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fiche fournisseur / Supplier sheet — Entretien Laval (Chiffons ÉCO)</title>
<meta name="description" content="Fiche fournisseur d’Entretien Laval (Chiffons ÉCO) : NEQ, TPS, TVQ, adresse, produits, prix, livraison, paiement. Supplier sheet for purchasing departments.">
<link rel="canonical" href="{C.SITE}/fiche-fournisseur/"><link rel="alternate" type="application/json" href="{C.SITE}/fournisseur.json">
<style>body{{font:14px/1.45 system-ui,sans-serif;color:#1d1d1b;max-width:820px;margin:24px auto;padding:0 16px}}h1{{font-size:22px;margin:0 0 4px}}h2{{font-size:17px;margin:22px 0 8px;border-bottom:2px solid #2f6b3a;padding-bottom:4px}}
table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;vertical-align:top;padding:5px 8px;border-bottom:1px solid #ddd}}th{{width:32%;color:#444;font-weight:600}}.bar{{margin:12px 0}}button{{font:inherit;padding:6px 14px;cursor:pointer}}
@media print{{.bar{{display:none}}body{{margin:0}}section+section{{page-break-before:always}}}}</style></head>
<body><h1>Entretien Laval — Chiffons ÉCO</h1><p>{esc(addr)} · {C.EMAIL}</p>
<p class="bar"><button onclick="print()">Imprimer / PDF · Print / PDF</button> · <a href="/fournisseur.json">JSON</a> · <a href="/catalogue.csv">CSV</a> · <a href="/">entretienlaval.ca</a></p>
{block("fr")}
{block("en")}
</body></html>
"""
    os.makedirs(os.path.join(ROOT, "fiche-fournisseur"), exist_ok=True)
    open(os.path.join(ROOT, "fiche-fournisseur", "index.html"), "w", encoding="utf-8").write(page)

CSS = build_css()
icons()
for l in LANGS:
    homepage(l)
    for k in C.PAGES: subpage(k, l)
notfound(); sitemap(); llms()
merchant_feed("fr"); merchant_feed("en")
checkout_catalog()
supplier_files()
json.dump(DATES, open(DATES_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
print("built", 2 * (1 + len(C.PAGES)), "pages + 404;", CSS)
