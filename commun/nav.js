/* Barre de navigation (version C retenue le 15/12) : bouton plein « Être contacté » + bouton Menu qui ouvre un menu plein écran.
   Construit à partir du <nav> de l'en-tête (traduit par build_agence_en.py), donc rien à traduire ici à part les libellés T.
   À charger juste après </header>, avant le script principal (pour que les liens du menu profitent du défilement fluide). */
(function () {
  var racine = document.documentElement, en = racine.lang === 'en';
  var T = en ? { menu: 'Menu', fermer: 'Close', ecrire: 'Email us', langue: 'Language', autre: 'Version française' }
             : { menu: 'Menu', fermer: 'Fermer', ecrire: 'Nous écrire', langue: 'Langue', autre: 'English version' };

  var h = document.querySelector('header'), nav = h.querySelector('nav'), droite = h.querySelector('.h-droite');
  var appel = droite.querySelector('.h-appel'), langue = droite.querySelector('.h-langue');
  var texteAppel = appel.querySelector('.roule span').textContent, lienAppel = appel.getAttribute('href');

  // Liens du <nav> (dans l'ordre de la page)
  var liens = Array.prototype.slice.call(nav.querySelectorAll('a'));

  // Bouton plein + bouton Menu
  var roule = '<span class="roule"><span>' + texteAppel + '</span><span aria-hidden="true">' + texteAppel + '</span></span>';
  droite.insertAdjacentHTML('beforeend', '<a class="btn h-btn" href="' + lienAppel + '">' + roule + '<i></i></a>' +
    '<button class="h-menu" type="button" aria-expanded="false" aria-controls="menu-plein"><span class="h-menu-t"><span>' + T.menu + '</span><span>' + T.fermer + '</span></span><span class="h-menu-ic" aria-hidden="true"><i></i><i></i></span></button>');

  // Menu plein écran
  var items = liens.map(function (a, i) {
    return '<li><a href="' + a.getAttribute('href') + '" style="--i:' + i + '"><small>0' + (i + 1) + '</small>' + a.textContent + '<span class="fl">↓</span></a></li>';
  }).join('') + '<li><a href="' + lienAppel + '" style="--i:' + liens.length + '"><small>0' + (liens.length + 1) + '</small>' + texteAppel + '<span class="fl">→</span></a></li>';
  var menu = document.createElement('div');
  menu.className = 'menu-plein'; menu.id = 'menu-plein'; menu.setAttribute('aria-hidden', 'true'); menu.setAttribute('data-lenis-prevent', '');
  menu.innerHTML = '<ol>' + items + '</ol><div class="menu-bas"><div><span>' + T.ecrire + '</span><a href="mailto:contact@loseless.agency">contact@loseless.agency</a></div>' +
    '<div><span>' + T.langue + '</span><a href="' + langue.getAttribute('href') + '">' + T.autre + '</a></div></div>';
  document.body.appendChild(menu);

  var btn = h.querySelector('.h-menu');
  function ouvrir(o) {
    racine.classList.toggle('menu-ouvert', o);
    btn.setAttribute('aria-expanded', o); menu.setAttribute('aria-hidden', !o);
    if (window.__lenis) window.__lenis[o ? 'stop' : 'start']();
    if (o) setTimeout(function () { menu.querySelector('a').focus({ preventScroll: true }); }, 300);
  }
  btn.addEventListener('click', function () { ouvrir(!racine.classList.contains('menu-ouvert')); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) { ouvrir(false); } }, true);
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && racine.classList.contains('menu-ouvert')) { ouvrir(false); btn.focus(); } });

  // Section en cours, marquée dans le menu
  var entrees = menu.querySelectorAll('li a');
  function maj() {
    var m = innerHeight * .4;
    liens.forEach(function (a, i) {
      var s = document.querySelector(a.getAttribute('href')), r = s && s.getBoundingClientRect();
      entrees[i].classList.toggle('actif', !!r && r.top <= m && r.bottom > m);
    });
  }
  addEventListener('scroll', maj, { passive: true }); addEventListener('load', maj); maj();
})();
