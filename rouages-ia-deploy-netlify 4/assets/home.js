/* Rouages IA — accueil : train d'engrenages, mot qui change, index des services,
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

  /* ---------- Train d'engrenages du héros ---------- */
  var svg = document.getElementById('gearTrain');
  var gears = [];
  var kick = 0;
  if (svg) {
    var NS = 'http://www.w3.org/2000/svg';
    var M = 8; // module : taille des dents, identique pour que les dents s'engrènent
    function gearPath(n){
      var r = n * M / 2, ra = r + M, rr = r - 1.25 * M, p = 2 * Math.PI / n;
      var hwr = p * 0.29, hwt = p * 0.16, d = '';
      for (var i = 0; i < n; i++) {
        var c = i * p;
        var pts = [[rr, c - hwr], [ra, c - hwt], [ra, c + hwt], [rr, c + hwr]];
        pts.forEach(function(q, j){
          d += (i === 0 && j === 0 ? 'M' : 'L') + (q[0] * Math.cos(q[1])).toFixed(2) + ' ' + (q[0] * Math.sin(q[1])).toFixed(2) + ' ';
        });
        var next = c + p - hwr;
        d += 'A' + rr.toFixed(2) + ' ' + rr.toFixed(2) + ' 0 0 1 ' + (rr * Math.cos(next)).toFixed(2) + ' ' + (rr * Math.sin(next)).toFixed(2) + ' ';
      }
      return d + 'Z';
    }
    function el(name, attrs, parent){
      var e = document.createElementNS(NS, name);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      (parent || svg).appendChild(e);
      return e;
    }
    /* n = nombre de dents, mesh = engrenage voisin, ang = direction depuis le voisin (degrés) */
    var spec = [
      {n:30, x:196, y:262, cls:'g-brass', holes:5},
      {n:16, mesh:0, ang:-28, cls:'g-ink', holes:0},
      {n:22, mesh:1, ang:62, cls:'g-steel', holes:5},
      {n:12, mesh:0, ang:128, cls:'g-paper', holes:0}
    ];
    spec.forEach(function(s, i){
      s.r = s.n * M / 2;
      s.p = 2 * Math.PI / s.n;
      if (s.mesh !== undefined) {
        var o = spec[s.mesh], th = s.ang * Math.PI / 180, dist = o.r + s.r;
        s.x = o.x + dist * Math.cos(th);
        s.y = o.y + dist * Math.sin(th);
        s.th = th;
      }
      var g = el('g', {'class':'gear'});
      el('path', {d:gearPath(s.n), 'class':'g-body ' + s.cls}, g);
      for (var h = 0; h < s.holes; h++) {
        var a = h * 2 * Math.PI / s.holes;
        el('circle', {cx:(s.r * 0.6 * Math.cos(a + 0.6)).toFixed(2), cy:(s.r * 0.6 * Math.sin(a + 0.6)).toFixed(2), r:(s.r * 0.13).toFixed(2), 'class':'g-hole'}, g);
      }
      el('circle', {cx:0, cy:0, r:(s.r * (s.holes ? 0.36 : 0.5)).toFixed(2), 'class':'g-hub'}, g);
      el('circle', {cx:0, cy:0, r:5, 'class':'g-axle'}, g);
      s.g = g; s.rot = 0;
      gears.push(s);
      var lab = document.querySelector('.gear-labels .gl-' + i);
      if (lab) { lab.style.left = (s.x / 5.6) + '%'; lab.style.top = (s.y / 5.6) + '%'; }
    });
    /* Rotation : chaque engrenage suit son voisin (rapport des dents, dents dans les creux) */
    function place(rotA){
      gears[0].rot = rotA;
      for (var i = 1; i < gears.length; i++) {
        var s = gears[i], o = gears[s.mesh], th = s.th;
        s.rot = th + Math.PI - s.p * (0.5 - (th - o.rot) / o.p);
      }
      gears.forEach(function(s){
        s.g.setAttribute('transform', 'translate(' + s.x.toFixed(2) + ' ' + s.y.toFixed(2) + ') rotate(' + (s.rot * 180 / Math.PI).toFixed(3) + ')');
      });
    }
    var angle = 0;
    place(angle);
    if (!reduce) {
      var last = performance.now(), lastY = window.scrollY, vel = 0, visible = true;
      if (hasIO) new IntersectionObserver(function(e){ visible = e[0].isIntersecting; }, {threshold:0}).observe(svg);
      (function frame(now){
        var dt = Math.min(64, now - last) / 1000; last = now;
        var y = window.scrollY; vel += (y - lastY) * 0.004; lastY = y; vel *= 0.92;
        kick *= 0.94;
        if (visible) { angle += dt * (0.12 + kick) + vel * 0.05; place(angle); }
        requestAnimationFrame(frame);
      })(last);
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
