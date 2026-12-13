/* Rouages IA — accueil : onglets, apparition au défilement, aperçu du workflow.
   Aucun mouvement si l'utilisateur demande moins d'animations. */
(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Onglets « Ce qu'on automatise » (sans JS : tous les panneaux restent visibles) */
  var showcase = document.querySelector('.showcase');
  if (showcase) {
    var tabs = Array.prototype.slice.call(showcase.querySelectorAll('[role="tab"]'));
    var panels = tabs.map(function(t){ return document.getElementById(t.getAttribute('aria-controls')); });
    showcase.classList.add('has-tabs');
    function select(i, focus){
      tabs.forEach(function(t, j){
        var on = i === j;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        panels[j].hidden = !on;
      });
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function(t, i){
      t.addEventListener('click', function(){ select(i); });
      t.addEventListener('keydown', function(e){
        var k = e.key, n = tabs.length;
        if (k === 'ArrowRight' || k === 'ArrowDown') { e.preventDefault(); select((i + 1) % n, true); }
        else if (k === 'ArrowLeft' || k === 'ArrowUp') { e.preventDefault(); select((i - 1 + n) % n, true); }
        else if (k === 'Home') { e.preventDefault(); select(0, true); }
        else if (k === 'End') { e.preventDefault(); select(n - 1, true); }
      });
    });
    select(0);
  }

  if (reduce || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('js-anim');

  /* Apparition au défilement */
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, {threshold: 0.12, rootMargin: '0px 0px -6% 0px'});
  document.querySelectorAll('[data-reveal]').forEach(function(el){ io.observe(el); });

  /* Aperçu du workflow dans le héros : les étapes s'allument une après l'autre, en boucle */
  var run = document.getElementById('heroRun');
  if (run) {
    var nodes = run.querySelectorAll('.node'), logs = run.querySelectorAll('.log p');
    var step = 0, timer = null;
    function paint(){
      run.setAttribute('data-step', String(step));
      nodes.forEach(function(n, i){ n.classList.toggle('on', i < step); });
      logs.forEach(function(l, i){ l.classList.toggle('on', i < step); });
    }
    function tick(){ step = step >= nodes.length + 1 ? 0 : step + 1; paint(); }
    var ro = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if (e.isIntersecting && !timer) { tick(); timer = setInterval(tick, 1400); }
        else if (!e.isIntersecting && timer) { clearInterval(timer); timer = null; }
      });
    }, {threshold: 0.3});
    paint();
    ro.observe(run);
  }
})();
