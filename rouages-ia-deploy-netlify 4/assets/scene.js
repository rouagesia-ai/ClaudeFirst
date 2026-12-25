/* Rouages IA : la scène de l'accueil, tirée de la série « Le quotidIAn ».
   Le point rouge saute du I au A, et l'humain le suit des yeux.
   Des images rendues d'avance se remplacent; seul le point bouge vraiment.
   Moins d'animations demandé : la première image reste fixe. */
(function(){
  var scene = document.querySelector('.scene');
  if (!scene || matchMedia('(prefers-reduced-motion:reduce)').matches) return;

  var DOSSIER = '/assets/theme/quotidian/', V = '?v=1';
  var petit = matchMedia('(max-width:760px),(max-aspect-ratio:1/1)');
  var cadre = scene.querySelector('.scene-in'), point = scene.querySelector('.scene-point');
  var REPOS = 2300, SAUT = 720;
  var images = {}, lot = '', chez = 'I', visible = true, attente = 0, enSaut = false;

  function ajoute(nom, classe){
    var im = new Image();
    im.alt = ''; im.className = classe; im.decoding = 'async';
    im.src = DOSSIER + lot + '-' + nom + '.webp' + V;
    cadre.insertBefore(im, point);
    images[nom] = im;
    return im.decode ? im.decode().catch(function(){}) : Promise.resolve();
  }
  function charge(){
    Object.keys(images).forEach(function(k){ images[k].remove(); });
    images = {};
    lot = petit.matches ? 'tel' : 'large';
    var ce = lot;
    return Promise.all([ajoute('A', 'scene-etat'), ajoute('milieu', 'scene-tete'), ajoute('clinI', 'scene-tete'), ajoute('clinA', 'scene-tete')])
      .then(function(){ return ce === lot; });
  }
  function montre(nom, oui){ if (images[nom]) images[nom].classList.toggle('on', oui); }

  // Une seule image complète à la fois : le tissage du site passe derrière
  function etat(qui){ montre('A', qui === 'A'); cadre.classList.toggle('chez-a', qui === 'A'); }

  // Le trajet : une parabole entre le dessus du I et le dessus du A (en % de l'image)
  function place(t){
    var s = getComputedStyle(cadre), n = function(v){ return parseFloat(s.getPropertyValue(v)); };
    var x0 = n('--ix'), y0 = n('--iy'), x1 = n('--ax'), y1 = n('--ay'), h = n('--saut');
    point.style.left = (x0 + (x1 - x0) * t) + '%';
    point.style.top = (y0 + (y1 - y0) * t - 4 * h * t * (1 - t)) + '%';
    point.style.transform = 'translate(-50%,-50%) rotate(' + Math.round(300 * t) + 'deg)';
  }
  function cligne(){
    if (enSaut) return;
    var n = 'clin' + chez;
    montre(n, true);
    setTimeout(function(){ montre(n, false); }, 130);
  }
  function saute(){
    if (enSaut) return;
    clearTimeout(attente);
    enSaut = true;
    var vers = chez === 'I' ? 'A' : 'I', debut = 0;
    montre('clinI', false); montre('clinA', false);
    requestAnimationFrame(function pas(t){
      if (!debut) debut = t;
      var p = Math.min(1, (t - debut) / SAUT);
      place(vers === 'A' ? p : 1 - p);
      montre('milieu', p > .22 && p < .78);
      if (p >= .5) etat(vers);
      if (p < 1) return requestAnimationFrame(pas);
      chez = vers; enSaut = false;
      suite();
    });
  }
  function suite(){
    clearTimeout(attente);
    if (!visible || document.hidden) return;
    setTimeout(cligne, REPOS * .45);
    attente = setTimeout(saute, REPOS);
  }

  function depart(){
    charge().then(function(bon){
      if (!bon) return;
      etat(chez);
      suite();
    });
  }
  if (document.readyState === 'complete') depart(); else addEventListener('load', depart);
  petit.addEventListener('change', function(){ clearTimeout(attente); place(chez === 'A' ? 1 : 0); depart(); });
  document.addEventListener('visibilitychange', suite);
  scene.addEventListener('click', function(){ if (images.A) saute(); });
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){
    visible = e[0].isIntersecting;
    if (!enSaut && images.A) suite();
  }).observe(scene);
})();
