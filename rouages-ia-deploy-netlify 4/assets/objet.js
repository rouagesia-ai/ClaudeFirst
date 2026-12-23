/* Rouages IA : la lettre de l'accueil.
   Une seule forme à la fois : ROUAGES IA s'écrit lettre par lettre, chacune se transforme en la suivante.
   Un module est un carré dont chaque coin s'arrondit. Un point rouge roule d'une lettre à l'autre.
   Canvas 2D, sans librairie. Moins d'animations demandé : une seule image fixe. */
(function(){
  var box = document.querySelector('.objet');
  if (!box) return;
  var cv = document.createElement('canvas'), c = cv.getContext('2d');
  if (!c) return;
  cv.setAttribute('aria-hidden', 'true');
  box.appendChild(cv);

  // 0,34 s par lettre : ne pas aller plus vite (limite de 3 clignotements par seconde, WCAG 2.3.1)
  var N = 5, TENUE = .06, PASSAGE = .28;
  /* # plein, . vide, a b c d = un coin arrondi (haut gauche, haut droit, bas droit, bas gauche)
     puis la case du point rouge : colonne, ligne */
  var FORMES = {
    R:['####b','##.##','####c','##d#b','##.##', 2,1],
    O:['a###b','##.##','##.##','##.##','d###c', 2,2],
    U:['##.##','##.##','##.##','##.##','d###c', 2,0],
    A:['a###b','##.##','#####','##.##','##.##', 2,4],
    G:['a####','##...','##.##','##.##','d###c', 3,1],
    E:['#####','##...','####.','##...','#####', 4,2],
    S:['a####','##...','d###b','...##','####c', 1,3],
    I:['#####','.###.','.###.','.###.','#####', 4,2],
    /* l'espace entre deux mots */
    ' ':['ooooo','ooooo','oo.oo','ooooo','ooooo', 2,2]
  };
  var MOT = 'ROUAGES IA ';
  /* Un module : taille, puis l'arrondi des quatre coins (0 à 1) */
  var MOD = {'#':[1,0,0,0,0], '.':[0,.5,.5,.5,.5], a:[1,1,0,0,0], b:[1,0,1,0,0], c:[1,0,0,1,0], d:[1,0,0,0,1], o:[.34,.5,.5,.5,.5]};

  var s = 0, ox = 0, oy = 0, w = 0, h = 0, k = 1;
  function size(){
    w = box.clientWidth; h = box.clientHeight; k = Math.min(window.devicePixelRatio || 1, 2);
    cv.width = Math.round(w * k); cv.height = Math.round(h * k);
    var foot = document.querySelector('.hero-foot'), haut = foot ? foot.offsetTop : h * .8;
    if (w > 760) {
      /* même axe que la phrase */
      s = Math.min((h - 76) * .42, w * .22); ox = w * .74 - s / 2; oy = (foot ? haut + foot.offsetHeight / 2 : h / 2) - s / 2;
    } else {
      s = Math.min(haut - 160, w * .42); ox = (w - s) / 2; oy = 84 + (haut - 120 - s) / 2;
    }
  }
  function ease(x){ x = x < 0 ? 0 : x > 1 ? 1 : x; return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
  function module(x, y, u, m){
    var a = u * m[0]; if (a < .4) return;
    var l = x + (u - a) / 2, t = y + (u - a) / 2, r = l + a, d = t + a;
    /* un demi-pixel de recouvrement : pas de fil entre deux modules pleins */
    if (m[0] > .99) { r += .5; d += .5; }
    c.moveTo(l + m[1] * a, t);
    c.lineTo(r - m[2] * a, t); if (m[2]) c.arcTo(r, t, r, t + m[2] * a, m[2] * a);
    c.lineTo(r, d - m[3] * a); if (m[3]) c.arcTo(r, d, r - m[3] * a, d, m[3] * a);
    c.lineTo(l + m[4] * a, d); if (m[4]) c.arcTo(l, d, l, d - m[4] * a, m[4] * a);
    c.lineTo(l, t + m[1] * a); if (m[1]) c.arcTo(l, t, l + m[1] * a, t, m[1] * a);
    c.closePath();
  }
  function draw(t){
    var pas = TENUE + PASSAGE, i = Math.floor(t / pas), p = (t - i * pas - TENUE) / PASSAGE;
    var A = FORMES[MOT.charAt(i % MOT.length)], B = FORMES[MOT.charAt((i + 1) % MOT.length)], u = s / N, x, y, j, m, n, o, z;
    c.setTransform(k, 0, 0, k, 0, 0); c.clearRect(0, 0, w, h); c.translate(ox, oy);
    c.fillStyle = '#F3F1EC'; c.beginPath();
    for (y = 0; y < N; y++) for (x = 0; x < N; x++) {
      m = MOD[A[y].charAt(x)];
      if (p > 0) {
        n = MOD[B[y].charAt(x)]; o = ease(p * 1.7 - (i % 2 ? x + y : N - 1 - x + y) * .0875); z = [];
        for (j = 0; j < 5; j++) z[j] = m[j] + (n[j] - m[j]) * o;
        m = z;
      }
      module(x * u, y * u, u, m);
    }
    c.fill();
    o = ease(p); c.fillStyle = '#DB4A40'; c.beginPath();
    c.arc((A[5] + (B[5] - A[5]) * o + .5) * u, (A[6] + (B[6] - A[6]) * o + .5) * u, u * .34, 0, 7); c.fill();
  }

  size();
  var fixe = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ size(); if (fixe) draw(0); });
  if (fixe) { draw(0); window.addEventListener('resize', function(){ size(); draw(0); }); return; }
  var seen = true, raf = 0, last = 0, t = 0;
  function loop(ms){
    raf = 0; if (last) t += Math.min(.05, (ms - last) / 1000); last = ms; draw(t);
    if (seen && !document.hidden) raf = requestAnimationFrame(loop); else last = 0;
  }
  function go(){ if (!raf) raf = requestAnimationFrame(loop); }
  window.addEventListener('resize', size);
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ seen = e[0].isIntersecting; if (seen) go(); }).observe(box);
  document.addEventListener('visibilitychange', go);
  go();
})();
