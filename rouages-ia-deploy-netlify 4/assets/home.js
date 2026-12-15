/* Rouages IA — accueil : cartes animées du héros, mot qui change, index des services,
   avant/après, rouage du processus, carrousel des secteurs.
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

  /* ---------- Héros : une demande fictive passe d'une carte à l'autre, en boucle ---------- */
  var kick = 0;
  var flow = document.getElementById('heroFlow');
  if (flow) {
    var fcs = flow.querySelectorAll('.fc');
    var step = 0, timer = null;
    function paint(){
      fcs.forEach(function(c, i){ c.classList.toggle('on', i < step); });
      flow.style.setProperty('--draw', String(Math.max(0, step - 1) / (fcs.length - 1)));
    }
    function tick(){
      if (step < fcs.length) { step++; paint(); timer = setTimeout(tick, step === fcs.length ? 3200 : 1100); }
      else {
        flow.classList.add('out');
        timer = setTimeout(function(){ flow.classList.remove('out'); step = 0; paint(); timer = setTimeout(tick, 500); }, 600);
      }
    }
    if (reduce || !hasIO) { step = fcs.length; paint(); }
    else {
      paint();
      new IntersectionObserver(function(e){
        if (e[0].isIntersecting && !timer) timer = setTimeout(tick, 600);
        else if (!e[0].isIntersecting && timer) { clearTimeout(timer); timer = null; }
      }, {threshold:0.25}).observe(flow);
      /* léger relief qui suit la souris (ordinateur seulement) */
      if (window.matchMedia('(pointer:fine)').matches) {
        flow.addEventListener('pointermove', function(e){
          var r = flow.getBoundingClientRect();
          var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
          flow.style.transform = 'rotateY(' + (x * 6).toFixed(2) + 'deg) rotateX(' + (-y * 6).toFixed(2) + 'deg)';
        });
        flow.addEventListener('pointerleave', function(){ flow.style.transform = ''; });
      }
    }
  }

  /* ---------- Mot qui change dans le titre (synchronisé avec un coup de rouage) ---------- */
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
        kick = 2.4;
        if (idx === words.length) setTimeout(function(){
          list.style.transition = 'none'; idx = 0;
          list.style.transform = 'translateY(0)'; size();
        }, 750);
      }, 2600);
    }
  }

  if (!hasIO) return;

  /* ---------- Services : l'index de gauche suit la rangée visible ---------- */
  var idxLinks = document.querySelectorAll('.svc-index li');
  var cards = Array.prototype.slice.call(document.querySelectorAll('.svc-card'));
  var svcIO = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if (!e.isIntersecting) return;
      var i = cards.indexOf(e.target);
      idxLinks.forEach(function(li, j){ li.classList.toggle('on', i === j); });
    });
  }, {rootMargin:'-45% 0px -50% 0px'});
  cards.forEach(function(c){ svcIO.observe(c); });

  /* ---------- Une seule fois à l'arrivée : barré, barres de la démo, ligne du temps ---------- */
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
  document.querySelectorAll('.wont-list li, .mini-demo, .tl').forEach(function(n){ onceIO.observe(n); });

  /* ---------- Avant / après : curseur à glisser ---------- */
  var ba = document.querySelector('.ba');
  if (ba) {
    var range = ba.querySelector('.ba-range');
    var touched = false;
    function setPos(v){ ba.style.setProperty('--pos', v + '%'); }
    range.addEventListener('input', function(){ touched = true; setPos(range.value); });
    if (!reduce) {
      /* petit geste d'invitation, une fois, tant que la personne n'y a pas touché */
      var hint = new IntersectionObserver(function(entries){
        if (!entries[0].isIntersecting) return;
        hint.disconnect();
        var t0 = null;
        (function step(ts){
          if (touched) return;
          if (t0 === null) t0 = ts;
          var k = Math.min(1, (ts - t0) / 1600);
          var v = 50 + Math.sin(k * Math.PI * 2) * 22 * (1 - k * 0.3);
          if (k >= 1) v = 50;
          setPos(v.toFixed(1)); range.value = Math.round(v);
          if (k < 1) requestAnimationFrame(step);
        })(performance.now());
      }, {threshold:0.6});
      hint.observe(ba);
    }
  }

  /* ---------- Processus : le rouage roule le long de la ligne au défilement ---------- */
  var proc = document.querySelector('.process');
  if (proc && !reduce) {
    var ticking = false;
    function track(){
      ticking = false;
      var r = proc.getBoundingClientRect(), vh = window.innerHeight;
      var t = (vh * 0.9 - r.top) / (r.height * 0.75);
      proc.style.setProperty('--t', Math.max(0, Math.min(1, t)).toFixed(4));
    }
    window.addEventListener('scroll', function(){ if (!ticking) { ticking = true; requestAnimationFrame(track); } }, {passive:true});
    track();
  } else if (proc) { proc.style.setProperty('--t', '1'); }

  /* ---------- Carrousel des secteurs : flèches et glisser à la souris ---------- */
  var car = document.querySelector('.carousel');
  if (car) {
    function stepW(){ var c = car.querySelector('.sc'); return c ? c.getBoundingClientRect().width + 20 : 300; }
    document.querySelectorAll('.car-btn').forEach(function(b){
      b.addEventListener('click', function(){ car.scrollBy({left:stepW() * Number(b.getAttribute('data-dir')), behavior: reduce ? 'auto' : 'smooth'}); });
    });
    var down = false, sx = 0, sl = 0, moved = false;
    car.addEventListener('pointerdown', function(e){ if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = car.scrollLeft; });
    window.addEventListener('pointermove', function(e){
      if (!down) return;
      var dx = e.clientX - sx;
      if (Math.abs(dx) > 5) { moved = true; car.classList.add('dragging'); }
      car.scrollLeft = sl - dx;
    });
    window.addEventListener('pointerup', function(){ if (!down) return; down = false; setTimeout(function(){ car.classList.remove('dragging'); }, 0); });
    car.addEventListener('click', function(e){ if (moved) { e.preventDefault(); moved = false; } }, true);
  }
})();

/* Aperçu halftone : petit sélecteur A/B/C, seulement sur les aperçus Netlify et en local */
(function(){
  if (/(^|\.)rouagesia\.com$/.test(location.hostname)) return;
  var cur = document.documentElement.getAttribute('data-ht') || 'f';
  var box = document.createElement('div'); box.className = 'ht-switch';
  box.appendChild(document.createTextNode('Halftone :'));
  [['d','D photo + engrenage'],['e','E vague'],['f','F tout']].forEach(function(o){
    var a = document.createElement('a'); a.href = '?ht=' + o[0]; a.textContent = o[1];
    if (o[0] === cur) a.setAttribute('aria-current','true');
    box.appendChild(a);
  });
  document.body.appendChild(box);
})();

