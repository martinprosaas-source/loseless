"""Génère les pages légales anglaises (US) à partir des pages françaises.

Usage : python3 tools/build_legal_en.py
  mentions-legales.html → mentions-legales-en.html
  confidentialite.html  → confidentialite-en.html
Même principe que build_agence_en.py : s'arrête si un texte français n'est plus trouvé.
"""
import pathlib
import sys

DIR = pathlib.Path(__file__).resolve().parent.parent / 'etapes' / 'propositions'

COMMUN = [
    ('<html lang="fr">', '<html lang="en">'),
    ('href="agence.html" aria-label="Loseless, accueil"', 'href="agence-en.html" aria-label="Loseless, home"'),
    ('<a class="h-retour" href="agence.html">← Retour au site</a>', '<a class="h-retour" href="agence-en.html">← Back to site</a>'),
    ('<p class="sur-titre">Informations légales</p>', '<p class="sur-titre">Legal</p>'),
    ('<p class="maj">Mise à jour le 14 décembre 2026</p>', '<p class="maj">Last updated December 14, 2026</p>'),
    ('<li><a href="mentions-legales.html"', '<li><a href="mentions-legales-en.html"'),
    ('<li><a href="confidentialite.html"', '<li><a href="confidentialite-en.html"'),
    ('>Mentions légales</a></li>', '>Legal notice</a></li>'),
    ('>Politique de confidentialité</a></li>', '>Privacy policy</a></li>'),
]

MENTIONS = [
    ('<title>Loseless · Mentions légales</title>', '<title>Loseless · Legal notice</title>'),
    ('content="Mentions légales du site Loseless : éditeur, hébergement, propriété intellectuelle."',
     'content="Loseless legal notice: publisher, hosting, intellectual property."'),
    ('<a class="h-langue" href="mentions-legales-en.html" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="h-langue" href="mentions-legales.html" hreflang="fr" lang="fr" aria-label="Version française">FR</a>'),
    ('<h1>Mentions légales</h1>', '<h1>Legal notice</h1>'),
    ('<h2>Éditeur du site</h2>', '<h2>Site publisher</h2>'),
    ('<dt>Société</dt>', '<dt>Company</dt>'),
    ('<dt>Forme</dt><dd>Limited Liability Company immatriculée dans l\'État du Nouveau-Mexique (États-Unis)</dd>',
     '<dt>Entity</dt><dd>Limited Liability Company registered in the State of New Mexico (USA)</dd>'),
    ('<dt>Siège</dt><dd>209 Mountain Road Pl NE, Ste R, Albuquerque, NM 87110, États-Unis</dd>',
     '<dt>Registered office</dt><dd>209 Mountain Road Pl NE, Ste R, Albuquerque, NM 87110, USA</dd>'),
    ('<dt>Gérants</dt><dd>Martin Chevalier et Hugo Desesquelle</dd>', '<dt>Managing members</dt><dd>Martin Chevalier and Hugo Desesquelle</dd>'),
    ('<dt>Direction de la publication</dt><dd>Martin Chevalier et Hugo Desesquelle</dd>',
     '<dt>Publication directors</dt><dd>Martin Chevalier and Hugo Desesquelle</dd>'),
    ('<h2>Hébergement</h2>', '<h2>Hosting</h2>'),
    ('<dt>Hébergeur</dt>', '<dt>Host</dt>'),
    ('<dt>Adresse</dt><dd>440 N Barranca Ave #4133, Covina, CA 91723, États-Unis</dd>', '<dt>Address</dt><dd>440 N Barranca Ave #4133, Covina, CA 91723, USA</dd>'),
    ('<dt>Site</dt><dd><a href="https://vercel.com"', '<dt>Website</dt><dd><a href="https://vercel.com"'),
    ('<h2>Propriété intellectuelle</h2>', '<h2>Intellectual property</h2>'),
    ('<p>Les textes, visuels et le logo Loseless présents sur ce site appartiennent à Loseless LLC. Toute reproduction, même partielle, sans notre accord écrit est interdite.</p>',
     '<p>The text, visuals and Loseless logo on this site belong to Loseless LLC. Any reproduction, even partial, without our written consent is prohibited.</p>'),
    ('<p>Les noms et logos d\'Affiliate Consulting, Base44, Shopify, Xero, Revolut et Wix appartiennent à leurs titulaires respectifs. Ils sont cités pour présenter notre partenaire et les logiciels proposés dans le cadre de programmes d\'affiliation. Les photos de la section consacrée à Affiliate Consulting proviennent d\'Affiliate Consulting.</p>',
     '<p>The names and logos of Affiliate Consulting, Base44, Shopify, Xero, Revolut and Wix belong to their respective owners. They are mentioned to present our partner and the software offered through affiliate programs. The photos in the Affiliate Consulting section come from Affiliate Consulting.</p>'),
    ('<h2>Résultats présentés</h2>', '<h2>Results shown</h2>'),
    ('<p>Les montants indiqués sur ce site correspondent aux ventes générées pour nos clients sur la période mentionnée. Ce sont des résultats passés&nbsp;: ils dépendent de chaque audience et ne constituent pas une garantie de résultats futurs.</p>',
     '<p>The amounts shown on this site are sales generated for our clients over the period stated. They are past results: they depend on each audience and are no guarantee of future results.</p>'),
    ('<p>Les chiffres d\'Affiliate Consulting sont ceux publiés par Affiliate Consulting.</p>', '<p>Affiliate Consulting’s figures are those published by Affiliate Consulting.</p>'),
    ('<h2>Données personnelles</h2>', '<h2>Personal data</h2>'),
    ('<p>Les informations que vous nous transmettez via le formulaire «&nbsp;Être contacté&nbsp;» sont traitées par Loseless LLC. Le détail (données collectées, durée de conservation, vos droits) figure dans notre <a href="confidentialite.html">politique de confidentialité</a>.</p>',
     '<p>The information you send us through the “Get in touch” form is processed by Loseless LLC. The details (data collected, retention period, your rights) are in our <a href="confidentialite-en.html">privacy policy</a>.</p>'),
    ('<h2>Nous contacter</h2>', '<h2>Contact us</h2>'),
    ('<p>Pour toute question sur ce site&nbsp;: <a href="mailto:contact@loseless.agency">contact@loseless.agency</a>.</p>',
     '<p>For any question about this site: <a href="mailto:contact@loseless.agency">contact@loseless.agency</a>.</p>'),
]

CONFIDENTIALITE = [
    ('<title>Loseless · Politique de confidentialité</title>', '<title>Loseless · Privacy policy</title>'),
    ('content="Comment Loseless traite les informations transmises via le formulaire : données collectées, finalités, durée de conservation et vos droits."',
     'content="How Loseless handles the information sent through its form: data collected, purposes, retention and your rights."'),
    ('<a class="h-langue" href="confidentialite-en.html" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="h-langue" href="confidentialite.html" hreflang="fr" lang="fr" aria-label="Version française">FR</a>'),
    ('<h1>Politique de confidentialité</h1>', '<h1>Privacy policy</h1>'),
    ('<h2>Qui est responsable de vos données</h2>', '<h2>Who is responsible for your data</h2>'),
    ('<p><strong>Loseless LLC</strong>, 209 Mountain Road Pl NE, Ste R, Albuquerque, NM 87110, États-Unis. Pour toute question sur vos données&nbsp;: <a href="mailto:contact@loseless.agency">contact@loseless.agency</a>.</p>',
     '<p><strong>Loseless LLC</strong>, 209 Mountain Road Pl NE, Ste R, Albuquerque, NM 87110, USA. For any question about your data: <a href="mailto:contact@loseless.agency">contact@loseless.agency</a>.</p>'),
    ('<h2>Ce que nous collectons</h2>', '<h2>What we collect</h2>'),
    ('<p>Quand vous remplissez le formulaire «&nbsp;Être contacté&nbsp;»&nbsp;:</p>', '<p>When you fill out the “Get in touch” form:</p>'),
    ('<li>votre nom, votre email et votre numéro WhatsApp&nbsp;;</li>', '<li>your name, email and WhatsApp number;</li>'),
    ('<li>votre compte Instagram ou votre site&nbsp;;</li>', '<li>your Instagram account or website;</li>'),
    ('<li>votre niche, la taille de votre audience, votre chiffre d\'affaires mensuel et votre nombre de leads par mois, par tranches&nbsp;;</li>',
     '<li>your niche, audience size, monthly revenue and leads per month, as ranges;</li>'),
    ('<li>le message que vous ajoutez, si vous en écrivez un.</li>', '<li>the message you add, if you write one.</li>'),
    ('<p>Nous enregistrons aussi la langue de la page, la page d\'où vous arrivez et, si vous venez d\'un lien publicitaire, les paramètres de ce lien (utm). Si vous choisissez un créneau dans l\'agenda, les informations saisies dans Cal.com nous sont transmises.</p>',
     '<p>We also record the page language, the page you came from and, if you came from an ad link, that link’s parameters (utm). If you pick a time in the calendar, the information you enter in Cal.com is sent to us.</p>'),
    ('<p>Ce site n\'utilise ni cookies publicitaires ni outil de mesure d\'audience.</p>', '<p>This site uses no advertising cookies and no analytics tools.</p>'),
    ('<h2>Pourquoi nous les utilisons</h2>', '<h2>Why we use it</h2>'),
    ('<li>vous recontacter sur WhatsApp au sujet de votre demande, puis caler un appel&nbsp;;</li>', '<li>to get back to you on WhatsApp about your request, then set up a call;</li>'),
    ('<li>préparer cet échange, en connaissant déjà vos chiffres&nbsp;;</li>', '<li>to prepare that conversation, already knowing your numbers;</li>'),
    ('<li>vous proposer nos services si votre projet s\'y prête.</li>', '<li>to offer you our services if your project is a fit.</li>'),
    ('<p>Ces traitements reposent sur les mesures précontractuelles prises à votre demande et sur notre intérêt légitime à donner suite aux demandes que nous recevons. Nous ne vendons ni ne louons vos données.</p>',
     '<p>This processing is based on steps taken at your request before entering into a contract, and on our legitimate interest in following up on the requests we receive. We never sell or rent your data.</p>'),
    ('<h2>Qui y a accès</h2>', '<h2>Who has access</h2>'),
    ('<p>Seule l\'équipe Loseless consulte vos réponses. Nous utilisons quelques prestataires techniques, qui ne les traitent que pour nous rendre leur service&nbsp;:</p>',
     '<p>Only the Loseless team looks at your answers. We use a few technical providers, who process them only to provide their service to us:</p>'),
    ('<li><strong>Google</strong>&nbsp;: enregistrement des demandes dans Google Sheets et email de notification à l\'équipe, chargement des polices du site&nbsp;;</li>',
     '<li><strong>Google</strong>: storing requests in Google Sheets, notification emails to the team, and loading the site’s fonts;</li>'),
    ('<li><strong>Vercel</strong>&nbsp;: hébergement du site&nbsp;;</li>', '<li><strong>Vercel</strong>: website hosting;</li>'),
    ('<li><strong>Cal.com</strong>&nbsp;: agenda, seulement si vous l\'utilisez&nbsp;;</li>', '<li><strong>Cal.com</strong>: scheduling, only if you use the calendar;</li>'),
    ('<li><strong>WhatsApp</strong> (Meta)&nbsp;: nos échanges avec vous.</li>', '<li><strong>WhatsApp</strong> (Meta): our conversations with you.</li>'),
    ('<h2>Transferts hors de l\'Union européenne</h2>', '<h2>Transfers outside the European Union</h2>'),
    ('<p>Loseless LLC et ces prestataires sont situés aux États-Unis. Ces transferts s\'appuient sur les garanties prévues par le RGPD, comme le cadre de protection des données UE–États-Unis (Data Privacy Framework) ou les clauses contractuelles types de la Commission européenne.</p>',
     '<p>Loseless LLC and these providers are based in the United States. These transfers rely on the safeguards provided for by the GDPR, such as the EU–U.S. Data Privacy Framework or the European Commission’s standard contractual clauses.</p>'),
    ('<h2>Combien de temps nous les gardons</h2>', '<h2>How long we keep it</h2>'),
    ('<p>Trois ans après notre dernier échange, puis elles sont supprimées. Si vous devenez client, nous les gardons le temps de notre collaboration, puis pendant la durée exigée par nos obligations comptables.</p>',
     '<p>Three years after our last exchange, after which it is deleted. If you become a client, we keep it for the length of our work together, then for as long as our accounting obligations require.</p>'),
    ('<h2>Vos droits</h2>', '<h2>Your rights</h2>'),
    ('<p>Vous pouvez à tout moment accéder à vos données, les corriger, les faire supprimer, en obtenir une copie, limiter leur utilisation ou vous opposer à ce que nous vous recontactions. Écrivez-nous à <a href="mailto:contact@loseless.agency">contact@loseless.agency</a>&nbsp;: nous répondons sous un mois.</p>',
     '<p>At any time, you can access your data, correct it, have it deleted, get a copy, restrict its use or object to us contacting you again. Email us at <a href="mailto:contact@loseless.agency">contact@loseless.agency</a>: we reply within one month.</p>'),
    ('<p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez saisir l\'autorité de protection des données de votre pays, en France la <a href="https://www.cnil.fr" target="_blank" rel="noopener">CNIL</a>.</p>',
     '<p>If you believe your rights are not being respected, you can file a complaint with your country’s data protection authority (in France, the <a href="https://www.cnil.fr" target="_blank" rel="noopener">CNIL</a>).</p>'),
    ('<h2>Sécurité</h2>', '<h2>Security</h2>'),
    ('<p>L\'accès à vos réponses est limité aux membres de l\'équipe qui en ont besoin, sur des comptes protégés.</p>',
     '<p>Access to your answers is limited to the team members who need it, on secured accounts.</p>'),
    ('<h2>Modifications</h2>', '<h2>Changes</h2>'),
    ('<p>Nous pouvons mettre à jour cette politique. La date de mise à jour en haut de page indique la dernière version.</p>',
     '<p>We may update this policy. The date at the top of the page shows the latest version.</p>'),
]


def traduire(src, out, paires):
    s = (DIR / src).read_text(encoding='utf-8')
    manquants = [fr for fr, _ in paires if fr not in s]
    if manquants:
        print(src, ': textes français introuvables (mettre à jour les paires) :')
        for m in manquants:
            print('  -', m[:120])
        sys.exit(1)
    for fr, en in paires:
        s = s.replace(fr, en)
    (DIR / out).write_text(s, encoding='utf-8')
    print('OK :', out)


if __name__ == '__main__':
    traduire('mentions-legales.html', 'mentions-legales-en.html', MENTIONS + COMMUN)
    traduire('confidentialite.html', 'confidentialite-en.html', CONFIDENTIALITE + COMMUN)
