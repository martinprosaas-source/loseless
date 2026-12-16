"""Génère le site publié (racine du dépôt) à partir des pages de travail de etapes/propositions/.

Usage : python3 tools/publier.py

1. Relance les 3 générateurs anglais (accueil, réservation, pages légales).
2. Copie chaque page à son adresse publique, avec des liens propres (/reserver, /en/privacy…)
   et des chemins absolus (/assets, /vendor, /commun).
3. Remplace l'en-tête de référencement (titre, description, canonique, hreflang, aperçu de partage,
   données structurées) par celui réglé ci-dessous : TOUT LE RÉFÉRENCEMENT SE RÈGLE ICI.
4. Écrit sitemap.xml et robots.txt.

Les fichiers publiés sont générés : ne jamais les modifier à la main, modifier la source puis relancer.
Ce qui est servi par Vercel est réglé dans .vercelignore (liste blanche).
"""
import datetime
import html
import json
import pathlib
import re
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
SRC = RACINE / 'etapes' / 'propositions'
SITE = 'https://www.loseless.agency'

# source → (fichier publié, adresse publique)
PAGES = {
    'agence.html':              ('index.html',            '/'),
    'agence-en.html':           ('en/index.html',         '/en'),
    'reserver.html':            ('reserver.html',         '/reserver'),
    'reserver-en.html':         ('en/reserver.html',      '/en/reserver'),
    'mentions-legales.html':    ('mentions-legales.html', '/mentions-legales'),
    'mentions-legales-en.html': ('en/legal-notice.html',  '/en/legal-notice'),
    'confidentialite.html':     ('confidentialite.html',  '/confidentialite'),
    'confidentialite-en.html':  ('en/privacy.html',       '/en/privacy'),
}
PAGE_404 = ('introuvable.html', '404.html')
# Paires de langues (français, anglais)
PAIRES = [('agence.html', 'agence-en.html'), ('reserver.html', 'reserver-en.html'),
          ('mentions-legales.html', 'mentions-legales-en.html'), ('confidentialite.html', 'confidentialite-en.html')]
COMMUN = ['nav.css', 'nav.js', 'pied.css', 'pied.js', 'legal.css']

# Titre (≈ 60 caractères max) et description (≈ 155 max) affichés par Google et dans les aperçus de partage
SEO = {
    'agence.html': ("Loseless · Agence d'affiliation clé en main pour créateurs",
                    "Partenaire Affiliate Consulting. Votre audience s'abonne à Base44, Shopify, Xero ou Revolut, "
                    "on s'occupe de tout et vous touchez une commission sur chaque abonnement."),
    'agence-en.html': ("Loseless · Done-for-you affiliate agency for creators",
                       "Affiliate Consulting partner. Your audience subscribes to Base44, Shopify, Xero or Revolut, "
                       "we handle everything and you earn a commission on every subscription."),
    'reserver.html': ("Être contacté · Loseless",
                      "Laissez vos infos, on vous écrit sur WhatsApp. On regarde vos chiffres ensemble "
                      "et on vous dit franchement si ça peut marcher."),
    'reserver-en.html': ("Get in touch · Loseless",
                         "Leave your details and we’ll message you on WhatsApp. We go over your numbers together "
                         "and tell you straight whether it can work."),
    'mentions-legales.html': ("Mentions légales · Loseless",
                              "Mentions légales du site Loseless : éditeur, hébergement, propriété intellectuelle."),
    'mentions-legales-en.html': ("Legal notice · Loseless",
                                 "Loseless legal notice: publisher, hosting, intellectual property."),
    'confidentialite.html': ("Politique de confidentialité · Loseless",
                             "Ce que Loseless fait des informations laissées sur le site : données collectées, usage, "
                             "durée de conservation et vos droits."),
    'confidentialite-en.html': ("Privacy policy · Loseless",
                                "What Loseless does with the information you leave on the site: data collected, use, "
                                "retention and your rights."),
}
IMAGE = {'fr': ('/assets/partage/loseless-fr.png', "Loseless : les plus grands logiciels, vendus à votre audience. Vous encaissez."),
         'en': ('/assets/partage/loseless-en.png', "Loseless: the software everyone uses, sold to your audience. You get paid.")}


def url(adresse):
    return SITE + adresse


def lien(m):
    """agence.html → /, reserver-en.html#x → /en/reserver#x…"""
    fichier = m.group(1)
    return PAGES[fichier][1] if fichier in PAGES else m.group(0)


def sans_notes(s):
    """Retire les notes internes (restent dans les sources, jamais dans le site publié)."""
    s = re.sub(r'[ \t]*<!-- \[À COMPLÉTER\].*?-->\n?', '', s, flags=re.S)
    s = re.sub(r'[ \t]*// à valider par Martin', '', s)
    return s.replace('// ============ À COMPLÉTER : vrais éléments ============', '// ============ RÉGLAGES ============')


def chemins(s):
    s = s.replace('../../', '/')
    s = re.sub(r'(?<![\w/.-])((?:agence|reserver|mentions-legales|confidentialite)(?:-en)?\.html)', lien, s)
    s = re.sub(r'(href|src)="(nav|pied|legal)\.(css|js)"', r'\1="/commun/\2.\3"', s)
    return s


def texte(fragment):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', fragment))).strip()


def donnees_structurees(src, s, lang):
    org = {'@type': 'Organization', '@id': url('/#organisation'), 'name': 'Loseless', 'legalName': 'Loseless LLC',
           'url': url('/'), 'logo': url('/assets/logo/loseless-symbole-512.png'), 'email': 'contact@loseless.agency',
           'address': {'@type': 'PostalAddress', 'streetAddress': '209 Mountain Road Pl NE, Ste R', 'addressLocality': 'Albuquerque',
                       'addressRegion': 'NM', 'postalCode': '87110', 'addressCountry': 'US'}}
    graphe = [org, {'@type': 'WebSite', '@id': url('/#site'), 'name': 'Loseless', 'url': url('/'),
                    'inLanguage': ['fr', 'en'], 'publisher': {'@id': url('/#organisation')}}]
    faq = re.findall(r'<summary>(.*?)<i></i></summary><div class="rep">(.*?)</div></details>', s, re.S)
    if faq:
        graphe.append({'@type': 'FAQPage', '@id': url(PAGES[src][1]) + '#faq', 'inLanguage': lang,
                       'mainEntity': [{'@type': 'Question', 'name': texte(q),
                                       'acceptedAnswer': {'@type': 'Answer', 'text': texte(r)}} for q, r in faq]})
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graphe}, ensure_ascii=False) + '</script>'


def entete(src, s):
    fr, en = next(p for p in PAIRES if src in p)
    lang = 'en' if src == en else 'fr'
    titre, desc = SEO[src]
    image, alt = IMAGE[lang]
    def a(v, attr=True):
        v = html.escape(v, quote=False)
        return v.replace('"', '&quot;') if attr else v
    lignes = [
        f'<title>{a(titre, False)}</title>',
        f'<meta name="description" content="{a(desc)}">',
        f'<link rel="canonical" href="{url(PAGES[src][1])}">',
        f'<link rel="alternate" hreflang="fr" href="{url(PAGES[fr][1])}"><link rel="alternate" hreflang="en" href="{url(PAGES[en][1])}">'
        f'<link rel="alternate" hreflang="x-default" href="{url(PAGES[fr][1])}">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<meta name="theme-color" content="#F4F2EE">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<meta property="og:type" content="website"><meta property="og:site_name" content="Loseless">',
        f'<meta property="og:locale" content="{"en_US" if lang == "en" else "fr_FR"}"><meta property="og:locale:alternate" content="{"fr_FR" if lang == "en" else "en_US"}">',
        f'<meta property="og:url" content="{url(PAGES[src][1])}">',
        f'<meta property="og:title" content="{a(titre)}"><meta property="og:description" content="{a(desc)}">',
        f'<meta property="og:image" content="{url(image)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        f'<meta property="og:image:alt" content="{a(alt)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{a(titre)}"><meta name="twitter:description" content="{a(desc)}"><meta name="twitter:image" content="{url(image)}">',
    ]
    if src in ('agence.html', 'agence-en.html'):
        lignes.append(donnees_structurees(src, s, lang))
    return '\n'.join(lignes)


def remplacer_une_fois(motif, rempl, s, nom, flags=0):
    s2, n = re.subn(motif, lambda m: rempl, s, count=1, flags=flags)
    if n != 1:
        sys.exit(f'{nom} : « {motif} » introuvable dans l\'en-tête, rien n\'a été publié.')
    return s2


def bandeau(src):
    return f'<!-- Généré par tools/publier.py depuis etapes/propositions/{src} : ne pas modifier ce fichier, modifier la source puis relancer. -->'


def main():
    for script in ('build_agence_en.py', 'build_reserver_en.py', 'build_legal_en.py'):
        r = subprocess.run([sys.executable, str(RACINE / 'tools' / script)])
        if r.returncode:
            sys.exit(f'{script} a échoué, rien n\'a été publié.')

    sorties = {}
    for src, (out, _) in PAGES.items():
        s = (SRC / src).read_text(encoding='utf-8')
        s = remplacer_une_fois(r'<link rel="icon"[^>]*>\n', '', s, src)
        s = remplacer_une_fois(r'<link rel="alternate" hreflang[^\n]*\n', '', s, src)
        s = remplacer_une_fois(r'<title>.*?</title>\n<meta name="description"[^>]*>', entete(src, s), s, src, re.S)
        s = chemins(sans_notes(s)).replace('<!doctype html>', '<!doctype html>\n' + bandeau(src), 1)
        sorties[out] = s

    src404, out404 = PAGE_404
    s = (SRC / src404).read_text(encoding='utf-8')
    s = s.replace('<link rel="icon" href="../../favicon.svg">', '<link rel="icon" href="/favicon.svg" type="image/svg+xml">')
    sorties[out404] = chemins(s).replace('<!doctype html>', '<!doctype html>\n' + bandeau(src404), 1)

    for nom in COMMUN:
        s = chemins((SRC / nom).read_text(encoding='utf-8'))
        sorties['commun/' + nom] = s

    for out, s in sorties.items():
        f = RACINE / out
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(s, encoding='utf-8')

    # Plan du site, avec les versions de langue de chaque page
    blocs = []
    for fr, en in PAIRES:
        for src in (fr, en):
            jour = datetime.date.fromtimestamp((SRC / fr).stat().st_mtime).isoformat()
            alt = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{url(PAGES[p][1])}"/>'
                          for h, p in (('fr', fr), ('en', en), ('x-default', fr)))
            blocs.append(f'  <url>\n    <loc>{url(PAGES[src][1])}</loc>\n    <lastmod>{jour}</lastmod>{alt}\n  </url>')
    (RACINE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                        + '\n'.join(blocs) + '\n</urlset>\n', encoding='utf-8')
    (RACINE / 'robots.txt').write_text('User-agent: *\nAllow: /\n# Outil interne\nDisallow: /app$\nDisallow: /app/\n\n'
                                       f'Sitemap: {url("/sitemap.xml")}\n', encoding='utf-8')
    print('Publié :', ', '.join(sorted(sorties)) + ', sitemap.xml, robots.txt')


if __name__ == '__main__':
    main()
