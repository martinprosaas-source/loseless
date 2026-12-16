"""Génère etapes/propositions/reserver-en.html (anglais US) à partir de reserver.html.

Usage : python3 tools/build_reserver_en.py

Même principe que build_agence_en.py : chaque texte français doit être trouvé,
sinon le script s'arrête et indique lequel. Mettre à jour la paire, puis relancer.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'etapes' / 'propositions' / 'reserver.html'
OUT = ROOT / 'etapes' / 'propositions' / 'reserver-en.html'

PAIRS = [
    # --- head, en-tête
    ('<html lang="fr">', '<html lang="en">'),
    ('<title>Loseless · Être contacté</title>', '<title>Loseless · Get in touch</title>'),
    ('content="Laissez vos infos, on vous écrit sur WhatsApp. On regarde vos chiffres ensemble et on vous dit franchement si ça peut marcher."',
     'content="Leave your details and we’ll message you on WhatsApp. We go over your numbers together and tell you straight whether it can work."'),
    ('href="agence.html" aria-label="Loseless, accueil"', 'href="agence-en.html" aria-label="Loseless, home"'),
    ('<a class="h-langue" href="reserver-en.html" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="h-langue" href="reserver.html" hreflang="fr" lang="fr" aria-label="Version française">FR</a>'),
    ('<a class="h-retour" href="agence.html">', '<a class="h-retour" href="agence-en.html">'),
    ('<span>Retour<span class="long"> au site</span></span><span aria-hidden="true">Retour<span class="long"> au site</span></span>',
     '<span>Back<span class="long"> to site</span></span><span aria-hidden="true">Back<span class="long"> to site</span></span>'),

    # --- étape 1, colonne gauche
    ('<p class="sur-titre apparait">Être contacté <span>· 1 minute</span></p>',
     '<p class="sur-titre apparait">Get in touch <span>· 1 minute</span></p>'),
    ('<h1 class="dec">Parlez-nous de votre audience.</h1>', '<h1 class="dec">Tell us about your audience.</h1>'),
    ('Quelques questions, puis on vous écrit sur WhatsApp. On arrive en connaissant déjà vos chiffres, et on va droit à l\'essentiel.',
     'A few questions, then we message you on WhatsApp. We come in already knowing your numbers, and get straight to the point.'),
    ('<p class="appel-lib apparait">La suite, en trois temps</p>', '<p class="appel-lib apparait">What happens next</p>'),
    ('<strong>On vous écrit sur WhatsApp</strong><em>dans l\'heure, 7 jours sur 7, de 8h à minuit</em>', '<strong>We message you on WhatsApp</strong><em>usually within a few hours, 7 days a week</em>'),
    ('<strong>On cale un appel de 30 minutes</strong><em>quand ça vous arrange, gratuit et sans engagement</em>',
     '<strong>We set up a 30-minute call</strong><em>whenever suits you, free and no strings attached</em>'),
    ('<strong>On vous dit franchement si ça peut marcher</strong><em>et quel logiciel colle à votre audience</em>',
     '<strong>We tell you straight whether it can work</strong><em>and which software fits your audience</em>'),
    ('<p class="preuve apparait"><b>+450K$</b> générés pour nos clients depuis septembre · Partenaire Affiliate Consulting</p>',
     '<p class="preuve apparait"><b>$450K+</b> generated for our clients since September · Affiliate Consulting partner</p>'),

    # --- formulaire
    ('<label for="f-nom">Prénom et nom</label>', '<label for="f-nom">Full name</label>'),
    ('<label for="f-tel">Numéro WhatsApp</label>', '<label for="f-tel">WhatsApp number</label>'),
    ('aria-label="Indicatif du pays"', 'aria-label="Country code"'),
    ('<option value="+33" selected>+33</option><option value="+32">+32</option><option value="+41">+41</option><option value="+352">+352</option><option value="+1">+1</option>',
     '<option value="+1" selected>+1</option><option value="+44">+44</option><option value="+33">+33</option><option value="+32">+32</option><option value="+41">+41</option><option value="+352">+352</option>'),
    ('<option value="+44">+44</option><option value="+34">+34</option>', '<option value="+34">+34</option>'),
    ('<option value="autre">Autre</option>', '<option value="autre">Other</option>'),
    ('placeholder="6 12 34 56 78"', 'placeholder="555 123 4567"'),
    ('<p class="aide" id="f-tel-aide">C\'est là qu\'on vous joindra.</p>', '<p class="aide" id="f-tel-aide">That’s where we’ll reach you.</p>'),
    ('<label for="f-compte">Instagram ou site</label>', '<label for="f-compte">Instagram or website</label>'),
    ('placeholder="@votremarque"', 'placeholder="@yourbrand"'),
    ('<legend>Votre niche</legend>', '<legend>Your niche</legend>'),
    ('value="IA et business"><span>IA et business</span>', 'value="IA et business"><span>AI and business</span>'),
    ('value="SaaS et tech"><span>SaaS et tech</span>', 'value="SaaS et tech"><span>SaaS and tech</span>'),
    ('value="Finance et entrepreneuriat"><span>Finance et entrepreneuriat</span>', 'value="Finance et entrepreneuriat"><span>Finance and entrepreneurship</span>'),
    ('value="Autre"><span>Autre</span>', 'value="Autre"><span>Other</span>'),
    ('<legend>Taille de votre audience <span class="opt">· tous réseaux confondus</span></legend>',
     '<legend>Audience size <span class="opt">· across all platforms</span></legend>'),
    ('<span>Moins de 10K</span>', '<span>Under 10K</span>'),
    ('<span>10K à 50K</span>', '<span>10K to 50K</span>'),
    ('<span>50K à 200K</span>', '<span>50K to 200K</span>'),
    ('<span>200K à 1M</span>', '<span>200K to 1M</span>'),
    ('<span>Plus de 1M</span>', '<span>Over 1M</span>'),
    ('<legend>Chiffre d\'affaires mensuel</legend>', '<legend>Monthly revenue</legend>'),
    ('<span>Moins de 10K$</span>', '<span>Under $10K</span>'),
    ('<span>10K à 30K$</span>', '<span>$10K to $30K</span>'),
    ('<span>30K à 100K$</span>', '<span>$30K to $100K</span>'),
    ('<span>Plus de 100K$</span>', '<span>Over $100K</span>'),
    ('<legend>Leads par mois</legend>', '<legend>Leads per month</legend>'),
    ('<span>Moins de 100</span>', '<span>Under 100</span>'),
    ('<span>100 à 300</span>', '<span>100 to 300</span>'),
    ('<span>300 à 1&nbsp;000</span>', '<span>300 to 1,000</span>'),
    ('<span>Plus de 1&nbsp;000</span>', '<span>Over 1,000</span>'),
    ('<b>On travaille surtout avec des business à 10K$ par mois et 100 leads minimum.</b> Envoyez quand même&nbsp;: on regarde vos chiffres et on vous dit franchement si ça peut marcher.',
     '<b>We mostly work with businesses doing at least $10K a month and 100 leads.</b> Send it anyway: we’ll look at your numbers and tell you straight whether it can work.'),
    ('<div class="piege" aria-hidden="true"><label for="f-site">Ne pas remplir</label>', '<div class="piege" aria-hidden="true"><label for="f-site">Leave empty</label>'),
    ('<label for="f-mot">Où en êtes-vous aujourd\'hui&nbsp;? <span class="opt">· facultatif</span></label>',
     '<label for="f-mot">Where are you at today? <span class="opt">· optional</span></label>'),
    ('placeholder="Ce que vous vendez, à qui, et ce que vous aimeriez lancer."', 'placeholder="What you sell, who to, and what you’d like to launch."'),
    ('<span>Continuer</span><span aria-hidden="true">Continuer</span>', '<span>Continue</span><span aria-hidden="true">Continue</span>'),
    ('<p>On vous écrit ensuite sur WhatsApp.</p>', '<p>We’ll then message you on WhatsApp.</p>'),
    ('L\'envoi n\'a pas marché. Vérifiez votre connexion et réessayez.', 'That didn’t go through. Check your connection and try again.'),
    ('<p class="confid">En continuant, vous acceptez qu\'on vous contacte sur WhatsApp au sujet de votre demande. Vos réponses servent uniquement à préparer l\'échange (<a href="confidentialite.html">confidentialité</a>).</p>',
     '<p class="confid">By continuing, you agree that we may contact you on WhatsApp about your request. Your answers are only used to prepare our conversation (<a href="confidentialite-en.html">privacy</a>).</p>'),
    ('<p class="lead">Le formulaire a besoin de JavaScript. Vous pouvez aussi <a href="https://cal.com/lossless/30min">choisir un créneau sur Cal.com</a>.</p>',
     '<p class="lead">This form needs JavaScript. You can also <a href="https://cal.com/lossless/30min">pick a time on Cal.com</a>.</p>'),

    # --- étape 2 : confirmation
    ('<p class="sur-titre">Demande reçue</p>', '<p class="sur-titre">Request received</p>'),
    ('<h2 id="t-ok" tabindex="-1">C\'est noté<span id="ok-prenom"></span>.</h2>', '<h2 id="t-ok" tabindex="-1">Got it<span id="ok-prenom"></span>.</h2>'),
    ('<span id="ok-delai">On vous écrit sur WhatsApp dans l\'heure</span> au <b', '<span id="ok-delai">We’ll message you on WhatsApp shortly</span> at <b'),
    ('      <p class="ok-plage">7 jours sur 7, de 8h à minuit, heure de Paris.</p>\n', ''),
    ('Pas le bon numéro&nbsp;? Modifier</button>', 'Wrong number? Edit</button>'),
    ('<p>Vous préférez choisir un créneau tout de suite&nbsp;?</p>', '<p>Rather pick a time right now?</p>'),
    ('Voir l\'agenda <span aria-hidden="true">↓</span>', 'See the calendar <span aria-hidden="true">↓</span>'),
    ('<p class="charge">Chargement de l\'agenda…</p>', '<p class="charge">Loading the calendar…</p>'),
    ('L\'agenda ne s\'affiche pas&nbsp;? <a href="https://cal.com/lossless/30min" target="_blank" rel="noopener">Ouvrir Cal.com</a>',
     'Calendar not showing? <a href="https://cal.com/lossless/30min" target="_blank" rel="noopener">Open Cal.com</a>'),

    # --- JavaScript
    ("var LANGUE = 'fr';", "var LANGUE = 'en';"),
    ("""  journee: 'On vous écrit sur WhatsApp dans l\\'heure',
  soir: 'On vous écrit sur WhatsApp demain matin, dès 8h,',
  nuit: 'On vous écrit sur WhatsApp ce matin, dès 8h,'""",
     """  journee: 'We’ll message you on WhatsApp shortly',
  soir: 'We’ll message you on WhatsApp shortly',
  nuit: 'We’ll message you on WhatsApp shortly'"""),
    ("textContent = ', ' + donnees.nom", "textContent = ', ' + donnees.nom"),
    ("envoi: 'Envoi…'", "envoi: 'Sending…'"),
    ("requis: 'Ce champ est requis.'", "requis: 'This field is required.'"),
    ("choisir: 'Choisissez une réponse.'", "choisir: 'Please pick an answer.'"),
    ("email: 'Cet email ne semble pas valide.'", "email: 'This email doesn’t look right.'"),
    ("tel: 'Ce numéro ne semble pas valide.'", "tel: 'This number doesn’t look right.'"),
]


def main():
    s = SRC.read_text(encoding='utf-8')
    manquants = []
    for fr, en in PAIRS:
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
