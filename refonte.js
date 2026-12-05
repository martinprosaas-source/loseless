// LOSELESS — refonte « pro » : apparitions au scroll + bordure du header. Rien d'autre.
(() => {
  const header = document.querySelector('.header');
  const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 8);
  onScroll();
  addEventListener('scroll', onScroll, { passive: true });

  const els = document.querySelectorAll('.reveal');
  // ?capture : tout afficher d'un coup (captures d'écran)
  if (location.search.includes('capture')) { els.forEach((e) => e.classList.add('is-in')); return; }
  if (!('IntersectionObserver' in window)) { els.forEach((e) => e.classList.add('is-in')); return; }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target;
      // léger décalage entre éléments voisins d'un même bloc
      const freres = [...el.parentElement.children].filter((c) => c.classList.contains('reveal'));
      el.style.transitionDelay = `${Math.min(freres.indexOf(el), 4) * 70}ms`;
      el.classList.add('is-in');
      io.unobserve(el);
    });
  }, { rootMargin: '0px 0px -8% 0px' });
  els.forEach((e) => io.observe(e));
})();
