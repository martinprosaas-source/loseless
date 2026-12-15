"""Génère etapes/propositions/agence-en.html (anglais US) à partir de agence.html.

Usage : python3 tools/build_agence_en.py

Chaque paire (français, anglais) doit être trouvée dans la page française :
si un texte français a changé, le script s'arrête et indique lequel.
Il faut alors mettre à jour la paire, puis relancer.
Le pied de page (pied.js) choisit sa langue tout seul selon <html lang>.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'etapes' / 'propositions' / 'agence.html'
OUT = ROOT / 'etapes' / 'propositions' / 'agence-en.html'

PAIRS = [
    # --- head, en-tête
    ('<html lang="fr">', '<html lang="en">'),
    ('<title>Loseless · Les plus grands logiciels, vendus à votre audience</title>',
     '<title>Loseless · The software everyone uses, sold to your audience</title>'),
    ('content="Partenaire Affiliate Consulting, agence d\'affiliation clé en main. Votre audience reçoit une formation offerte et s\'abonne au logiciel (Base44, Shopify, Xero, Revolut). À chaque abonnement, vous touchez une commission."',
     'content="Affiliate Consulting partner and done-for-you affiliate agency. Your audience gets a free course and subscribes to the software (Base44, Shopify, Xero, Revolut). You earn a commission on every subscription."'),
    ('aria-label="Loseless, accueil"', 'aria-label="Loseless, home"'),
    ('aria-label="Navigation principale"', 'aria-label="Main navigation"'),
    ('<a href="#partenaire">Partenaire</a>', '<a href="#partenaire">Partner</a>'),
    ('>Comment ça marche</a>', '>How it works</a>'),
    ('>Le modèle</a>', '>The model</a>'),
    ('>La preuve</a>', '>Proof</a>'),
    ('<a class="h-langue" href="agence-en.html" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="h-langue" href="agence.html" hreflang="fr" lang="fr" aria-label="Version française">FR</a>'),
    ('href="reserver.html"', 'href="reserver-en.html"'),
    ('<span>Être contacté</span><span aria-hidden="true">Être contacté</span>',
     '<span>Get in touch</span><span aria-hidden="true">Get in touch</span>'),

    # --- 1 · héros
    ('<h1 class="dec h-long">Les plus grands logiciels. <span class="ligne">Vendus à votre audience.</span> <span class="acc">Vous encaissez.</span></h1>',
     '<h1 class="dec h-long h-en">The software everyone uses. <span class="ligne">Sold to your audience.</span> <span class="acc">You get paid.</span></h1>'),
    ('<p class="sur-titre apparait">Partenaire Affiliate Consulting · Agence d\'affiliation clé en main</p>',
     '<p class="sur-titre apparait">Affiliate Consulting partner · <span class="nw">Done-for-you</span> affiliate agency</p>'),
    ('<p class="promesse">Votre audience reçoit une formation offerte et s\'abonne au logiciel partenaire. On s\'occupe de tout, <strong>vous touchez une commission sur chaque abonnement</strong>.</p>',
     '<p class="promesse">Your audience gets a free course and subscribes to the partner software. We handle everything, and <strong>you earn a commission on every subscription</strong>.</p>'),
    ('<p class="preuve-h"><b>+450K$</b>générés pour nos clients depuis septembre</p>',
     '<p class="preuve-h"><b>$450K+</b>generated for our clients since September</p>'),

    # --- 2 · bande partenaires, ruban
    ('aria-label="Nos partenaires et nos clients"', 'aria-label="Our partners and clients"'),
    ('<p class="pt-lib">En partenariat avec</p>', '<p class="pt-lib">In partnership with</p>'),
    ('<p class="ruban-lib">Ils nous ont confié leur audience</p>',
     '<p class="ruban-lib">They trusted us with their audience</p>'),

    # --- Affiliate Consulting
    ('<p class="ac-lib apparait">Notre partenaire</p>', '<p class="ac-lib apparait">Our partner</p>'),
    ('La firme qui relie les créateurs aux logiciels que tout le monde utilise&nbsp;: Shopify, Wix, Base44, Xero, Revolut. Des accords directs avec les marques, à de meilleurs taux.',
     'The firm connecting creators with the software everyone uses: Shopify, Wix, Base44, Xero, Revolut. Direct deals with the brands, at better rates.'),
    ('Loseless est leur partenaire. Leurs accords, notre exécution&nbsp;: on installe ces offres auprès de votre audience, de la formation offerte jusqu\'à la vente.',
     'Loseless is their partner. Their deals, our execution: we roll these offers out to your audience, from the free course all the way to the sale.'),
    ('alt="Ramin Popal, cofondateur d\'Affiliate Consulting, au siège de Shopify à Toronto"',
     'alt="Ramin Popal, co-founder of Affiliate Consulting, at Shopify HQ in Toronto"'),
    ('<figcaption>Ramin Popal, cofondateur, au siège de Shopify à Toronto</figcaption>',
     '<figcaption>Ramin Popal, co-founder, at Shopify HQ in Toronto</figcaption>'),
    ('alt="Événement créateurs Base44 d\'Affiliate Consulting au siège de Wix à New York"',
     'alt="Affiliate Consulting’s Base44 creator event at Wix HQ in New York"'),
    ('<figcaption>Leur événement créateurs Base44, au siège de Wix à New York</figcaption>',
     '<figcaption>Their Base44 creator event at Wix HQ in New York</figcaption>'),
    ('<b><span class="nb" data-nb="100">100</span>M$+</b><span>de ventes générées, produits digitaux et affiliation</span>',
     '<b>$<span class="nb" data-nb="100">100</span>M+</b><span>in sales across digital products and affiliate deals</span>'),
    ('<b><span class="nb" data-nb="25">25</span>M$+</b><span>versés aux créateurs en 6 mois environ</span>',
     '<b>$<span class="nb" data-nb="25">25</span>M+</b><span>paid to creators in about 6 months</span>'),
    ('<b><span class="nb" data-nb="1000">1&nbsp;000</span>+</b><span>créateurs dans leur réseau</span>',
     '<b><span class="nb" data-nb="1000">1,000</span>+</b><span>creators in their network</span>'),
    ('<b>N°<span class="nb" data-nb="1">1</span></b><span>affilié mondial de plusieurs marques, dont Wix et Base44</span>',
     '<b>#<span class="nb" data-nb="1">1</span></b><span>affiliate in the world for multiple brands, including Wix and Base44</span>'),
    ('<p class="ac-source apparait">Chiffres publiés par Affiliate Consulting.</p>',
     '<p class="ac-source apparait">Figures published by Affiliate Consulting.</p>'),

    # --- un logiciel pour chaque niche
    ('<h2 class="dec">Un logiciel pour chaque niche.</h2>', '<h2 class="dec">The right software for every niche.</h2>'),
    ('<p class="ni-note apparait">On choisit avec vous le logiciel qui colle à votre audience.</p>',
     '<p class="ni-note apparait">Together, we pick the software that fits your audience.</p>'),

    # --- 3 · comment ça marche
    ('<h2 class="dec">De l\'appel à l\'encaissement.</h2>', '<h2 class="dec">From first call to first payout.</h2>'),
    ('<p>Quatre temps. Vous n\'intervenez que sur un seul.</p>', '<p>Four steps. You only handle one.</p>'),
    ('<span class="lib">Faites défiler ', '<span class="lib">Scroll '),
    ('<span class="quand">Jour 1</span>', '<span class="quand">Day 1</span>'),
    ('<h3>On s\'appelle</h3>', '<h3>We talk</h3>'),
    ('<p>On découvre votre audience et on vérifie ensemble que ça peut marcher.</p>',
     '<p>We get to know your audience and check together that it can work.</p>'),
    ('<span class="quand">Prêt en <span data-config="delai">7 jours</span></span>',
     '<span class="quand">Ready in <span data-config="delai">7 days</span></span>'),
    ('<h3>On choisit le logiciel et on monte tout</h3>', '<h3>We pick the software and build everything</h3>'),
    ('<p>La formation, le tunnel de vente et l\'espace membre. Vous validez, on construit.</p>',
     '<p>The course, the sales funnel and the member area. You approve, we build.</p>'),
    ('<span class="quand">Votre seule étape</span>', '<span class="quand">Your only step</span>'),
    ('<h3>Vous lancez</h3>', '<h3>You launch</h3>'),
    ('<p>Quelques stories ou un live auprès de votre audience. C\'est tout ce qu\'on vous demande.</p>',
     '<p>A few stories or a live session with your audience. That’s all we ask of you.</p>'),
    ('<span class="quand">Chaque semaine</span>', '<span class="quand">Every week</span>'),
    ('<h3>On vend et on optimise</h3>', '<h3>We sell and optimize</h3>'),
    ('<p>Notre équipe rappelle chaque prospect, on analyse les ventes chaque semaine et on améliore le tunnel. Vous touchez votre part.</p>',
     '<p>Our team calls every lead, we review sales every week and improve the funnel. You get your share.</p>'),

    # --- 4 · la preuve
    ('<div class="compteur" aria-label="Plus de 450 000 dollars"><span>+</span><span id="compteur">450</span><span>K$</span></div>',
     '<div class="compteur" aria-label="Over 450,000 dollars"><span>$</span><span id="compteur">450</span><span>K+</span></div>'),
    ('<p><b>Générés pour nos clients depuis septembre.</b>Des ventes réelles, encaissées par des créateurs qui n\'ont rien avancé.</p>',
     '<p><b>Generated for our clients since September.</b>Real sales, collected by creators who paid nothing upfront.</p>'),
    ('<b><span class="nb" data-nb="7">7</span> jours</b><span>entre notre premier appel et le lancement de votre offre</span>',
     '<b><span class="nb" data-nb="7">7</span> days</b><span>from our first call to your offer going live</span>'),
    ('<b><span class="nb" data-nb="0">0</span>$</b><span>avancé par nos clients pour lancer leur offre</span>',
     '<b>$<span class="nb" data-nb="0">0</span></b><span>paid upfront by our clients to launch their offer</span>'),
    ('<span>de notre rémunération dépend de vos ventes</span>', '<span>of our pay depends on your sales</span>'),
    ('<p class="lib apparait">Paiements reçus par nos clients, montants floutés</p>',
     '<p class="lib apparait">Payments received by our clients, amounts blurred</p>'),

    # --- 5 · le modèle
    ('<h2 class="modele-titre dec">Vous avez l\'audience. On fait le reste.</h2>',
     '<h2 class="modele-titre dec">You have the audience. We do the rest.</h2>'),
    ('<p class="modele-sous apparait">On gagne seulement si vous gagnez.</p>',
     '<p class="modele-sous apparait">We only win when you win.</p>'),
    ('aria-label="Qui fait quoi"', 'aria-label="Who does what"'),
    ('<span class="t" role="columnheader">Qui fait quoi</span><span class="moi" role="columnheader">Vous</span>',
     '<span class="t" role="columnheader">Who does what</span><span class="moi" role="columnheader">You</span>'),
    ('aria-label="Vous"', 'aria-label="You"'),
    ('<b>Votre audience</b><em>vous l\'avez déjà</em>', '<b>Your audience</b><em>you already have it</em>'),
    ('<b>Quelques stories ou un live</b><em>pour lancer l\'offre</em>', '<b>A few stories or a live session</b><em>to launch the offer</em>'),
    ('<b>Le choix du logiciel</b><em>celui qui colle à votre audience</em>', '<b>Choosing the software</b><em>the one that fits your audience</em>'),
    ('<b>L\'offre</b><em>une formation adaptée à votre niche</em>', '<b>The offer</b><em>a course tailored to your niche</em>'),
    ('<b>La stratégie de lancement</b><em>webinaires, challenges, lives</em>', '<b>The launch strategy</b><em>webinars, challenges, live sessions</em>'),
    ('<b>Le tunnel de vente</b><em>de la story au paiement</em>', '<b>The sales funnel</b><em>from story to checkout</em>'),
    ('<b>L\'espace membre</b><em>pour vos clients</em>', '<b>The member area</b><em>for your customers</em>'),
    ('<b>L\'équipe de vente</b><em>rappels, CRM et suivi des ventes chaque semaine</em>',
     '<b>The sales team</b><em>follow-up calls, CRM and weekly sales tracking</em>'),
    ('<p class="phrase" id="phrase">Zéro avance. Zéro frais fixe. On prend un pourcentage sur ce qu\'on vous fait gagner, rien d\'autre.</p>',
     '<p class="phrase" id="phrase">Zero upfront. Zero fixed fees. We take a percentage of what we make you, nothing else.</p>'),

    # --- 6 · pour qui
    ('<h2 class="pq-titre dec">On ne travaille pas avec tout le monde.</h2>', '<h2 class="pq-titre dec">We don’t work with everyone.</h2>'),
    ('<p class="pq-intro apparait">Pour que ça marche, il faut un business qui tourne déjà et une audience qui vous fait confiance. Voici ce qu\'on regarde avant de dire oui.</p>',
     '<p class="pq-intro apparait">For this to work, you need a business that’s already running and an audience that trusts you. Here’s what we look at before we say yes.</p>'),
    ('<p class="sur-titre apparait">Pour qui</p>', '<p class="sur-titre apparait">Who it’s for</p>'),
    ('<span>Ce qu\'on regarde</span><span>Minimum</span>', '<span>What we look at</span><span>Minimum</span>'),
    ('<b>Chiffre d\'affaires mensuel</b><em>avec votre écosystème</em>', '<b>Monthly revenue</b><em>across your ecosystem</em>'),
    ('<b>Leads par mois</b><em>des gens qui vous suivent et vous écrivent</em>', '<b>Leads per month</b><em>people who follow you and reach out</em>'),
    ('<b>Niche</b><em>surtout e-commerce, IA et SaaS</em></div><div class="pq-val">Toutes</div>', '<b>Niche</b><em>especially e-commerce, AI and SaaS</em></div><div class="pq-val">Any</div>'),
    ('<b>Audience</b><em>elle vous écoute quand vous recommandez</em></div><div class="pq-val">De confiance</div>', '<b>Audience</b><em>they listen when you recommend something</em></div><div class="pq-val">Trusting</div>'),
    ('<div class="pq-val">10K$<i>+</i></div>', '<div class="pq-val">$10K<i>+</i></div>'),
    ('Pas pour vous si vous ne voulez jamais parler de l\'offre à votre audience.', 'Not for you if you never want to talk about the offer to your audience.'),
    ('<a class="pq-lien" href="reserver-en.html">Un peu en dessous&nbsp;? Écrivez-nous quand même <span>→</span></a>', '<a class="pq-lien" href="reserver-en.html">Just below? Get in touch anyway <span>→</span></a>'),

    # --- 7 · FAQ
    ('<h2 class="dec">Vos questions.</h2>', '<h2 class="dec">Your questions.</h2>'),
    ('<p>Une autre question ? On y répond sur WhatsApp.</p>', '<p>Another question? We’ll answer it on WhatsApp.</p>'),
    ('<summary>Vous vendez quoi à mon audience ?<i></i></summary><div class="rep"><p>Une formation offerte, adaptée à votre niche, et l\'abonnement à un logiciel partenaire&nbsp;: Base44, Shopify, Xero ou Revolut. Vous touchez une commission sur chaque abonnement.</p>',
     '<summary>What do you sell to my audience?<i></i></summary><div class="rep"><p>A free course tailored to your niche, plus a subscription to partner software: Base44, Shopify, Xero or Revolut. You earn a commission on every subscription.</p>'),
    ('<summary>Pourquoi passer par vous plutôt qu\'en direct ?<i></i></summary><div class="rep"><p>Deux raisons. Avec Affiliate Consulting, vous avez accès à des taux négociés directement avec les marques, meilleurs qu\'en direct. Et un lien d\'affiliation seul ne vend pas&nbsp;: on construit l\'offre, le tunnel et l\'espace membre, et notre équipe appelle chaque prospect. Vous n\'avez rien à faire, vous touchez vos commissions.</p>',
     '<summary>Why work with you instead of going direct?<i></i></summary><div class="rep"><p>Two reasons. Through Affiliate Consulting, you get rates negotiated directly with the brands, better than going direct. And an affiliate link on its own doesn’t sell: we build the offer, the funnel and the member area, and our team calls every lead. You don’t have to do a thing, you just collect your commissions.</p>'),
    ('<summary>Je dois avancer de l\'argent ?<i></i></summary><div class="rep"><p>Non, vous n\'avancez rien. On est payés uniquement sur ce qu\'on vous fait gagner.</p>',
     '<summary>Do I have to pay anything upfront?<i></i></summary><div class="rep"><p>No, you pay nothing upfront. We only get paid on what we make you.</p>'),
    ('<summary>Combien vous prenez ?<i></i></summary><div class="rep"><p>Un pourcentage sur ce qu\'on vous fait gagner, fixé à l\'appel selon votre audience.</p>',
     '<summary>How much do you take?<i></i></summary><div class="rep"><p>A percentage of what we make you, set on the call based on your audience.</p>'),
    ('<summary>Concrètement, qu\'est-ce que je dois faire ?<i></i></summary><div class="rep"><p>Quelques stories ou un live auprès de votre audience. On gère tout le reste : l\'offre, le tunnel, l\'espace membre, la vente et le suivi des chiffres.</p>',
     '<summary>What do I actually have to do?<i></i></summary><div class="rep"><p>A few stories or a live session with your audience. We handle everything else: the offer, the funnel, the member area, sales and performance tracking.</p>'),
    ('<summary>En combien de temps c\'est lancé ?<i></i></summary><div class="rep"><p><span data-config="delai">7 jours</span> après notre premier appel.</p>',
     '<summary>How soon can we launch?<i></i></summary><div class="rep"><p><span data-config="delai">7 days</span> after our first call.</p>'),
    ('<summary>Mon audience est petite, ça marche quand même ?<i></i></summary><div class="rep"><p>Le nombre d\'abonnés compte moins que votre business : on demande au minimum 10K$ de chiffre d\'affaires et 100 leads par mois. On regarde vos chiffres ensemble pendant l\'appel, et si ça ne peut pas marcher, on vous le dit franchement.</p>',
     '<summary>My audience is small. Will it still work?<i></i></summary><div class="rep"><p>Your follower count matters less than your business: we ask for at least $10K in monthly revenue and 100 leads a month. We go over your numbers together on the call, and if it can’t work, we’ll tell you straight.</p>'),
    ('<summary>Ça peut abîmer mon image ?<i></i></summary><div class="rep"><p>Non. L\'offre est adaptée à votre niche et à votre image, et vous validez tout avant le lancement. Notre équipe parle à votre audience comme vous le feriez, sans forcer.</p>',
     '<summary>Could this hurt my brand?<i></i></summary><div class="rep"><p>No. The offer is tailored to your niche and your brand, and you approve everything before launch. Our team talks to your audience the way you would, with no hard selling.</p>'),
    ('<summary>Comment et quand je suis payé ?<i></i></summary><div class="rep"><p>Vos commissions sont versées chaque semaine par Affiliate Consulting, directement sur votre compte. Vous nous reversez ensuite notre part, sur facture.</p>',
     '<summary>How and when do I get paid?<i></i></summary><div class="rep"><p>Affiliate Consulting pays your commissions directly into your account every week. You then pay us our share, on invoice.</p>'),

    # --- équipe, dernier appel
    ('<p class="eq-lib">Qui est derrière Loseless</p>', '<p class="eq-lib">Who’s behind Loseless</p>'),
    ('<h2 class="dec">On installe l\'offre. <span class="nw">Vous encaissez.</span> <span class="acc">Zéro avance, zéro frais fixe.</span></h2>',
     '<h2 class="dec">We set up the offer. <span class="nw">You get paid.</span> <span class="acc">Zero upfront, zero fixed fees.</span></h2>'),
    ('<p class="apparait">Un appel de 30 minutes pour voir ce que votre communauté peut vous rapporter.</p>',
     '<p class="apparait">A 30-minute call to see what your community could earn you.</p>'),

    # --- textes générés en JavaScript (CONFIG et emplacements)
    ("delai: '7 jours',",
     "delai: '7 days',"),
    ("niches: 'IA · Business · Agences', phrase: 'Créer des sites et des applications avec l\\'IA.'",
     "niches: 'AI · Business · Agencies', phrase: 'Build websites and apps with AI.'"),
    ("phrase: 'Lancer et faire tourner une boutique en ligne.'", "phrase: 'Launch and run an online store.'"),
    ("niches: 'Entrepreneurs · Freelances', phrase: 'Gérer sa compta et ses factures simplement.'",
     "niches: 'Entrepreneurs · Freelancers', phrase: 'Handle your books and invoices, the easy way.'"),
    ("phrase: 'Un compte pro pour encaisser et payer partout.'", "phrase: 'A business account to get paid and pay anywhere.'"),
    ("{ prenom: 'Prénom', qui: 'Créateur, niche', texte: '' }", "{ prenom: 'First name', qui: 'Creator, niche', texte: '' }"),
    ("{ prenom: 'Prénom', qui: 'Infopreneur, niche', texte: '' }", "{ prenom: 'First name', qui: 'Infopreneur, niche', texte: '' }"),
    ("role: 'Rôle à préciser'", "role: 'Role TBD'"),
    ("'Niches à préciser'", "'Niches TBD'"),
    ("'Phrase à venir.'", "'Description coming soon.'"),
    ("if (!/\\[X\\]/.test(CONFIG.delai))", "if (!/\\[X\\]/.test(CONFIG.delai))"),
    ("'\">« ' + (c.texte || 'Citation du client à venir.') + ' »</blockquote>",
     "'\">“' + (c.texte || 'Client quote coming soon.') + '”</blockquote>"),
    ("alt=\"Paiement reçu, montant flouté\"", "alt=\"Payment received, amount blurred\""),
    ("'<span>Capture floutée à venir</span>'", "'<span>Blurred screenshot coming soon</span>'"),
    (".replace(/\\B(?=(\\d{3})+(?!\\d))/g, '\\u00A0')", ".replace(/\\B(?=(\\d{3})+(?!\\d))/g, ',')"),
]


def main():
    s = SRC.read_text(encoding='utf-8')
    manquants = []
    for fr, en in PAIRS:
        if fr == en:
            continue
        if fr not in s:
            manquants.append(fr)
            continue
        s = s.replace(fr, en)
    if manquants:
        print('Textes français introuvables (mettre à jour les paires) :')
        for m in manquants:
            print('  -', m[:120])
        sys.exit(1)
    OUT.write_text(s, encoding='utf-8')
    print('OK :', OUT.relative_to(ROOT))


if __name__ == '__main__':
    main()
