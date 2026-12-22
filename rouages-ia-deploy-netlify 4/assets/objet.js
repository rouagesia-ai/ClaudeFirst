/* Rouages IA : l'affiche animée de l'accueil.
   Neuf panneaux, neuf lettres : ROUAGES IA, dessinées avec le même module.
   Un module est un carré dont chaque coin s'arrondit : il passe d'une lettre à un motif sans coupure.
   Par-dessus, une encre usée : des dégradés en points traversent les lettres.
   Canvas 2D, sans librairie. Moins d'animations demandé : une seule image fixe. */
(function(){
  var box = document.querySelector('.objet');
  if (!box) return;
  var cv = document.createElement('canvas'), c = cv.getContext('2d');
  if (!c) return;
  cv.setAttribute('aria-hidden', 'true');
  box.appendChild(cv);

  var NOIR = '#0B0B0C', CRAIE = '#F3F1EC', ROUGE = '#DB4A40';
  var N = 5, COLS = 4, ROWS = 3;
  /* [fond, encre] */
  var TONS = {n:[NOIR, CRAIE], c:[CRAIE, NOIR], r:[ROUGE, NOIR]};

  /* # plein, . vide, a b c d = un coin arrondi (haut gauche, haut droit, bas droit, bas gauche) */
  var LETTRES = {
    R:['####b','##.##','####c','##d#b','##.##'],
    O:['a###b','##.##','##.##','##.##','d###c'],
    U:['##.##','##.##','##.##','##.##','d###c'],
    A:['a###b','##.##','#####','##.##','##.##'],
    G:['a####','##...','##.##','##.##','d###c'],
    E:['#####','##...','####.','##...','#####'],
    S:['a####','##...','d###b','...##','####c'],
    I:['#####','.###.','.###.','.###.','#####']
  };
  /* Un module : largeur, hauteur, puis l'arrondi des quatre coins (0 à 1) */
  var MOD = {'#':[1,1,0,0,0,0], '.':[0,0,.5,.5,.5,.5], a:[1,1,1,0,0,0], b:[1,1,0,1,0,0], c:[1,1,0,0,1,0], d:[1,1,0,0,0,1]};
  function lettre(l){ return function(x, y){ return MOD[LETTRES[l][y].charAt(x)]; }; }
  var MOTIFS = {
    points:function(x, y){ var s = 1 - .2 * Math.max(Math.abs(x - 2), Math.abs(y - 2)) * 1.6; return [s,s,.5,.5,.5,.5]; },
    feuilles:function(x, y){ return (x + y) % 2 ? [1,1,1,0,1,0] : [1,1,0,1,0,1]; },
    vagues:function(x, y){ return [[1,1,1,0,0,0],[1,1,0,1,0,0],[1,1,0,0,1,0],[1,1,0,0,0,1]][(x + y * 3) % 4]; },
    pilules:function(x, y){ return x % 2 ? [.62,1,y ? 0 : .5,y ? 0 : .5,y === 4 ? .5 : 0,y === 4 ? .5 : 0] : [.9,.9,.5,.5,.5,.5]; }
  };
  /* Des motifs dessinés d'un trait, qui tournent ou respirent sans arrêt */
  var TRACES = {
    disque:function(s){
      c.beginPath(); c.arc(s / 2, s / 2, s * .42, 0, 7); c.fill();
    },
    fenetres:function(s, t){
      var u = s * .25, g = s * .095, p = Math.floor(t * 1.4) % 9, i, j, a, b;
      for (i = 0; i < 9; i++) for (j = 0; j < 9; j++) {
        if (i === p) continue;
        a = g + (i % 3) * u * 1.12; b = g + Math.floor(i / 3) * u * 1.12;
        c.fillRect(a + (j % 3) * u / 3, b + Math.floor(j / 3) * u / 3, u / 3 - s * .008, u / 3 - s * .008);
      }
    },
    rayons:function(s, t){
      c.save(); c.translate(s / 2, s / 2); c.rotate(t * .12);
      for (var i = 0; i < 24; i++) { var l = s * (i % 2 ? .30 : .45), w = s * (i % 3 ? .011 : .024); c.rotate(Math.PI / 12); c.beginPath(); c.moveTo(0, 0); c.lineTo(l, -w); c.lineTo(l, w); c.fill(); }
      c.restore();
    },
    oeil:function(s, t){
      var o = .5 + .5 * Math.min(1, Math.abs(Math.sin(t * .55)) * 4), r = s * .45, h = r * o;
      c.beginPath(); c.moveTo(s / 2 - r, s / 2); c.quadraticCurveTo(s / 2, s / 2 - h * 2, s / 2 + r, s / 2); c.quadraticCurveTo(s / 2, s / 2 + h * 2, s / 2 - r, s / 2);
      var x = s / 2 + Math.sin(t * .8) * s * .07;
      c.moveTo(x + s * .2, s / 2); c.arc(x, s / 2, s * .2 * o, 0, 7, true); c.moveTo(x + s * .1, s / 2); c.arc(x, s / 2, s * .1 * o, 0, 7);
      c.fill('evenodd');
    },
    cercles:function(s, t){
      c.save(); c.beginPath(); c.rect(0, 0, s, s); c.clip(); c.lineWidth = s * .034;
      for (var i = 0; i < 16; i++) { var r = ((i + t * .35) % 16) * s * .075; c.beginPath(); c.arc(0, s, r, 0, 7); c.stroke(); }
      c.restore();
    }
  };

  /* Panneaux : colonne, ligne, côté, lettre, ton, vitesse du dégradé (0 = encre nette) */
  var cases = [
    [0,0,2,'R','c',.045], [2,0,1,'O','n',0], [3,0,1,'U','r',.08],
    [2,1,1,'A','r',0], [3,1,1,'G','c',-.07],
    [0,2,1,'E','n',.09], [1,2,1,'S','r',-.06], [2,2,1,'I','c',0], [3,2,1,'A','n',.07]
  ].map(function(b, i){
    var e = {f:lettre(b[3]), ton:b[4]};
    return {x:b[0], y:b[1], n:b[2], v:b[5], i:i, base:e, cur:e, next:null, t0:0, back:0, sens:0};
  });
  var noms = ['rayons','feuilles','disque','points','oeil','pilules','cercles','vagues','fenetres'], tour = 0;

  /* L'encre : une bande de points, dense au centre et perdue vers les bords, plus quelques manques */
  var BL = 420, BH = 300, bandes = {}, usure = {};
  function grain(ton, f, L2, H2){
    var a = document.createElement('canvas'), x, y, g; a.width = L2; a.height = H2; g = a.getContext('2d'); g.fillStyle = ton;
    for (y = 0; y < H2; y++) for (x = 0; x < L2; x++) if (Math.random() < f(y / H2)) g.fillRect(x, y, 1, 1);
    return a;
  }
  [NOIR, CRAIE, ROUGE].forEach(function(ton){
    bandes[ton] = grain(ton, function(v){ var d = Math.abs(v - .5) * 2; return Math.pow(1 - d, 1.7) * 1.05; }, BL, BH);
    usure[ton] = grain(ton, function(){ return .012; }, BL, BL);
  });

  var s = 0, jeu = 6, ox = 0, oy = 0, w = 0, h = 0, k = 1;
  function size(){
    w = box.clientWidth; h = box.clientHeight; k = Math.min(window.devicePixelRatio || 1, 2);
    cv.width = Math.round(w * k); cv.height = Math.round(h * k);
    var foot = document.querySelector('.hero-foot'), bas = foot ? foot.offsetTop : h * .8, large = w > 760;
    var haut = large ? 100 : 84, dispo = bas - haut - (large ? 44 : 34), marge = large ? w * .05 : 20;
    jeu = large ? 6 : 4;
    s = Math.floor(Math.min((w - marge * 2 - jeu * (COLS - 1)) / COLS, (dispo - jeu * (ROWS - 1)) / ROWS));
    ox = Math.round(large ? w - marge - s * COLS - jeu * (COLS - 1) : (w - s * COLS - jeu * (COLS - 1)) / 2);
    oy = Math.round(haut + (dispo - s * ROWS - jeu * (ROWS - 1)) / (large ? 2 : 2.4));
  }
  function ease(x){ x = x < 0 ? 0 : x > 1 ? 1 : x; return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }

  function module(x, y, u, m){
    var a = u * m[0], b = u * m[1]; if (a < .4 || b < .4) return;
    var q = Math.min(a, b), l = x + (u - a) / 2, t = y + (u - b) / 2, r = l + a, d = t + b;
    /* un demi-pixel de recouvrement : pas de fil entre deux modules pleins */
    if (m[0] > .99) r += .5; if (m[1] > .99) d += .5;
    c.moveTo(l + m[2] * q, t);
    c.lineTo(r - m[3] * q, t); if (m[3]) c.arcTo(r, t, r, t + m[3] * q, m[3] * q);
    c.lineTo(r, d - m[4] * q); if (m[4]) c.arcTo(r, d, r - m[4] * q, d, m[4] * q);
    c.lineTo(l + m[5] * q, d); if (m[5]) c.arcTo(l, d, l, d - m[5] * q, m[5] * q);
    c.lineTo(l, t + m[2] * q); if (m[2]) c.arcTo(l, t, l + m[2] * q, t, m[2] * q);
    c.closePath();
  }
  function dessin(q, e, t, vers, p, sens){
    var s = q.s;
    var ton = TONS[e.ton]; c.fillStyle = ton[0]; c.fillRect(0, 0, s, s); c.fillStyle = c.strokeStyle = ton[1];
    if (e.trace) { e.trace(s, t); encre(q, e, t); return; }
    var g = s * .13, u = (s - g * 2) / N, x, y, i, m, n, o, z = [];
    c.beginPath();
    for (y = 0; y < N; y++) for (x = 0; x < N; x++) {
      m = e.f(x, y);
      if (vers) {
        o = ease(p * 1.9 - ((sens & 1 ? x : N - 1 - x) + (sens & 2 ? y : N - 1 - y)) * .11); n = vers.f(x, y); z = [];
        for (i = 0; i < 6; i++) z[i] = m[i] + (n[i] - m[i]) * o;
        m = z;
      }
      module(g + x * u, g + y * u, u, m);
    }
    c.fill(); encre(q, e, t);
  }
  function encre(q, e, t){
    var s = q.s, ton = TONS[e.ton], v = q.v, i, y, h2, u = s * .011;
    /* l'encre manque par endroits */
    c.drawImage(usure[ton[0]], (q.i * 37) % 60, (q.i * 53) % 60, s / 1.4, s / 1.4, 0, 0, s, s);
    if (v) {
      /* une bande efface l'encre en traversant la lettre, une autre remonte du bas du panneau */
      h2 = s * .62; y = ((q.i * .37 + t * v) % 1 + 1) % 1 * (s + h2) - h2;
      c.save(); c.beginPath(); c.rect(0, 0, s, s); c.clip();
      c.drawImage(bandes[ton[0]], 0, 0, Math.min(BL, s / 1.4), BH, 0, y, s, h2);
      c.drawImage(bandes[ton[1]], 0, 0, Math.min(BL, s / 1.4), BH, 0, s - h2 * .3, s, h2 * .6);
      c.restore();
    }
    /* repères d'imprimeur dans la marge */
    c.fillStyle = ton[1];
    if (q.i % 3 === 0) for (i = 0; i < 3; i++) c.fillRect(s - s * .05 - i * u * 2.2, s * .035, u, s * .06);
    if (q.i % 3 === 1) { c.beginPath(); c.arc(s * .05, s * .06, s * .02, 0, 7); c.arc(s * .092, s * .06, s * .02, 0, 7); c.fill(); }
    if (q.i % 3 === 2) c.fillRect(s * .035, s * .05, s * .2, u);
  }
  function volet(q, e, t, p, sens){
    var s = q.s;
    /* le nouveau dessin arrive en cinq bandes décalées */
    for (var i = 0; i < N; i++) {
      var o = ease(p * 1.6 - i * .15); if (!o) continue;
      c.save(); c.beginPath(); var b = s / N;
      if (sens & 1) c.rect(sens & 2 ? 0 : s * (1 - o), i * b, s * o + .5, b + .5); else c.rect(i * b, sens & 2 ? 0 : s * (1 - o), b + .5, s * o + .5);
      c.clip(); dessin(q, e, t); c.restore();
    }
  }
  var DUREE = 1.25;
  function draw(t){
    c.setTransform(k, 0, 0, k, 0, 0); c.clearRect(0, 0, w, h);
    cases.forEach(function(q){
      q.s = q.n * s + (q.n - 1) * jeu;
      c.save(); c.translate(ox + q.x * (s + jeu), oy + q.y * (s + jeu)); c.beginPath(); c.rect(0, 0, q.s, q.s); c.clip();
      var p = q.next ? (t - q.t0) / DUREE : 0;
      if (p >= 1) { q.cur = q.next; q.next = null; }
      if (!q.next) dessin(q, q.cur, t);
      else if (q.cur.f && q.next.f && q.cur.ton === q.next.ton) dessin(q, q.cur, t, q.next, p, q.sens);
      else { dessin(q, q.cur, t); volet(q, q.next, t, p, q.sens); }
      c.restore();
    });
  }
  function change(i, t){
    var q = cases[i]; if (q.next) return;
    tour++; q.t0 = t; q.sens = tour % 4;
    if (q.cur !== q.base) { q.next = q.base; return; }
    var ton = tour % 3 ? q.base.ton : {n:'c', c:'n', r:'n'}[q.base.ton];
    var nom = noms[tour % noms.length];
    q.next = {f:MOTIFS[nom], trace:TRACES[nom], ton:ton};
    q.back = t + 3.4;
  }

  size();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ size(); if (fixe) draw(4); });
  var fixe = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (fixe) { draw(4); window.addEventListener('resize', function(){ size(); draw(4); }); return; }

  var seen = true, raf = 0, last = 0, t = 4, prochain = 5, ordre = [1,6,0,4,8,2,7,3,5], rang = 0;
  function loop(ms){
    raf = 0; if (last) t += Math.min(.05, (ms - last) / 1000); last = ms;
    cases.forEach(function(q, i){ if (q.cur !== q.base && !q.next && t > q.back) change(i, t); });
    if (t > prochain) { prochain = t + 1.15; change(ordre[rang++ % 9], t); }
    draw(t);
    if (seen && !document.hidden) raf = requestAnimationFrame(loop); else last = 0;
  }
  function go(){ if (!raf) raf = requestAnimationFrame(loop); }
  window.addEventListener('resize', size);
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ seen = e[0].isIntersecting; if (seen) go(); }).observe(box);
  document.addEventListener('visibilitychange', go);
  /* La case sous la souris se transforme */
  var sous = -1;
  box.addEventListener('pointermove', function(e){
    var r = box.getBoundingClientRect(), x = e.clientX - r.left - ox, y = e.clientY - r.top - oy, i = -1;
    cases.forEach(function(q){ var a = x - q.x * (s + jeu), b = y - q.y * (s + jeu); if (a >= 0 && b >= 0 && a < q.s && b < q.s) i = q.i; });
    if (i !== sous) { sous = i; if (i >= 0) change(i, t); }
  }, {passive:true});
  go();
})();
