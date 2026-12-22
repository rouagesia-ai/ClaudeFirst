/* Rouages IA — accueil : mot qui change dans le titre, apparitions.
   Tout reste lisible sans JS. Aucun mouvement automatique si l'utilisateur demande moins d'animations. */
(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;
  var lang = root.lang === 'en' ? 'en' : 'fr';
  var hasIO = 'IntersectionObserver' in window;
  if (!reduce && hasIO) root.classList.add('js-anim');
  window.addEventListener('load', function(){ root.classList.add('loaded'); });
  setTimeout(function(){ root.classList.add('loaded'); }, 1200);

  /* ---------- En-tête : ombre après le haut de page ---------- */
  var header = document.getElementById('siteHeader');
  function onScrollHeader(){ if (header) header.classList.toggle('scrolled', window.scrollY > 30); }
  window.addEventListener('scroll', onScrollHeader, {passive:true});
  onScrollHeader();

  /* ---------- Mot qui change dans le titre ---------- */
  var rot = document.querySelector('.hero-title .rot');
  if (rot) {
    var words = (rot.getAttribute('data-words-' + lang) || '').split('|').filter(Boolean);
    if (words.length > 1) {
      var sr = document.createElement('span');
      sr.className = 'sr-only'; sr.textContent = words[0];
      var list = document.createElement('span');
      list.className = 'rot-list'; list.setAttribute('aria-hidden', 'true');
      words.concat(words[0]).forEach(function(w){ var s = document.createElement('span'); s.textContent = w; s.style.width = 'max-content'; list.appendChild(s); });
      rot.innerHTML = ''; rot.appendChild(sr); rot.appendChild(list);
      var spans = list.children, idx = 0;
      function size(){ rot.style.width = spans[idx].getBoundingClientRect().width + 'px'; }
      size();
      window.addEventListener('resize', size);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(size);
      if (!reduce) setInterval(function(){
        if (document.hidden) return;
        idx++;
        list.style.transition = '';
        list.style.transform = 'translateY(' + (-idx * 1.02) + 'em)';
        size();
        if (idx === words.length) setTimeout(function(){
          list.style.transition = 'none'; idx = 0;
          list.style.transform = 'translateY(0)'; size();
        }, 750);
      }, 2600);
    }
  }

  if (!hasIO) return;

  /* ---------- Une seule fois à l'arrivée : barré, ligne du temps ---------- */
  var onceIO = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if (!e.isIntersecting) return;
      var t = e.target;
      t.classList.add('is-in');
      if (t.classList.contains('tl')) {
        t.querySelectorAll('li').forEach(function(li, k){ setTimeout(function(){ li.classList.add('on'); }, reduce ? 0 : 400 + k * 700); });
      }
      onceIO.unobserve(t);
    });
  }, {threshold:0.5});
  document.querySelectorAll('.wont-list li, .tl').forEach(function(n){ onceIO.observe(n); });
})();
