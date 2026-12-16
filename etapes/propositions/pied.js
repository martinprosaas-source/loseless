// Pied de page commun aux 3 propositions. Usage : <footer class="hwf" id="pied" data-fond="#0D0B0A"></footer> + <script src="pied.js"></script> en fin de body.
var ICI = document.currentScript.src;
var PIED_FR = "\n  <canvas aria-hidden=\"true\"></canvas>\n  <span class=\"hwf-sr\">Loseless</span>\n  <div class=\"hwf-top\">\n    <div class=\"hwf-brand\"><strong>Loseless, agence d'affiliation clé en main · Partenaire Affiliate Consulting</strong><span>© 2026 · Pour créateurs et infopreneurs</span></div>\n    <nav class=\"hwf-col\" aria-label=\"Le service\"><h3>Le service</h3><ul><li><a href=\"#methode\">Comment ça marche</a></li><li><a href=\"#modele\">Le modèle</a></li><li><a href=\"#preuve\">La preuve</a></li></ul></nav>\n    <nav class=\"hwf-col\" aria-label=\"Questions\"><h3>Questions</h3><ul><li><a href=\"#faq\">FAQ</a></li><li><a href=\"reserver.html\">Être contacté</a></li></ul></nav>\n    <nav class=\"hwf-col\" aria-label=\"Légal\"><h3>Légal</h3><ul><li><a href=\"mentions-legales.html\">Mentions légales</a></li><li><a href=\"confidentialite.html\">Confidentialité</a></li><li><a href=\"mailto:contact@loseless.agency\">Contact</a></li></ul></nav>\n  </div>\n  <div class=\"hwf-rule\"><span>On gagne seulement si vous gagnez.</span><button type=\"button\" class=\"hwf-up\" id=\"hautDePage\">Retour en haut ↑</button></div>\n";
var PIED_EN = "\n  <canvas aria-hidden=\"true\"></canvas>\n  <span class=\"hwf-sr\">Loseless</span>\n  <div class=\"hwf-top\">\n    <div class=\"hwf-brand\"><strong>Loseless, done-for-you affiliate agency · Affiliate Consulting partner</strong><span>© 2026 · For creators and infopreneurs</span></div>\n    <nav class=\"hwf-col\" aria-label=\"The service\"><h3>The service</h3><ul><li><a href=\"#methode\">How it works</a></li><li><a href=\"#modele\">The model</a></li><li><a href=\"#preuve\">Proof</a></li></ul></nav>\n    <nav class=\"hwf-col\" aria-label=\"Questions\"><h3>Questions</h3><ul><li><a href=\"#faq\">FAQ</a></li><li><a href=\"reserver-en.html\">Get in touch</a></li></ul></nav>\n    <nav class=\"hwf-col\" aria-label=\"Legal\"><h3>Legal</h3><ul><li><a href=\"mentions-legales-en.html\">Legal notice</a></li><li><a href=\"confidentialite-en.html\">Privacy</a></li><li><a href=\"mailto:contact@loseless.agency\">Contact</a></li></ul></nav>\n  </div>\n  <div class=\"hwf-rule\"><span>We only win when you win.</span><button type=\"button\" class=\"hwf-up\" id=\"hautDePage\">Back to top ↑</button></div>\n";
var PIED_HTML = document.documentElement.lang === 'en' ? PIED_EN : PIED_FR;
// Pied de page : le logo Loseless imprimé en trame de points.
// Chaque point est dimensionné selon la part de la lettre qui couvre sa case ;
// la souris écarte les points (ressorts) qui chauffent vers l'orange, un clic envoie une onde.
(function () {
  var root = document.getElementById('pied');
  if (!root) return;
  if (!root.querySelector('canvas')) root.innerHTML = PIED_HTML;
  // Sur une autre page que l'accueil (ex. réservation), les ancres renvoient vers la page agence
  root.querySelectorAll('a[href^="#"]').forEach(function (a) { if (!document.querySelector(a.getAttribute('href'))) a.setAttribute('href', (document.documentElement.lang === 'en' ? 'agence-en.html' : 'agence.html') + a.getAttribute('href')); });
  root = document.getElementById('pied'), canvas = root.querySelector('canvas'), ctx = canvas.getContext('2d');
  if (root.dataset.trame === 'non') { document.getElementById('hautDePage').addEventListener('click', function () { if (window.__lenis) window.__lenis.scrollTo(0, { duration: 1.6 }); else scrollTo({ top: 0, behavior: 'smooth' }); }); return; }
  var reduit = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FOND = root.dataset.fond || '#0D0B0A', ENCRE = [246, 241, 235], ACCENT = root.dataset.point ? [parseInt(root.dataset.point.substr(1, 2), 16), parseInt(root.dataset.point.substr(3, 2), 16), parseInt(root.dataset.point.substr(5, 2), 16)] : [210, 64, 28], CHAUD = [255, 106, 61];
  var GAP = 6, RAYON = 90, CROP = .2, GRAIN = .5;
  var w = 0, h = 0, dpr = 1, px = -1e5, py = -1e5, raf = 0, visible = true, eveil = true, onde = { x: 0, y: 0, t: -1 };
  var points = new Float32Array(0), n = 0, grain = null, logo = new Image(), pret = false;
  logo.src = new URL('../../assets/logo/loseless-logo-horizontal-papier.svg', ICI).href;
  var symb = new Image(); if (root.dataset.mobile === 'symbole') { symb.src = new URL('../../assets/logo/lossless-symbole-papier.svg', ICI).href; symb.onload = function () { mise(); reveil(); }; }

  function rayonPoint(c, gap) { c = c < 0 ? 0 : c > 1 ? 1 : c; return Math.sqrt(c) * gap * .56; }
  function pas(x, y, vx, vy, hx, hy, px, py, r) {
    var dx = x - px, dy = y - py, d2 = dx * dx + dy * dy;
    if (r > 0 && d2 < r * r) { var d = Math.sqrt(d2) + .001, f = (1 - d / r) * 2.6; vx += dx / d * f; vy += dy / d * f; }
    vx = (vx + (hx - x) * .05) * .84; vy = (vy + (hy - y) * .05) * .84;
    return [x + vx, y + vy, vx, vy];
  }

  function mise() {
    if (!pret) return;
    var rect = root.getBoundingClientRect();
    w = Math.max(1, Math.round(rect.width)); h = Math.max(1, Math.round(rect.height));
    dpr = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    var m = document.createElement('canvas'); m.width = w; m.height = h;
    var mc = m.getContext('2d', { willReadFrequently: true });
    if (w < 720 && root.dataset.mobile === 'symbole' && symb.complete && symb.naturalWidth) {
      // Symbole entier, posé au-dessus du bas : aucune coupe nette en bas de page (barre de Safari sur iPhone)
      var sz = Math.min(w * .8, h * .5); mc.drawImage(symb, (w - sz) / 2, h - sz - w * .09, sz, sz);
    } else {
      var lw = w * .96, lh = lw * 724 / 4293;
      mc.drawImage(logo, (w - lw) / 2, h + lh * CROP - lh, lw, lh);
    }
    var img = mc.getImageData(0, 0, w, h).data;
    var gap = GAP, cols = Math.ceil(w / gap), rows = Math.ceil(h / gap), tmp = [];
    for (var gy = 0; gy < rows; gy++) for (var gx = 0; gx < cols; gx++) {
      var somme = 0, rouge = 0;
      for (var sy = 0; sy < 3; sy++) for (var sx = 0; sx < 3; sx++) {
        var x = Math.min(w - 1, Math.floor(gx * gap + (sx + .5) * gap / 3)), y = Math.min(h - 1, Math.floor(gy * gap + (sy + .5) * gap / 3));
        var k = (y * w + x) * 4, a = img[k + 3]; somme += a;
        if (a > 40 && img[k] - img[k + 2] > 80) rouge++;
      }
      var cov = somme / (9 * 255); if (cov < .06) continue;
      var hx = gx * gap + gap / 2, hy = gy * gap + gap / 2;
      tmp.push(hx, hy, 0, 0, hx, hy, rayonPoint(cov, gap), rouge > 2 ? 1 : 0);
    }
    points = new Float32Array(tmp); n = tmp.length / 8;
    grain = document.createElement('canvas'); grain.width = grain.height = 256;
    var g = grain.getContext('2d'), id = g.createImageData(256, 256);
    for (var i = 0; i < id.data.length; i += 4) { var v = Math.random() * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = Math.random() < .5 ? 0 : 255; }
    g.putImageData(id, 0, 0);
    eveil = true;
  }

  function dessine(t) {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (FOND === 'transparent') ctx.clearRect(0, 0, w, h); else { ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h); }
    var r = reduit ? 0 : RAYON, age = onde.t < 0 ? 1e9 : t - onde.t, rr = age * .9, bouge = false;
    for (var i = 0; i < n; i++) {
      var j = i * 8, x = points[j], y = points[j + 1], vx = points[j + 2], vy = points[j + 3], hx = points[j + 4], hy = points[j + 5];
      if (!reduit) {
        if (age < 900) {
          var dx = hx - onde.x, dy = hy - onde.y, d = Math.sqrt(dx * dx + dy * dy) + .001, bande = 1 - Math.min(1, Math.abs(d - rr) / 26);
          if (bande > 0) { var f = bande * 3.2 * (1 - age / 900); vx += dx / d * f; vy += dy / d * f; }
        }
        var s = pas(x, y, vx, vy, hx, hy, px, py, r); x = s[0]; y = s[1]; vx = s[2]; vy = s[3];
        if (Math.abs(vx) + Math.abs(vy) > .02 || Math.abs(x - hx) + Math.abs(y - hy) > .05) bouge = true; else { x = hx; y = hy; vx = 0; vy = 0; }
        points[j] = x; points[j + 1] = y; points[j + 2] = vx; points[j + 3] = vy;
      }
      var base = points[j + 7] ? ACCENT : ENCRE, c = Math.min(1, Math.hypot(x - hx, y - hy) / 28);
      ctx.fillStyle = 'rgb(' + Math.round(base[0] + (CHAUD[0] - base[0]) * c) + ',' + Math.round(base[1] + (CHAUD[1] - base[1]) * c) + ',' + Math.round(base[2] + (CHAUD[2] - base[2]) * c) + ')';
      ctx.beginPath(); ctx.arc(x, y, points[j + 6], 0, 6.2832); ctx.fill();
    }
    if (grain && FOND !== 'transparent') {
      ctx.globalAlpha = GRAIN * .09; ctx.globalCompositeOperation = 'overlay';
      ctx.fillStyle = ctx.createPattern(grain, 'repeat'); ctx.fillRect(0, 0, w, h);
      ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
    }
    eveil = bouge || age < 900 || px > -1e4;
  }
  function boucle(t) { raf = 0; if (!visible) return; dessine(t); if (eveil) raf = requestAnimationFrame(boucle); }
  function reveil() { eveil = true; if (!raf && visible) raf = requestAnimationFrame(boucle); }
  function local(e) { var b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; }

  root.addEventListener('pointermove', function (e) { var p = local(e); px = p[0]; py = p[1]; reveil(); });
  root.addEventListener('pointerleave', function () { px = py = -1e5; reveil(); });
  root.addEventListener('pointerdown', function (e) { if (reduit || e.target.closest('a,button')) return; var p = local(e); onde = { x: p[0], y: p[1], t: performance.now() }; reveil(); });
  new ResizeObserver(function () { mise(); reveil(); }).observe(root);
  new IntersectionObserver(function (en) { visible = en[0] ? en[0].isIntersecting : true; if (visible) reveil(); }).observe(root);
  // Quand le pied est à l'écran, le fond de la page et une fine bande fixe en bas d'écran prennent sa couleur :
  // Safari sur iPhone colore la zone sous sa barre avec ces couleurs, au lieu d'une bande claire.
  var bas = document.createElement('div'); bas.className = 'hwf-bas'; bas.setAttribute('aria-hidden', 'true'); document.body.appendChild(bas);
  new IntersectionObserver(function (en) { var vu = !!(en[0] && en[0].isIntersecting); document.documentElement.style.backgroundColor = vu ? FOND : ''; bas.classList.toggle('on', vu); }).observe(root);
  logo.onload = function () { pret = true; mise(); reveil(); };
  document.getElementById('hautDePage').addEventListener('click', function () { if (window.__lenis) window.__lenis.scrollTo(0, { duration: 1.6 }); else scrollTo({ top: 0, behavior: 'smooth' }); });
})();
