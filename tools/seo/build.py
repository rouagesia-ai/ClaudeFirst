#!/usr/bin/env python3
"""Génère les pages SEO bilingues de rouagesia.com.

Usage : python3 -I tools/seo/build.py   (depuis la racine du dépôt)

Ce que fait le script (idempotent, on peut le relancer après chaque modif) :
  1. Ajoute dans les pages FR existantes (index, forfaits, légal) un bloc <head> SEO
     (title, description, canonical, hreflang, Open Graph, JSON-LD) entre
     <!-- seo:start --> et <!-- seo:end -->, remplace le bouton FR/EN par de vrais
     liens et retire la détection automatique de langue.
  2. Génère la version anglaise de l'accueil et des 4 pages forfait sous /en/,
     à partir des attributs data-en déjà présents.
  3. Génère les nouvelles pages de contenu FR et EN (tools/seo/pages_fr.py, pages_en.py).
  4. Écrit sitemap.xml (avec hreflang) et robots.txt.

Prérequis : beautifulsoup4.
"""
import html
import json
import os
import re
import sys

from bs4 import BeautifulSoup, NavigableString, Comment

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pages_fr  # noqa: E402
import pages_en  # noqa: E402
import blog  # noqa: E402
import agents_pages
import blog_plus  # noqa: E402
import pages_plus_fr  # noqa: E402
import pages_plus_en  # noqa: E402
from meta_overrides import META as META_OVERRIDES  # noqa: E402
import aeo_leads  # noqa: E402
import details

blog.POSTS.extend(blog_plus.POSTS_PLUS)
pages_fr.PAGES.update(pages_plus_fr.PAGES)
pages_en.PAGES.update(pages_plus_en.PAGES)
# Chapeaux « réponse d'abord » (tools/seo/aeo_leads.py) appliqués aux articles
for _p in blog.POSTS:
    if _p["key"] in aeo_leads.LEADS:
        for _l in ("fr", "en"):
            _p[_l]["lead"] = aeo_leads.LEADS[_p["key"]][_l]
        _p["updated"] = max(aeo_leads.UPDATED, _p["date"])

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SITE = os.path.join(ROOT, "rouages-ia-deploy-netlify 4")
BASE = "https://rouagesia.com"
OG_IMAGE = BASE + "/og-image.png"
EMAIL = "contact@rouagesia.com"
CAL_SLUG = "rouagesia/appel-decouverte"
GA_ID = "G-9M5EVNJFSD"
# Profils publics réels de Rouages IA (ajouter LinkedIn quand la page existera)
LINKEDIN = "https://www.linkedin.com/company/rouagesia/"
INSTAGRAM = "https://www.instagram.com/rouages.ia/"
SAME_AS = [LINKEDIN, INSTAGRAM]
FOUNDER = {
    "@type": "Person",
    "@id": "https://rouagesia.com/#yassine",
    "name": "Yassine Marouazi",
    "jobTitle": "Fondateur",
    "url": "https://rouagesia.com/a-propos",
    "image": "https://rouagesia.com/yassine-marouazi.jpg",
    "worksFor": {"@id": "https://rouagesia.com/#organisation"},
}
# Prix des forfaits, tels qu'affichés sur le site (CAD, paiement unique)
PACKAGE_PRICES = {"p-site": (1500, None), "p-siteauto": (3200, None), "p-recruit": (2800, None), "p-suite": (5500, None)}
# Prix « à partir de » (2026-12-16) : le prix exact est fixé après un appel de 20 minutes

# key: (url FR, url EN, fichier FR, fichier EN, type)
#   type "existing" = page FR existante, EN générée par traduction data-en
#   type "content"  = page générée à partir de pages_fr / pages_en
#   type "legal"    = FR existante, EN générée depuis pages_en
ROUTES = {
    "home":       ("/", "/en/", "index.html", "en/index.html", "existing"),
    "services":   ("/automatisation-pme", "/en/business-automation", "automatisation-pme.html", "en/business-automation.html", "content"),
    "recruit":    ("/automatisation-recrutement", "/en/recruitment-automation", "automatisation-recrutement.html", "en/recruitment-automation.html", "content"),
    "agent":      ("/agent-ia-recrutement", "/en/ai-agent-recruiting", "agent-ia-recrutement.html", "en/ai-agent-recruiting.html", "content"),
    "pricing":    ("/forfaits", "/en/pricing", "forfaits.html", "en/pricing.html", "content"),
    "usecases":   ("/cas-usage", "/en/use-cases", "cas-usage.html", "en/use-cases.html", "content"),
    "faq":        ("/faq", "/en/faq", "faq.html", "en/faq.html", "content"),
    "demo":       ("/demo-tri-cv", "/en/demo-resume-screening", "demo-tri-cv.html", "en/demo-resume-screening.html", "content"),
    "about":      ("/a-propos", "/en/about", "a-propos.html", "en/about.html", "content"),
    "p-site":     ("/forfait-site", "/en/website-package", "forfait-site.html", "en/website-package.html", "existing"),
    "p-siteauto": ("/forfait-site-automatisation", "/en/website-automation-package", "forfait-site-automatisation.html", "en/website-automation-package.html", "existing"),
    "p-recruit":  ("/forfait-automatisation-pro", "/en/automation-pro-package", "forfait-automatisation-pro.html", "en/automation-pro-package.html", "existing"),
    "p-suite":    ("/forfait-suite-ia", "/en/ai-suite-package", "forfait-suite-ia.html", "en/ai-suite-package.html", "existing"),
    "terms":      ("/conditions", "/en/terms", "conditions.html", "en/terms.html", "legal"),
    "privacy":    ("/confidentialite", "/en/privacy", "confidentialite.html", "en/privacy.html", "legal"),
    "agents":     ("/agents-ia", "/en/ai-agents", "agents-ia.html", "en/ai-agents.html", "agents"),
    "blog":       ("/blog/", "/en/blog/", "blog/index.html", "en/blog/index.html", "blog"),
    "waitlist":   ("/liste-attente", "/en/waitlist", "liste-attente.html", "en/waitlist.html", "content"),
    "waitlist-ok": ("/liste-attente-merci", "/en/waitlist-thanks", "liste-attente-merci.html", "en/waitlist-thanks.html", "content"),
}
# Pages ajoutées en décembre 2026 : recrutement par tâche + « Autres secteurs »
# key: (url FR, url EN, fichier FR, fichier EN, slug pages_plus_fr, slug pages_plus_en)
PLUS_PAGES = {
    "r-entrevues": ("/planification-entrevues-recrutement", "/en/interview-scheduling-automation", "planification-entrevues-recrutement", "interview-scheduling-automation"),
    "r-relances":  ("/relances-candidats-automatiques", "/en/automated-candidate-follow-ups", "relances-candidats-automatiques", "automated-candidate-follow-ups"),
    "r-loi25":     ("/loi-25-cabinets-recrutement", "/en/law-25-recruitment-agencies", "loi-25-cabinets-recrutement", "law-25-recruitment-agencies"),
    "r-rapports":  ("/rapports-clients-recrutement", "/en/client-reporting-recruitment", "rapports-clients-recrutement", "client-reporting-recruitment"),
    "sectors":     ("/secteurs/", "/en/industries/", "secteurs", "industries"),
    "s-cliniques": ("/secteurs/cliniques", "/en/industries/clinics", "cliniques", "clinics"),
    "s-comptables": ("/secteurs/cabinets-comptables", "/en/industries/accounting-firms", "cabinets-comptables", "accounting-firms"),
    "s-immobilier": ("/secteurs/courtiers-immobiliers", "/en/industries/real-estate-brokers", "courtiers-immobiliers", "real-estate-brokers"),
    "s-construction": ("/secteurs/entrepreneurs-construction", "/en/industries/construction-contractors", "entrepreneurs-construction", "construction-contractors"),
    "s-commerces": ("/secteurs/commerces", "/en/industries/retail-shops", "commerces", "retail-shops"),
    "demo-n8n":    ("/demo-n8n", "/en/n8n-demo", "demo-n8n", "n8n-demo"),
    "test-gratuit": ("/test-gratuit", "/en/free-check", "test-gratuit", "free-check"),
    "machines":    ("/machines/", "/en/machines/", "machines", "machines"),
    "m-bilan":     ("/machines/bilan-ia", "/en/machines/ai-review", "m-bilan", "m-bilan"),
    "m-demandes":  ("/machines/aucune-demande-oubliee", "/en/machines/no-request-forgotten", "m-demandes", "m-demandes"),
    "m-relances":  ("/machines/je-vous-reviens", "/en/machines/ill-get-back-to-you", "m-relances", "m-relances"),
    "m-entretien": ("/machines/entretien-mensuel", "/en/machines/monthly-maintenance", "m-entretien", "m-entretien"),
    "commande-merci": ("/commande-merci", "/en/order-thanks", "commande-merci", "order-thanks"),
}


def _file(path):
    return path.lstrip("/") + ("index.html" if path.endswith("/") else ".html")


for _k, (_fr, _en, _sfr, _sen) in PLUS_PAGES.items():
    ROUTES[_k] = (_fr, _en, _file(_fr), _file(_en), "content")
RECRUIT_TASK_KEYS = ("r-entrevues", "r-relances", "r-loi25", "r-rapports")
SECTOR_KEYS = ("s-cliniques", "s-comptables", "s-immobilier", "s-construction", "s-commerces")
# Pages exclues du sitemap et marquées noindex (confirmation de formulaire)
NOINDEX = {"waitlist-ok", "commande-merci"}
# Articles du blog (tools/seo/blog.py)
for _p in blog.POSTS:
    ROUTES[_p["key"]] = ("/blog/" + _p["fr"]["slug"], "/en/blog/" + _p["en"]["slug"],
                         "blog/" + _p["fr"]["slug"] + ".html", "en/blog/" + _p["en"]["slug"] + ".html", "post")
CONTENT_KEYS = {"services": ("automatisation-pme", "business-automation"),
                "recruit": ("automatisation-recrutement", "recruitment-automation"),
                "agent": ("agent-ia-recrutement", "ai-agent-recruiting"),
                "pricing": ("forfaits", "pricing"),
                "usecases": ("cas-usage", "use-cases"),
                "faq": ("faq", "faq"),
                "about": ("a-propos", "about"),
                "demo": ("demo-tri-cv", "demo-resume-screening"),
                "waitlist": ("liste-attente", "waitlist"),
                "waitlist-ok": ("liste-attente-merci", "waitlist-thanks")}
CONTENT_KEYS.update({k: (v[2], v[3]) for k, v in PLUS_PAGES.items()})
LEGAL_KEYS = {"terms": "terms", "privacy": "privacy"}

# Titres et descriptions des pages existantes
EXISTING_META = {
    "home": dict(
        fr=("Rouages IA | Automatisation et IA pour PME au Québec",
            "Automatisations n8n, agents IA et sites web pour les PME du Québec, tous secteurs : relances, rendez-vous, demandes et documents. Prix à partir de 750 $. Appel de 20 minutes."),
        en=("Rouages IA | Automation and AI for Quebec Small Businesses",
            "n8n automations, AI agents and websites for Quebec small businesses in any industry: follow-ups, appointments, requests and documents. Starting prices from $1,500. 20-minute call.")),
    "p-site": dict(
        fr=("Forfait Site web sur mesure dès 1 500 $ | Rouages IA",
            "Site vitrine sur mesure jusqu'à 5 pages, formulaire avec notification, mise en ligne incluse. Livré en 5 à 10 jours ouvrables. Dès 1 500 $."),
        en=("Custom Website Package, from $1,500 | Rouages IA",
            "Custom showcase website up to 5 pages, contact form with notification, launch included. Delivered in 5 to 10 business days. From $1,500, one-time payment.")),
    "p-siteauto": dict(
        fr=("Forfait Site + Automatisation dès 3 200 $ | Rouages IA",
            "Site sur mesure, réservation en ligne et jusqu'à 3 automatisations (relances, notifications, qualification). Livré en 2 à 3 semaines. Dès 3 200 $."),
        en=("Website + Automation Package, from $3,200 | Rouages IA",
            "Custom website, automated online booking and up to 3 automations (follow-ups, notifications, qualification). Delivered in 2 to 3 weeks. From $3,200.")),
    "p-recruit": dict(
        fr=("Forfait Automatisation Pro dès 2 800 $ : automatisations pour PME | Rouages IA",
            "Pour les PME qui ont déjà un site : suivi des clients ou des dossiers, relances automatiques, qualification des demandes et avis à l'équipe, sur vos outils actuels. À partir de 2 800 $, paiement unique."),
        en=("Automation Pro Package, from $2,800: Small Business Automation | Rouages IA",
            "For small businesses that already have a website: client or file tracking, automatic follow-ups, request qualification and team notifications, on your current tools. From $2,800, one-time payment.")),
    "p-suite": dict(
        fr=("Suite IA Complète dès 5 500 $ | Rouages IA",
            "Automatisations connectées, intégration CRM complète, agent IA sur mesure, formation et 6 mois de support. Portée établie avec vous. À partir de 5 500 $."),
        en=("Complete AI Suite, from $5,500 | Rouages IA",
            "Connected automations, full CRM integration, custom AI agent, training and 6 months of support. Scope set with you. From $5,500.")),
    "terms": dict(fr=("Conditions générales | Rouages IA",
                      "Conditions générales de Rouages IA : services, commande et paiement, délais, révisions, annulation, propriété et droit applicable."), en=None),
    "privacy": dict(fr=("Politique de confidentialité | Rouages IA",
                        "Comment Rouages IA recueille, utilise, partage et conserve les renseignements personnels, et comment exercer vos droits."), en=None),
}

BREAD = {"fr": "Accueil", "en": "Home"}
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cpath fill='%23B8823D' d='M 52.00 32.00 L 55.63 36.20 L 54.83 39.42 L 49.65 41.41 L 48.18 43.76 L 48.65 49.29 L 46.11 51.42 L 40.74 49.99 L 38.18 51.02 L 35.31 55.77 L 32.00 56.00 L 28.50 51.69 L 25.82 51.02 L 20.70 53.17 L 17.89 51.42 L 17.59 45.87 L 15.82 43.76 L 10.41 42.49 L 9.17 39.42 L 12.19 34.76 L 12.00 32.00 L 8.37 27.80 L 9.17 24.58 L 14.35 22.59 L 15.82 20.24 L 15.35 14.71 L 17.89 12.58 L 23.26 14.01 L 25.82 12.98 L 28.69 8.23 L 32.00 8.00 L 35.50 12.31 L 38.18 12.98 L 43.30 10.83 L 46.11 12.58 L 46.41 18.13 L 48.18 20.24 L 53.59 21.51 L 54.83 24.58 L 51.81 29.24 Z'/%3E%3Ccircle cx='32' cy='32' r='9.5' fill='%230B0B0C'/%3E%3C/svg%3E"
GEAR_SVG = '<svg width="24" height="24" viewBox="0 0 64 64" aria-hidden="true"><path fill="#F3F1EC" d="M 52.00 32.00 L 55.63 36.20 L 54.83 39.42 L 49.65 41.41 L 48.18 43.76 L 48.65 49.29 L 46.11 51.42 L 40.74 49.99 L 38.18 51.02 L 35.31 55.77 L 32.00 56.00 L 28.50 51.69 L 25.82 51.02 L 20.70 53.17 L 17.89 51.42 L 17.59 45.87 L 15.82 43.76 L 10.41 42.49 L 9.17 39.42 L 12.19 34.76 L 12.00 32.00 L 8.37 27.80 L 9.17 24.58 L 14.35 22.59 L 15.82 20.24 L 15.35 14.71 L 17.89 12.58 L 23.26 14.01 L 25.82 12.98 L 28.69 8.23 L 32.00 8.00 L 35.50 12.31 L 38.18 12.98 L 43.30 10.83 L 46.11 12.58 L 46.41 18.13 L 48.18 20.24 L 53.59 21.51 L 54.83 24.58 L 51.81 29.24 Z"/><circle cx="32" cy="32" r="9.5" fill="#0B0B0C"/></svg>'


def url(path):
    return BASE + path


def org_jsonld():
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": BASE + "/#organisation",
        "name": "Rouages IA",
        "url": BASE + "/",
        "email": EMAIL,
        "logo": BASE + "/logo.png",
        "image": OG_IMAGE,
        "description": "Agence d'automatisation IA au Québec : automatisations (n8n), agents IA et sites web pour les PME de tous les secteurs.",
        "knowsAbout": ["Automatisation des processus d'affaires", "n8n", "Agents IA", "Loi 25"],
        "areaServed": [{"@type": "AdministrativeArea", "name": "Québec"}, {"@type": "Country", "name": "Canada"}],
        "knowsLanguage": ["fr-CA", "en-CA"],
        "priceRange": "À partir de 750 $ CAD",
        "founder": FOUNDER,
        "sameAs": SAME_AS,
    }


def service_jsonld(key, lang, name, desc):
    low, high = PACKAGE_PRICES[key]
    path = ROUTES[key][0 if lang == "fr" else 1]
    if high:
        offer = {"@type": "Offer", "priceCurrency": "CAD",
                 "priceSpecification": {"@type": "PriceSpecification", "minPrice": low, "maxPrice": high, "priceCurrency": "CAD"},
                 "url": url(path)}
    else:
        offer = {"@type": "Offer", "priceCurrency": "CAD",
                 "priceSpecification": {"@type": "PriceSpecification", "minPrice": low, "priceCurrency": "CAD"},
                 "url": url(path)}
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "provider": {"@id": BASE + "/#organisation"}, "areaServed": {"@type": "AdministrativeArea", "name": "Québec"},
            "inLanguage": "fr-CA" if lang == "fr" else "en-CA", "url": url(path), "offers": offer}


def breadcrumb_jsonld(lang, key, name):
    fr, en = ROUTES["home"][0], ROUTES["home"][1]
    home = fr if lang == "fr" else en
    path = ROUTES[key][0 if lang == "fr" else 1]
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": BREAD[lang], "item": url(home)},
            {"@type": "ListItem", "position": 2, "name": name, "item": url(path)},
        ],
    }


def faq_jsonld(items):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items],
    }


def seo_block(key, lang, title, desc, jsonld=()):
    title, desc = META_OVERRIDES.get((key, lang), (title, desc))
    fr_path, en_path = ROUTES[key][0], ROUTES[key][1]
    canonical = url(fr_path if lang == "fr" else en_path)
    e = html.escape
    lines = [
        "<!-- seo:start (généré par tools/seo/build.py) -->",
        f"<title>{e(title, quote=False)}</title>",
        f'<meta name="description" content="{e(desc)}">',
        f'<link rel="canonical" href="{canonical}">',
    ] + (['<meta name="robots" content="noindex">'] if key in NOINDEX else []) + [
        f'<link rel="alternate" hreflang="fr-CA" href="{url(fr_path)}">',
        f'<link rel="alternate" hreflang="en-CA" href="{url(en_path)}">',
        f'<link rel="alternate" hreflang="x-default" href="{url(fr_path)}">',
        f'<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="Rouages IA">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{canonical}">',
        f'<meta property="og:image" content="{OG_IMAGE}">',
        f'<meta property="og:image:width" content="1200">',
        f'<meta property="og:image:height" content="630">',
        f'<meta property="og:locale" content="{"fr_CA" if lang == "fr" else "en_CA"}">',
        f'<meta property="og:locale:alternate" content="{"en_CA" if lang == "fr" else "fr_CA"}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{OG_IMAGE}">',
    ]
    if key == "home":
        # Vérification Bing Webmaster Tools
        lines.append('<meta name="msvalidate.01" content="C8A927CEA4EF57EC533EA4B30E0741A3">')
    for obj in jsonld:
        lines.append('<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>")
    lines.append('<script src="/assets/lang-banner.js" defer></script>')
    lines.append("<!-- seo:end -->")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 1. Pages FR existantes
# ---------------------------------------------------------------------------
HEAD_STRIP = re.compile(
    r'^[ \t]*(<title>.*?</title>|<meta name="description"[^>]*>|<meta property="og:[^>]*>|<meta name="twitter:[^>]*>)[ \t]*\n',
    re.M)
SEO_RE = re.compile(r"<!-- seo:start.*?<!-- seo:end -->\n?", re.S)

LANG_BUTTONS = re.compile(
    r'<button class="lang-btn" data-lang="fr" onclick="setLang\(\'fr\'\)">FR</button>\s*'
    r'<span class="lang-sep">/</span>\s*'
    r'<button class="lang-btn" data-lang="en" onclick="setLang\(\'en\'\)">EN</button>')


def lang_links(key, active):
    fr, en = ROUTES[key][0], ROUTES[key][1]
    a_fr = ' active' if active == 'fr' else ''
    a_en = ' active' if active == 'en' else ''
    return (f'<a class="lang-btn{a_fr}" data-lang="fr" href="{fr}" hreflang="fr" lang="fr">FR</a>\n'
            f'    <span class="lang-sep">/</span>\n'
            f'    <a class="lang-btn{a_en}" data-lang="en" href="{en}" hreflang="en" lang="en">EN</a>')


INDEX_EDITS = []  # accueil réécrit à la main (PR humaniser)
# Prix visibles sur les cartes de l'accueil
PRICE_LINES = [
    ('<div class="price-tag" data-fr="Site" data-en="Website">Site</div>', "dès 1 500 $", "from $1,500", "paiement unique", "one-time payment"),
    ('<div class="price-tag" data-fr="Site + Automatisation" data-en="Website + Automation">Site + Automatisation</div>', "dès 3 200 $", "from $3,200", "paiement unique", "one-time payment"),
    ('<div class="price-tag" data-fr="Automatisation Pro" data-en="Automation Pro">Automatisation Pro</div>', "dès 2 800 $", "from $2,800", "paiement unique", "one-time payment"),
    ('<div class="price-tag" data-fr="Suite IA Complète" data-en="Complete AI Suite">Suite IA Complète</div>', "dès 5 500 $", "from $5,500", "selon la portée", "depending on scope"),
]
PRICE_STYLE = 'style="font-family:\'Funnel Display\',sans-serif;font-size:30px;font-weight:700;margin:6px 0 2px;"'
PRICE_SUB_STYLE = 'style="font-size:12px;color:rgba(237,234,225,0.5);margin-bottom:16px;"'

FOOTER_LINKS_MARK = "<!-- seo:footer-links -->"


def footer_links_html():
    items = [("/automatisation-pme", "Services", "Services"),
             ("/automatisation-recrutement", "Recrutement", "Recruitment"),
             ("/cas-usage", "Cas d'usage", "Use cases"),
             ("/forfaits", "Forfaits et prix", "Pricing"),
             ("/machines/", "Machines à prix fixe", "Fixed-price machines"),
             ("/demo-tri-cv", "Démo tri de CV", "Resume screening demo"),
             ("/demo-n8n", "Démo n8n", "n8n demo"),
             ("/test-gratuit", "Test gratuit", "Free check"),
             ("/secteurs/", "Secteurs", "Industries"),
             ("/faq", "FAQ", "FAQ"),
             ("/a-propos", "À propos", "About")]
    links = " · ".join(
        f'<a href="{h}" style="color:rgba(237,234,225,0.55);" data-fr="{html.escape(fr)}" data-en="{html.escape(en)}">{html.escape(fr, quote=False)}</a>'
        for h, fr, en in items)
    links += "".join(
        f' · <a href="{h}" rel="me noopener" target="_blank" style="color:rgba(237,234,225,0.55);">{n}</a>'
        for h, n in ((LINKEDIN, "LinkedIn"), (INSTAGRAM, "Instagram")))
    return f'{FOOTER_LINKS_MARK}\n  <p class="footer-links" style="font-size:13px;">{links}</p>\n  '


def patch_fr_existing(key):
    path = os.path.join(SITE, ROUTES[key][2])
    src = open(path, encoding="utf-8").read()
    orig = src
    title, desc = EXISTING_META[key]["fr"]
    jsonld = [org_jsonld()] if key == "home" else [breadcrumb_jsonld("fr", key, title.split(" | ")[0])]
    if key in PACKAGE_PRICES:
        jsonld.append(service_jsonld(key, "fr", title.split(" | ")[0], desc))
    src = SEO_RE.sub("", src)
    head_end = src.index("</head>")
    head, rest = src[:head_end], src[head_end:]
    head = HEAD_STRIP.sub("", head)
    vp = re.search(r'<meta name="viewport"[^>]*>\n', head)
    head = head[:vp.end()] + seo_block(key, "fr", title, desc, jsonld) + "\n" + head[vp.end():]
    src = head + rest
    src = LANG_BUTTONS.sub(lang_links(key, "fr"), src)
    src = src.replace("setLang(detectLang());", "setLang(document.documentElement.lang === 'en' ? 'en' : 'fr');")
    src = src.replace("if (TITLES[lang]) document.title = TITLES[lang];", "/* titre géré dans <head> (SEO) */")
    if key == "home":
        for old, new in INDEX_EDITS:
            src = src.replace(old, new)
        for tag, pfr, pen, sfr, sen in PRICE_LINES:
            if tag in src and tag + "\n      <div class=\"price-amount\"" not in src:
                src = src.replace(tag, tag +
                    f'\n      <div class="price-amount" {PRICE_STYLE} data-fr="{pfr}" data-en="{pen}">{pfr}</div>'
                    f'\n      <div class="price-sub" {PRICE_SUB_STYLE} data-fr="{sfr}" data-en="{sen}">{sfr}</div>')
        for f in ("forfait-site", "forfait-site-automatisation", "forfait-automatisation-pro", "forfait-suite-ia"):
            src = src.replace(f'href="{f}.html"', f'href="/{f}"')
        if FOOTER_LINKS_MARK in src:
            src = re.sub(re.escape(FOOTER_LINKS_MARK) + r"\n\s*<p class=\"footer-links\".*?</p>\n\s*", lambda m: footer_links_html(), src, count=1, flags=re.S)
        else:
            src = src.replace("<p>© 2026 Rouages IA", footer_links_html() + "<p>© 2026 Rouages IA", 1)
    if key in PACKAGE_PRICES:
        # Symbole et journal, entre repères pour rester idempotent
        src = re.sub(r"\n?<!-- det:\w+ -->.*?<!-- /det -->", "", src, flags=re.S)
        mark = lambda n, h: f"\n<!-- det:{n} -->{h}<!-- /det -->"
        i = src.index("</a>", src.index('class="back"')) + 4
        src = src[:i] + mark("art", details.hero(details.HERO[key]).strip()) + src[i:]
        i = src.index("</p>", src.index('class="detail-for"')) + 4
        src = src[:i] + mark("journal", details.journal_bilingual(key)) + src[i:]
    if typ_is_legal(key):
        back = '<a href="/" class="back">Retour au site</a>'
        en_link = f' <a href="{ROUTES[key][1]}" class="back" hreflang="en" lang="en" style="margin-left:14px;">English</a>'
        if back in src and back + en_link not in src:
            src = src.replace(back, back + en_link, 1)
    # Profils sociaux dans le pied de page des forfaits et pages légales
    social = (f' · <a href="{LINKEDIN}" rel="me noopener" target="_blank" style="color:rgba(237,234,225,0.4);">LinkedIn</a>'
              f' · <a href="{INSTAGRAM}" rel="me noopener" target="_blank" style="color:rgba(237,234,225,0.4);">Instagram</a>')
    cookies_end = 'data-en="Cookie preferences">Préférences cookies</a>'
    if key != "home" and LINKEDIN not in src and src.count(cookies_end) == 1:
        src = src.replace(cookies_end, cookies_end + social)
    # Liens internes sans .html (une seule adresse par page)
    for old, new in (('href="index.html"', 'href="/"'), ('href="conditions.html"', 'href="/conditions"'),
                     ('href="confidentialite.html"', 'href="/confidentialite"')):
        src = src.replace(old, new)
    if src != orig:
        open(path, "w", encoding="utf-8").write(src)
    return src


def typ_is_legal(key):
    return ROUTES[key][4] == "legal"


# ---------------------------------------------------------------------------
# 2. Traduction EN des pages existantes (accueil + forfaits)
# ---------------------------------------------------------------------------
def build_link_map():
    m = {}
    for key, (fr, en, ffile, _efile, _t) in ROUTES.items():
        m[fr] = en
        m[ffile] = en
        m["/" + ffile] = en
        if fr != "/":
            m[fr.lstrip("/")] = en
    m["index.html"] = "/en/"
    m[""] = ""
    return m


LINK_MAP = build_link_map()


def map_href(href):
    if href.startswith(("http", "mailto:", "tel:", "data:", "javascript:")) or href == "#" or href.startswith("#"):
        return href
    path, frag = (href.split("#", 1) + [""])[:2]
    path, query = (path.split("?", 1) + [""])[:2]
    if path in LINK_MAP:
        new = LINK_MAP[path] or ""
        return new + ("?" + query if query else "") + ("#" + frag if frag else "")
    return href


PRICE_RE = re.compile(r"(\d{1,3})[   ](\d{3})[   ]?\$")


def fix_prices(text):
    return PRICE_RE.sub(lambda m: f"${m.group(1)},{m.group(2)}", text)


def translate_existing(key, fr_src):
    title, desc = EXISTING_META[key]["en"]
    jsonld = [org_jsonld()] if key == "home" else [breadcrumb_jsonld("en", key, title.split(" | ")[0])]
    if key in PACKAGE_PRICES:
        jsonld.append(service_jsonld(key, "en", title.split(" | ")[0], desc))
    src = SEO_RE.sub(seo_block(key, "en", title, desc, jsonld) + "\n", fr_src)
    src = src.replace('<html lang="fr">', '<html lang="en">', 1)
    soup = BeautifulSoup(src, "html.parser")
    for el in soup.select("[data-en]"):
        el.clear()
        el.append(el["data-en"])
    for el in soup.select("[data-en-html]"):
        el.clear()
        el.append(BeautifulSoup(el["data-en-html"], "html.parser"))
    for el in soup.select("[data-en-aria]"):
        el["aria-label"] = el["data-en-aria"]
    for el in soup.select("[data-en-alt]"):
        el["alt"] = el["data-en-alt"]
    for a in soup.find_all("a", href=True):
        a["href"] = map_href(a["href"])
    for a in soup.select(".lang-switch a"):
        cls = [c for c in a.get("class", []) if c != "active"]
        if a.get("data-lang") == "en":
            cls.append("active")
        a["class"] = cls
        # le lien FR doit pointer vers la page FR (map_href l'aurait traduit en EN)
        a["href"] = ROUTES[key][0] if a.get("data-lang") == "fr" else ROUTES[key][1]
    for s in soup.find_all(string=True):
        if isinstance(s, Comment) or s.parent.name in ("script", "style"):
            continue
        new = fix_prices(str(s))
        if new != str(s):
            s.replace_with(new)
    out = str(soup)
    dest = os.path.join(SITE, ROUTES[key][3])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    return out


# ---------------------------------------------------------------------------
# 3. Nouvelles pages de contenu
# ---------------------------------------------------------------------------
NAV = {
    "fr": [("services", "Services"), ("sectors", "Secteurs"), ("machines", "Machines"), ("agents", "Agents"), ("usecases", "Cas d'usage"), ("demo", "Démo"),
           ("pricing", "Forfaits"), ("faq", "FAQ"), ("about", "À propos"), ("blog", "Blog")],
    "en": [("services", "Services"), ("sectors", "Industries"), ("machines", "Machines"), ("agents", "Agents"), ("usecases", "Use cases"), ("demo", "Demo"),
           ("pricing", "Pricing"), ("faq", "FAQ"), ("about", "About"), ("blog", "Blog")],
}
# Pages accessibles par le pied de page, pas dans le menu du haut
FOOTER_ONLY = ("usecases", "faq")
UI = {
    "fr": dict(cta="Réserver un appel", book="Réserver un appel de 20 min", see_pricing="Voir les forfaits",
               write="ou écrire à", foot_tag="Automatisation et IA pour les PME du Québec, tous secteurs.",
               services="Services", sectors="Secteurs", recruiting="Recrutement", company="Rouages IA", legal="Légal", terms="Conditions", privacy="Confidentialité", cookies="Préférences cookies",
               home_contact="Contact", skip="Aller au contenu"),
    "en": dict(cta="Book a call", book="Book a 20-min call", see_pricing="See pricing",
               write="or email", foot_tag="Automation and AI for Quebec small businesses, in any industry.",
               services="Services", sectors="Industries", recruiting="Recruitment", company="Rouages IA", legal="Legal", terms="Terms", privacy="Privacy", cookies="Cookie preferences",
               home_contact="Contact", skip="Skip to content"),
}


FOOT_LABELS = {
    "fr": {"r-entrevues": "Planification d'entrevues", "r-relances": "Relances automatiques", "r-loi25": "Loi 25 et recrutement",
           "r-rapports": "Rapports aux clients", "sectors": "Tous les secteurs", "recruit": "Cabinets de recrutement", "agent": "Agent IA recrutement", "s-cliniques": "Cliniques",
           "s-comptables": "Cabinets comptables", "s-immobilier": "Courtiers immobiliers",
           "s-construction": "Entrepreneurs en construction", "s-commerces": "Commerces"},
    "en": {"r-entrevues": "Interview scheduling", "r-relances": "Automated follow-ups", "r-loi25": "Law 25 and recruiting",
           "r-rapports": "Client reports", "sectors": "All industries", "recruit": "Recruitment agencies", "agent": "AI agent for recruiting", "s-cliniques": "Clinics",
           "s-comptables": "Accounting firms", "s-immobilier": "Real estate brokers",
           "s-construction": "Construction contractors", "s-commerces": "Retail shops"},
}


def r(key, lang):
    return ROUTES[key][0 if lang == "fr" else 1]


def header(lang, key, current=None):
    current = current or key
    if current.startswith("m-") or current in ("commande-merci", "order-thanks"):
        current = "machines"
    nav = "".join(
        f'<li><a href="{r(k, lang)}"{" class=\"nav-demo\"" if k == "demo" else ""}{" aria-current=\"page\"" if k == current else ""}>{html.escape(label, quote=False)}</a></li>'
        for k, label in NAV[lang] if k not in FOOTER_ONLY)
    return f"""<header class="site-header">
  <a class="brand" href="{r('home', lang)}"><span class="wordmark">rouages ia</span></a>
  <nav class="site-nav" aria-label="{'Navigation principale' if lang == 'fr' else 'Main navigation'}"><ul>{nav}</ul></nav>
  <div class="lang-switch">
    <a class="{'active' if lang == 'fr' else ''}" href="{r(key, 'fr')}" hreflang="fr" lang="fr">FR</a><span class="lang-sep">/</span><a class="{'active' if lang == 'en' else ''}" href="{r(key, 'en')}" hreflang="en" lang="en">EN</a>
  </div>
  <a class="nav-cta" href="#" data-cal-link="{CAL_SLUG}" data-cal-config='{{"layout":"month_view"}}'>{UI[lang]['cta']}</a>
  <button class="site-menu" type="button" aria-expanded="false" aria-label="{'Ouvrir le menu' if lang == 'fr' else 'Open menu'}"><i></i><i></i></button>
</header>"""


def footer(lang):
    u = UI[lang]
    SERV_KEYS = ("services", "usecases", "pricing")
    labels = dict(NAV[lang])
    serv = "".join(f'<li><a href="{r(k, lang)}">{html.escape(labels[k], quote=False)}</a></li>' for k in SERV_KEYS)
    serv += f'<li><a href="{r("machines", lang)}">{"Machines à prix fixe" if lang == "fr" else "Fixed-price machines"}</a></li>'
    serv += f'<li><a href="{r("agents", lang)}">{"Agents IA" if lang == "fr" else "AI agents"}</a></li>'
    serv += f'<li><a href="{r("test-gratuit", lang)}">{"Test gratuit (2 min)" if lang == "fr" else "Free check (2 min)"}</a></li>'
    serv += f'<li><a href="{r("demo-n8n", lang)}">{"Démo n8n (technique)" if lang == "fr" else "n8n demo (technical)"}</a></li>'
    serv += f'<li><a href="{r("waitlist", lang)}">{"Liste d’attente" if lang == "fr" else "Waitlist"}</a></li>'
    sect = "".join(f'<li><a href="{r(k, lang)}">{html.escape(FOOT_LABELS[lang][k], quote=False)}</a></li>' for k in ("sectors",) + SECTOR_KEYS + ("recruit",))
    recr = "".join(f'<li><a href="{r(k, lang)}">{html.escape(FOOT_LABELS[lang][k], quote=False)}</a></li>' for k in ("agent",) + RECRUIT_TASK_KEYS)
    recr += f'<li><a href="{r("demo", lang)}">{"Démo tri de CV" if lang == "fr" else "Resume screening demo"}</a></li>'
    comp = "".join(f'<li><a href="{r(k, lang)}">{html.escape(l, quote=False)}</a></li>' for k, l in NAV[lang] if k not in SERV_KEYS + ("demo", "sectors", "machines", "agents"))
    comp += f'<li><a href="{r("home", lang)}#contact">{u["home_contact"]}</a></li>'
    legal = f'<li><a href="{r("terms", lang)}">{u["terms"]}</a></li><li><a href="{r("privacy", lang)}">{u["privacy"]}</a></li>'
    legal += f'<li><a href="#preferences-cookies" data-consent-open>{u["cookies"]}</a></li>'
    return f"""<footer class="site-footer">
  <div class="footer-cols">
    <div><a class="brand" href="{r('home', lang)}"><span class="wordmark">rouages ia</span></a><p style="margin-top:12px;">{u['foot_tag']}</p><p style="margin-top:8px;"><a href="mailto:{EMAIL}">{EMAIL}</a></p><p style="margin-top:8px;"><a href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a> <a style="margin-left:14px;" href="{INSTAGRAM}" rel="me noopener" target="_blank">Instagram</a></p></div>
    <div><h2 class="ft-h">{u['services']}</h2><ul>{serv}</ul></div>
    <div><h2 class="ft-h">{u['sectors']}</h2><ul>{sect}</ul></div>
    <div><h2 class="ft-h">{u['recruiting']}</h2><ul>{recr}</ul></div>
    <div><h2 class="ft-h">{u['company']}</h2><ul>{comp}</ul></div>
    <div><h2 class="ft-h">{u['legal']}</h2><ul>{legal}</ul></div>
  </div>
  <div class="footer-bottom">© 2026 Rouages IA</div>
</footer>
<script>(function(){{var h=document.querySelector('.site-header'),b=h&&h.querySelector('.site-menu');if(!b)return;function o(v){{h.classList.toggle('menu-open',v);b.setAttribute('aria-expanded',v?'true':'false');}}b.addEventListener('click',function(){{o(!h.classList.contains('menu-open'));}});document.addEventListener('keydown',function(e){{if(e.key==='Escape')o(false);}});}})();</script>"""


def head_common(lang):
    return f"""<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0B0B0C">
<!-- Google Analytics : chargé seulement après consentement (Loi 25, Consent Mode v2) -->
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'}});</script>
<script src="/assets/consent.js" data-ga="{GA_ID}" defer></script>
<link rel="preload" href="/assets/fonts/funnel-display-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts.css?v=2">
<link rel="stylesheet" href="/assets/site.css?v=20261222w">
<script src="/assets/passage.js?v=1"></script>
<link rel="stylesheet" href="/assets/theme.css?v=20261223j">
<script>(function(C,A,L){{let p=function(a,ar){{a.q.push(ar);}};let d=C.document;C.Cal=C.Cal||function(){{let cal=C.Cal;let ar=arguments;if(!cal.loaded){{cal.ns={{}};cal.q=cal.q||[];d.head.appendChild(d.createElement("script")).src=A;cal.loaded=true;}}if(ar[0]===L){{const api=function(){{p(api,arguments);}};const namespace=ar[1];api.q=api.q||[];if(typeof namespace==="string"){{cal.ns[namespace]=cal.ns[namespace]||api;p(cal.ns[namespace],ar);p(cal,["initNamespace",namespace]);}}else p(cal,ar);return;}}p(cal,ar);}};}})(window,"https://app.cal.com/embed/embed.js","init");
Cal("init",{{origin:"https://cal.com"}});Cal("ui",{{styles:{{branding:{{brandColor:"#F3F1EC"}}}},hideEventTypeDetails:false,layout:"month_view"}});</script>"""


def faq_html(items, lang):
    out = ['<section class="block faq">']
    for q, a in items:
        out.append(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>")
    out.append("</section>")
    return "\n".join(out)


def cta_html(p, lang):
    if not p.get("cta_h"):
        return ""
    u = UI[lang]
    return f"""<section class="cta-band">
  <h2>{html.escape(p['cta_h'], quote=False)}</h2>
  <p>{html.escape(p['cta_p'], quote=False)}</p>
  <div class="actions">
    <a class="btn-primary" href="#" data-cal-link="{CAL_SLUG}" data-cal-config='{{"layout":"month_view"}}'>{u['book']}</a>
    <a class="btn-ghost" href="mailto:{EMAIL}">{u['write']} {EMAIL}</a>
  </div>
</section>"""


def render_page(key, lang, p):
    updated_html = ""
    if key in aeo_leads.LEADS:
        p = dict(p, lead=aeo_leads.LEADS[key][lang])
        label = "Mis à jour le" if lang == "fr" else "Updated"
        updated_html = f'\n  <p class="post-meta" style="margin-top:14px;"><time datetime="{aeo_leads.UPDATED}">{label} {fmt_date(aeo_leads.UPDATED, lang)}</time></p>'
    jsonld = [breadcrumb_jsonld(lang, key, p["crumb"])]
    if p.get("faq"):
        jsonld.append(faq_jsonld(p["faq"]))
    if key == "about":
        jsonld.append(org_jsonld())
    body = p["body"]
    rich = not (key == "machines" or key.startswith("m-") or key in LEGAL_KEYS)
    if rich:
        body = details.insert_journal(key, details.cards(key, body), lang)
    if key == "faq":
        body = details.faq_grouped(p["faq"], lang) + body
    elif p.get("faq") and key in PLUS_PAGES:
        faq_h = "Questions fréquentes" if lang == "fr" else "Frequently asked questions"
        body = body + faq_html(p["faq"], lang).replace('<section class="block faq">', f'<section class="block faq">\n<h2>{faq_h}</h2>', 1)
    elif p.get("faq"):
        body = faq_html(p["faq"], lang) + body
    in_sector = key in SECTOR_KEYS + ("recruit",)
    hub = (f'<a href="{r("sectors", lang)}">{"Secteurs" if lang == "fr" else "Industries"}</a> / ') if in_sector else ""
    if key in ("m-bilan", "m-demandes", "m-relances", "m-entretien"):
        hub = f'<a href="{r("machines", lang)}">{"Nos machines" if lang == "fr" else "Our machines"}</a> / '
    hero_cls = (" " + p["hero_class"]) if p.get("hero_class") else ""
    art = facts = ""
    if rich and key in details.HERO:
        art, hero_cls = details.hero(details.HERO[key]), hero_cls + " ph"
        facts = details.facts(key, lang)
        body += details.next_block(key, lang, r)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
{head_common(lang)}
{seo_block(key, lang, p['title'], p['desc'], jsonld)}
</head>
<body>
{header(lang, key, "sectors" if in_sector else key)}
<main id="contenu">
<div class="page-hero{hero_cls}">
  <nav class="crumbs" aria-label="{'Fil d’Ariane' if lang == 'fr' else 'Breadcrumb'}"><a href="{r('home', lang)}">{BREAD[lang]}</a> / {hub}<span>{html.escape(p['crumb'], quote=False)}</span></nav>
  <div class="eyebrow">{html.escape(p['eyebrow'], quote=False)}</div>
  <h1>{html.escape(p['h1'], quote=False)}</h1>
  <p class="lead">{html.escape(p['lead'], quote=False)}</p>{updated_html}{p.get('hero_extra', '')}{art}
</div>{facts}
{body}
{cta_html(p, lang)}
</main>
{footer(lang)}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------
def render_agents(lang):
    title, desc = agents_pages.META[lang]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
{head_common(lang)}
<link rel="stylesheet" href="/assets/agents.css?v={agents_pages.CSS_V}">
{seo_block("agents", lang, title, desc, [breadcrumb_jsonld(lang, "agents", "Agents IA" if lang == "fr" else "AI agents")])}
</head>
<body>
{header(lang, "agents")}
{agents_pages.main_html(lang, r("machines", lang))}
{footer(lang)}
</body>
</html>
"""


def fmt_date(d, lang):
    y, m, day = d.split("-")
    mois_fr = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    months_en = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    if lang == "fr":
        return f"{int(day)} {mois_fr[int(m) - 1]} {y}"
    return f"{months_en[int(m) - 1]} {int(day)}, {y}"


def page_shell(lang, key, current, title, desc, jsonld, crumbs, eyebrow, h1, lead, body, cta=None, og_type="website", art="page"):
    e = lambda t: html.escape(t, quote=False)
    crumb_html = " / ".join(f'<a href="{h}">{e(n)}</a>' if h else f"<span>{e(n)}</span>" for n, h in crumbs)
    seo = seo_block(key, lang, title, desc, jsonld)
    if og_type != "website":
        seo = seo.replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="{og_type}">')
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
{head_common(lang)}
{seo}
</head>
<body>
{header(lang, key, current)}
<main id="contenu">
<div class="page-hero ph">
  <nav class="crumbs" aria-label="{'Fil d’Ariane' if lang == 'fr' else 'Breadcrumb'}">{crumb_html}</nav>
  <div class="eyebrow">{e(eyebrow)}</div>
  <h1>{e(h1)}</h1>
  <p class="lead">{e(lead)}</p>{details.hero(art)}
</div>
{body}
{cta_html(cta, lang) if cta else ""}
</main>
{footer(lang)}
</body>
</html>
"""


def render_blog_index(lang):
    u = blog.BLOG_UI[lang]
    posts = sorted(blog.POSTS, key=lambda p: p["date"], reverse=True)
    cards = []
    for p in posts:
        c = p[lang]
        cards.append(f"""<article class="post-card">
  <p class="post-meta"><time datetime="{p['date']}">{fmt_date(p['date'], lang)}</time><span>{details.minutes(c['body'])} {details.T[lang]['min']}</span></p>
  {details.glyph(details.post_glyph(p['fr']['slug']))}
  <h2><a href="{r(p['key'], lang)}">{html.escape(c['h1'], quote=False)}</a></h2>
  <p>{html.escape(c['card'], quote=False)}</p>
  <a class="post-more" href="{r(p['key'], lang)}">{u['read']}</a>
</article>""")
    body = '<section class="block post-list">\n' + "\n".join(cards) + "\n</section>"
    jsonld = [breadcrumb_jsonld(lang, "blog", u["crumb"]),
              {"@context": "https://schema.org", "@type": "Blog", "name": u["h1"], "url": url(r("blog", lang)),
               "inLanguage": "fr-CA" if lang == "fr" else "en-CA",
               "publisher": {"@id": BASE + "/#organisation"}}]
    crumbs = [(BREAD[lang], r("home", lang)), (u["crumb"], None)]
    return page_shell(lang, "blog", "blog", u["index_title"], u["index_desc"], jsonld, crumbs,
                      u["eyebrow"], u["h1"], u["lead"], body, dict(cta_h=u["cta_h"], cta_p=u["cta_p"]))


def render_post(p, lang):
    u = blog.BLOG_UI[lang]
    c = p[lang]
    key = p["key"]
    jsonld = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": BREAD[lang], "item": url(r("home", lang))},
            {"@type": "ListItem", "position": 2, "name": u["crumb"], "item": url(r("blog", lang))},
            {"@type": "ListItem", "position": 3, "name": c["h1"], "item": url(r(key, lang))}]},
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": c["h1"], "description": c["desc"],
         "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
         "inLanguage": "fr-CA" if lang == "fr" else "en-CA", "mainEntityOfPage": url(r(key, lang)),
         "image": OG_IMAGE, "author": FOUNDER,
         "publisher": {"@id": BASE + "/#organisation"}},
    ]
    by = "Par" if lang == "fr" else "By"
    about = r("about", lang)
    upd = ""
    if p.get("updated") and p["updated"] != p["date"]:
        upd_label = "Mis à jour le" if lang == "fr" else "Updated"
        upd = f' · {upd_label} <time datetime="{p["updated"]}">{fmt_date(p["updated"], lang)}</time>'
    meta = (f'<p class="post-meta"><time datetime="{p["date"]}">{u["published"]} {fmt_date(p["date"], lang)}</time>{upd}'
            f' · {by} <a href="{about}" rel="author">Yassine Marouazi</a></p>')
    src = "".join(f'<li><a href="{h}" rel="noopener">{html.escape(t, quote=False)}</a></li>' for t, h in c.get("sources", []))
    sources = f'<section class="block prose"><h2>{u["sources"]}</h2><ul>{src}</ul></section>' if src else ""
    legal = f'<div class="notice">{html.escape(c.get("legal", u["legal"]), quote=False)}</div>' if c.get("sources") else ""
    text, toc = details.toc(c["body"], lang)
    meta = meta.replace("</p>", f' · {details.minutes(c["body"])} {details.T[lang]["min"]}</p>')
    order = sorted(blog.POSTS, key=lambda x: x["date"], reverse=True)
    at = order.index(p)
    after = [order[(at + n) % len(order)] for n in (1, 2, 3)]
    more = details.related([(r(q["key"], lang), q[lang]["h1"], q[lang]["card"], details.post_glyph(q["fr"]["slug"])) for q in after])
    more = f'<section class="block next"><h2>{details.T[lang]["next"]}</h2><ul class="next-list">{more}</ul></section>'
    body = (f'<div class="block post-top">{meta}{legal}</div>\n<div class="post-cols">{toc}<div class="post-body">{text}</div></div>\n'
            f'{sources}\n{more}')
    crumbs = [(BREAD[lang], r("home", lang)), (u["crumb"], r("blog", lang)), (c["h1"], None)]
    return page_shell(lang, key, "blog", c["title"], c["desc"], jsonld, crumbs, u["eyebrow"], c["h1"], c["lead"],
                      body, dict(cta_h=u["cta_h"], cta_p=u["cta_p"]), og_type="article",
                      art=details.post_glyph(p["fr"]["slug"]))


def render_404():
    # Page d'erreur volontairement minimale : pas d'en-tête de site, pas de pied de page.
    return """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Page introuvable | Rouages IA</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta name="theme-color" content="#0B0B0C">
<link rel="stylesheet" href="/assets/fonts.css?v=2">
<style>
*{margin:0;padding:0;box-sizing:border-box;}
html,body{height:100%;}
body{background:#0B0B0C;color:#F3F1EC;font-family:'Funnel Sans',system-ui,sans-serif;display:flex;align-items:center;justify-content:center;padding:24px;text-align:center;-webkit-font-smoothing:antialiased;}
main{max-width:560px;}
.code{font-family:'Funnel Display',sans-serif;font-weight:800;font-size:clamp(96px,22vw,180px);line-height:.9;letter-spacing:-0.04em;}
h1{font-family:'Funnel Display',sans-serif;font-weight:800;font-size:clamp(24px,4vw,34px);line-height:1.1;margin-top:18px;}
p{font-size:17px;color:#A3A09A;margin-top:12px;}
a{display:inline-block;margin-top:28px;background:#F3F1EC;color:#0B0B0C;font-weight:700;padding:15px 24px;border-radius:12px;text-decoration:none;}
a:hover{background:#F3F1EC;color:#0B0B0C;}
a:focus-visible{outline:3px solid #F3F1EC;outline-offset:3px;}
.en{margin-top:36px;font-size:15px;}
</style>
</head>
<body>
<main>
  <div class="code" aria-hidden="true">404</div>
  <h1>Cette page n'existe pas.</h1>
  <p>Le lien est peut-être ancien ou mal écrit.</p>
  <a href="/">Retour à l'accueil</a>
  <p class="en" lang="en">Page not found.</p>
</main>
</body>
</html>
"""


def write(rel, content):
    # Le deux-points et le point-virgule ne passent jamais seuls à la ligne dans un titre
    content = re.sub(r"(<h[1-3][^>]*>)(.*?)(</h[1-3]>)",
                     lambda m: m.group(1) + re.sub(r" ([:;»])", "\u00a0\\1", m.group(2)) + m.group(3), content, flags=re.S)
    dest = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(content)


# ---------------------------------------------------------------------------
# 4. Sitemap et robots
# ---------------------------------------------------------------------------
# Dates réelles des articles (lastmod seulement là où on la connaît)
POST_DATES = {p["key"]: p.get("updated", p["date"]) for p in blog.POSTS}
POST_DATES.update({k: aeo_leads.UPDATED for k in aeo_leads.LEADS if k in ROUTES and k not in POST_DATES})


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for key, (fr, en, *_rest) in ROUTES.items():
        if key in NOINDEX:
            continue
        for loc in (fr, en):
            out.append("  <url>")
            out.append(f"    <loc>{url(loc)}</loc>")
            if key in POST_DATES:
                out.append(f"    <lastmod>{POST_DATES[key]}</lastmod>")
            out.append(f'    <xhtml:link rel="alternate" hreflang="fr-CA" href="{url(fr)}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="en-CA" href="{url(en)}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url(fr)}"/>')
            out.append("  </url>")
    out.append("</urlset>")
    write("sitemap.xml", "\n".join(out) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")


def main():
    for key, (_fr, _en, _ff, _ef, typ) in ROUTES.items():
        if typ == "existing":
            fr_src = patch_fr_existing(key)
            translate_existing(key, fr_src)
        elif typ == "legal":
            patch_fr_existing(key)
            write(ROUTES[key][3], render_page(key, "en", pages_en.PAGES[LEGAL_KEYS[key]]))
        elif typ in ("blog", "post"):
            continue  # générés plus bas
        elif typ == "agents":
            for i, lang in enumerate(("fr", "en")):
                write(ROUTES[key][2 + i], render_agents(lang))
        elif typ == "content":
            fr_slug, en_slug = CONTENT_KEYS[key]
            write(ROUTES[key][2], render_page(key, "fr", pages_fr.PAGES[fr_slug]))
            write(ROUTES[key][3], render_page(key, "en", pages_en.PAGES[en_slug]))
    for lang in ("fr", "en"):
        write(ROUTES["blog"][2 if lang == "fr" else 3], render_blog_index(lang))
        for p in blog.POSTS:
            write(ROUTES[p["key"]][2 if lang == "fr" else 3], render_post(p, lang))
    write("404.html", render_404())
    sitemap()
    print("OK :", len(ROUTES) * 2, "URL dans le sitemap")


if __name__ == "__main__":
    main()
