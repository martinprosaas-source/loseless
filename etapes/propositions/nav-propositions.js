/* Propositions de barre de navigation : ?nav=a|b|c|d (gardé pendant la visite), ?nav=0 pour revenir à l'actuelle.
   À charger juste après </header>, avant le script principal (pour que les liens du menu profitent du défilement fluide).
   À supprimer une fois la version choisie intégrée dans agence.html. */
(function () {
  var q = new URLSearchParams(location.search).get('nav');
  if (q) sessionStorage.setItem('lsl_nav', q); else q = sessionStorage.getItem('lsl_nav');
  if (!/^[abcd]$/.test(q || '')) return;

  var racine = document.documentElement, en = racine.lang === 'en';
  var T = en ? { menu: 'Menu', fermer: 'Close', ecrire: 'Email us', langue: 'Language', autre: 'Version française' }
             : { menu: 'Menu', fermer: 'Fermer', ecrire: 'Nous écrire', langue: 'Langue', autre: 'English version' };
  racine.classList.add('nav-' + q);

  var h = document.querySelector('header'), nav = h.querySelector('nav'), droite = h.querySelector('.h-droite');
  var appel = droite.querySelector('.h-appel'), langue = droite.querySelector('.h-langue');
  var texteAppel = appel.querySelector('.roule span').textContent, lienAppel = appel.getAttribute('href');

  // Liens remis dans l'ordre de la page, numérotés
  var liens = Array.prototype.slice.call(nav.querySelectorAll('a'));
  liens.sort(function (a, b) {
    var x = document.querySelector(a.getAttribute('href')), y = document.querySelector(b.getAttribute('href'));
    return x && y ? (x.compareDocumentPosition(y) & 4 ? -1 : 1) : 0;
  });
  liens.forEach(function (a, i) { a.insertAdjacentHTML('afterbegin', '<span class="h-num">0' + (i + 1) + '</span>'); nav.appendChild(a); });
  nav.insertAdjacentHTML('beforeend', '<span class="h-souligne" aria-hidden="true"></span>');

  // Bouton plein, bouton Menu, barre de progression
  var roule = '<span class="roule"><span>' + texteAppel + '</span><span aria-hidden="true">' + texteAppel + '</span></span>';
  droite.insertAdjacentHTML('beforeend', '<a class="btn h-btn" href="' + lienAppel + '">' + roule + '<i></i></a>' +
    '<button class="h-menu" type="button" aria-expanded="false" aria-controls="menu-plein"><span class="h-menu-t"><span>' + T.menu + '</span><span>' + T.fermer + '</span></span><span class="h-menu-ic" aria-hidden="true"><i></i><i></i></span></button>');
  h.insertAdjacentHTML('beforeend', '<div class="h-prog" aria-hidden="true"></div>');

  // Menu plein écran
  var items = liens.map(function (a, i) {
    return '<li><a href="' + a.getAttribute('href') + '" style="--i:' + i + '"><small>0' + (i + 1) + '</small>' + a.textContent.replace(/^0\d/, '') + '<span class="fl">↓</span></a></li>';
  }).join('') + '<li><a href="' + lienAppel + '" style="--i:' + liens.length + '"><small>0' + (liens.length + 1) + '</small>' + texteAppel + '<span class="fl">→</span></a></li>';
  var menu = document.createElement('div');
  menu.className = 'menu-plein'; menu.id = 'menu-plein'; menu.setAttribute('aria-hidden', 'true');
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

  // Section en cours (A, B, D) + progression (D)
  var souligne = nav.querySelector('.h-souligne'), prog = h.querySelector('.h-prog');
  function maj() {
    var actif = null, m = innerHeight * .4;
    liens.forEach(function (a) { var s = document.querySelector(a.getAttribute('href')); if (s && s.getBoundingClientRect().top <= m && s.getBoundingClientRect().bottom > m) actif = a; });
    liens.forEach(function (a) { a.classList.toggle('actif', a === actif); });
    if (actif) { souligne.style.left = actif.offsetLeft + 'px'; souligne.style.width = actif.offsetWidth + 'px'; souligne.style.opacity = 1; }
    else souligne.style.opacity = 0;
    var max = document.documentElement.scrollHeight - innerHeight;
    prog.style.setProperty('--p', max > 0 ? Math.min(1, scrollY / max) : 0);
  }
  addEventListener('scroll', maj, { passive: true }); addEventListener('resize', maj);
  addEventListener('load', maj); maj();
})();
