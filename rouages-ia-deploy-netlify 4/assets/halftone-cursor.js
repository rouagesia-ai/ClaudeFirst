/* Rouages IA : effet halftone sous la souris, sur toutes les pages. */
/* Halftone sous la souris : une traînée de points laiton qui grossissent
   là où passe le curseur puis s'effacent. Souris seulement (pas au toucher),
   coupé par prefers-reduced-motion. Ne dessine que pendant le mouvement. */
(function(){
  if (!window.matchMedia || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var cv = document.createElement('canvas'); cv.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:90'; cv.setAttribute('aria-hidden','true');
  document.body.appendChild(cv);
  var ctx = cv.getContext('2d'), dpr = Math.min(window.devicePixelRatio || 1, 2);
  // Accueil : gros points. Autres pages : plus petit et différent (fines lignes).
  var accueil = /^\/(en\/?)?(index\.html)?$/.test(location.pathname);
  var CELL = accueil ? 14 : 8, RAYON = accueil ? 70 : 40, cells = new Map(), raf = 0, lx = null, ly = null;
  function size(){ cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; ctx.setTransform(dpr,0,0,dpr,0,0); }
  size(); addEventListener('resize', size);
  function stamp(x, y){
    var r = Math.ceil(RAYON / CELL);
    var ci = Math.round(x / CELL), cj = Math.round(y / CELL);
    for (var i = ci - r; i <= ci + r; i++) for (var j = cj - r; j <= cj + r; j++){
      var dx = i * CELL - x, dy = j * CELL - y, d = Math.sqrt(dx*dx + dy*dy) / RAYON;
      if (d >= 1) continue;
      var k = i + ',' + j, v = 1 - d * d;
      if ((cells.get(k) || 0) < v) cells.set(k, v);
    }
  }
  function frame(){
    ctx.clearRect(0, 0, innerWidth, innerHeight);
    ctx.fillStyle = '#B8823D';
    cells.forEach(function(v, k){
      var p = k.split(','), x = p[0] * CELL, y = p[1] * CELL;
      if (accueil){ ctx.beginPath(); ctx.arc(x, y, CELL * 0.48 * v, 0, 6.2832); ctx.fill(); }
      else { var hh = Math.max(0.6, CELL * 0.45 * v); ctx.fillRect(x - CELL / 2, y - hh / 2, CELL, hh); }
      v -= 0.035; if (v <= 0.05) cells.delete(k); else cells.set(k, v);
    });
    raf = cells.size ? requestAnimationFrame(frame) : 0;
  }
  addEventListener('mousemove', function(e){
    var x = e.clientX, y = e.clientY;
    if (lx !== null){ // remplit le trajet quand la souris va vite
      var n = Math.min(12, Math.ceil(Math.hypot(x - lx, y - ly) / (CELL * 2)));
      for (var s = 1; s <= n; s++) stamp(lx + (x - lx) * s / n, ly + (y - ly) * s / n);
    } else stamp(x, y);
    lx = x; ly = y;
    if (!raf) raf = requestAnimationFrame(frame);
  }, {passive: true});
  document.addEventListener('mouseleave', function(){ lx = ly = null; });
})();
