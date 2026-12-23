/* Rouages IA : le passage d'une page à l'autre.
   Chaque page reste une vraie page, avec sa propre adresse. Le navigateur fait la transition
   (View Transitions entre documents); s'il ne sait pas le faire, la page s'ouvre normalement.
   Le point rouge part du clic, le dessin de la page d'arrivée se monte autour de lui, module par
   module, puis va se poser à sa place. Styles : fin de theme.css.
   Chargé dans <head> sans defer : pagereveal survient avant le premier affichage. */
(function(){
  var html = document.documentElement, clic = null, vu = false, enCours = null, coupe = false;

  /* Place de la grande lettre de l'accueil (utilisée aussi par objet.js) */
  window.placeLettre = function(box){
    var w = box.clientWidth, h = box.clientHeight, foot = document.querySelector('.hero-foot'), haut = foot ? foot.offsetTop : h * .8, s;
    /* ordi : même axe que la phrase */
    if (w > 760) { s = Math.min((h - 76) * .42, w * .22); return {s:s, x:w * .74 - s / 2, y:(foot ? haut + foot.offsetHeight / 2 : h / 2) - s / 2}; }
    s = Math.min(haut - 160, w * .42); return {s:s, x:(w - s) / 2, y:84 + (haut - 120 - s) / 2};
  };

  if (!('onpagereveal' in window)) return;

  /* Taille de la grille, modules, puis place du point rouge. Le R est celui de objet.js. */
  var DESSINS = {
    accueil:[5,'M0 0h1v1h-1zM1 0h1v1h-1zM2 0h1v1h-1zM3 0h1v1h-1zM4 0a1 1 0 0 1 1 1h-1zM0 1h1v1h-1zM1 1h1v1h-1zM3 1h1v1h-1zM4 1h1v1h-1zM0 2h1v1h-1zM1 2h1v1h-1zM2 2h1v1h-1zM3 2h1v1h-1zM5 2a1 1 0 0 1-1 1v-1zM0 3h1v1h-1zM1 3h1v1h-1zM3 3a1 1 0 0 1-1-1h1zM3 3h1v1h-1zM4 3a1 1 0 0 1 1 1h-1zM0 4h1v1h-1zM1 4h1v1h-1zM3 4h1v1h-1zM4 4h1v1h-1z',2.5,1.5],
    machines:[7,'M0 1a1 1 0 0 1 1-1v1zM1 0h1v1h-1zM2 0h1v1h-1zM4 0h1v1h-1zM5 0h1v1h-1zM6 0a1 1 0 0 1 1 1h-1zM0 1h1v1h-1zM1 1h1v1h-1zM2 1h1v1h-1zM4 1h1v1h-1zM5 1h1v1h-1zM6 1h1v1h-1zM0 2h1v1h-1zM1 2h1v1h-1zM2 2h1v1h-1zM4 2h1v1h-1zM5 2h1v1h-1zM6 2h1v1h-1zM0 4h1v1h-1zM1 4h1v1h-1zM2 4h1v1h-1zM4 4h1v1h-1zM5 4h1v1h-1zM6 4h1v1h-1zM0 5h1v1h-1zM1 5h1v1h-1zM2 5h1v1h-1zM4 5h1v1h-1zM5 5h1v1h-1zM6 5h1v1h-1zM1 7a1 1 0 0 1-1-1h1zM1 6h1v1h-1zM2 6h1v1h-1zM4 6h1v1h-1zM5 6h1v1h-1zM7 6a1 1 0 0 1-1 1v-1z',3.5,3.5],
    agents:[7,'M1 0h1v1h-1zM3 0h1v1h-1zM5 0h1v1h-1zM0 1h1v1h-1zM1 1h1v1h-1zM2 1h1v1h-1zM3 1h1v1h-1zM4 1h1v1h-1zM5 1h1v1h-1zM6 1h1v1h-1zM1 2h1v1h-1zM5 2h1v1h-1zM0 3h1v1h-1zM1 3h1v1h-1zM5 3h1v1h-1zM6 3h1v1h-1zM1 4h1v1h-1zM5 4h1v1h-1zM0 5h1v1h-1zM1 5h1v1h-1zM2 5h1v1h-1zM3 5h1v1h-1zM4 5h1v1h-1zM5 5h1v1h-1zM6 5h1v1h-1zM1 6h1v1h-1zM3 6h1v1h-1zM5 6h1v1h-1z',3.5,3.5]
  };

  function point(x, y, r){
    var p = document.createElement('i');
    p.className = 'passage-point'; p.setAttribute('aria-hidden', 'true');
    p.style.cssText = 'left:' + (x - r) + 'px;top:' + (y - r) + 'px;width:' + 2 * r + 'px;height:' + 2 * r + 'px';
    document.body.appendChild(p);
    return p;
  }
  function range(){
    html.classList.remove('passe', 'passe-dessin', 'passe-pose');
    document.querySelectorAll('.passage-point,.passage-dessin').forEach(function(n){ n.remove(); });
  }
  function chemin(u){ return u.pathname.replace(/\.html$/, '').replace(/index$/, ''); }
  /* retour en arrière ou changement de langue : un simple fondu */
  function discret(){
    var nav = performance.getEntriesByType('navigation')[0], ici = chemin(location), de;
    if (vu || !nav || nav.type !== 'navigate' || !document.referrer) return true;
    de = new URL(document.referrer);
    if (de.origin !== location.origin || chemin(de) === ici || location.hash) return true;
    return [].some.call(document.querySelectorAll('link[hreflang]'), function(l){ return chemin(new URL(l.href)) === chemin(de); });
  }
  function dessin(){
    var svg = document.querySelector('.ph-art .gl'), box = document.querySelector('.objet'), c, r, d;
    if (svg) {
      c = svg.querySelector('.gl-o'); r = svg.getBoundingClientRect();
      d = {n:7, d:svg.querySelector('.gl-f').getAttribute('d'), x:c ? +c.getAttribute('cx') : 3.5, y:c ? +c.getAttribute('cy') : 3.5};
      /* le dessin garde une marge de .05 module autour de la grille */
      if (c && r.width && r.top > 0 && r.bottom < innerHeight) d.place = {s:r.width * 7 / 7.1, x:r.left + r.width * .05 / 7.1, y:r.top + r.height * .05 / 7.1};
      return d;
    }
    c = DESSINS[box ? 'accueil' : /\/machines(\/|$)/.test(location.pathname) ? 'machines' : /\/(agents-ia|ai-agents)/.test(location.pathname) ? 'agents' : ''];
    if (!c) return null;
    d = {n:c[0], d:c[1], x:c[2], y:c[3]};
    if (box) d.place = placeLettre(box);
    return d;
  }

  /* Pendant le passage, les liens ne reçoivent pas les clics : on coupe l'animation et on transmet le clic. */
  addEventListener('pointerdown', function(){ if (enCours) { enCours.skipTransition(); enCours = null; coupe = true; } }, true);
  addEventListener('click', function(e){
    if (coupe && e.target === html) {
      var n = document.elementFromPoint(e.clientX, e.clientY), l = n && n.closest('a,button,summary,label');
      coupe = false; clic = [e.clientX, e.clientY];
      if (l) l.click();
      return;
    }
    coupe = false;
    if (e.detail) clic = [e.clientX, e.clientY]; else if (e.isTrusted) clic = null;
  }, true);

  addEventListener('pageswap', function(e){
    vu = true;
    if (!e.viewTransition) return;
    html.classList.add('passe');
    var a = document.activeElement, r;
    if (!clic && a && a !== document.body) { r = a.getBoundingClientRect(); clic = [r.left + r.width / 2, r.top + r.height / 2]; }
    if (clic) point(clic[0], clic[1], 7);
    clic = null;
  });

  addEventListener('pagereveal', function(e){
    range();
    if (!e.viewTransition) return;
    html.classList.add('passe');
    enCours = e.viewTransition;
    var fini = function(){ enCours = null; range(); dispatchEvent(new Event('passage-fini')); };
    e.viewTransition.finished.then(fini, fini);
    /* pas de point ni de dessin : l'ancien point s'efface avec le fondu */
    var d = !discret() && document.body && dessin();
    if (!d) return;
    var w = html.clientWidth, h = innerHeight, S = Math.round(Math.min(w * .56, h * .46, 460)), u = S / d.n, x = (w - S) / 2, y = (h - S) / 2, k = 0;
    var o = document.createElement('div'), px = x + d.x * u, py = y + d.y * u, p = d.place;
    o.className = 'passage-dessin'; o.setAttribute('aria-hidden', 'true');
    o.style.cssText = 'left:' + x + 'px;top:' + y + 'px;width:' + S + 'px;height:' + S + 'px';
    o.innerHTML = '<svg viewBox="0 0 ' + d.n + ' ' + d.n + '">' + d.d.match(/M[^M]+/g).map(function(m){
      var c = m.match(/^M([\d.]+) ([\d.]+)/);
      /* les modules se posent à partir du point rouge */
      return '<path d="' + m + '" style="animation-delay:' + Math.round(60 + 34 * Math.hypot(c[1] - d.x + .5, c[2] - d.y + .5)) + 'ms"/>';
    }).join('') + '</svg>';
    document.body.appendChild(o);
    point(px, py, u * (d.n === 5 ? .34 : .36));
    if (p) {
      k = p.s / S;
      html.style.setProperty('--px', (p.x - x).toFixed(1) + 'px'); html.style.setProperty('--py', (p.y - y).toFixed(1) + 'px');
      html.style.setProperty('--qx', (p.x + d.x * p.s / d.n - px).toFixed(1) + 'px'); html.style.setProperty('--qy', (p.y + d.y * p.s / d.n - py).toFixed(1) + 'px');
      html.style.setProperty('--pk', k.toFixed(4));
    }
    html.classList.add('passe-dessin', 'dessin-pose'); if (p) html.classList.add('passe-pose');
  });
})();
