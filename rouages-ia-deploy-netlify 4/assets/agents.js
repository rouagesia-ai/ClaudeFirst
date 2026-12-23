/* Page Agents IA : photos à faire glisser, fiche plein écran au clic, démos et formulaire.
   L'adresse suit la fiche ouverte (#avis), donc le bouton Retour la ferme. */
(function () {
  var rail = document.querySelector(".ag-rail");
  if (!rail || !window.HTMLDialogElement) return;
  var calm = matchMedia("(prefers-reduced-motion: reduce)");
  var cards = [].slice.call(rail.children), btns = document.querySelectorAll(".ag-nav button");
  var pushed = 0;

  /* Glisser : boutons, clavier, souris (le doigt et le pavé tactile sont natifs) */
  function step() { return cards[1].offsetLeft - cards[0].offsetLeft; }
  function go(d) { rail.scrollBy({ left: d * step(), behavior: calm.matches ? "auto" : "smooth" }); }
  function ends() {
    var max = rail.scrollWidth - rail.clientWidth;
    btns[0].disabled = rail.scrollLeft < 8;
    btns[1].disabled = rail.scrollLeft > max - 8;
    document.querySelector(".ag-nav").hidden = max < 8;
  }
  btns.forEach(function (b) { b.addEventListener("click", function () { go(+b.dataset.dir); }); });
  rail.addEventListener("keydown", function (e) {
    if (e.target !== rail) return;
    if (e.key === "ArrowRight" || e.key === "ArrowLeft") { e.preventDefault(); go(e.key === "ArrowRight" ? 1 : -1); }
  });
  rail.addEventListener("scroll", ends, { passive: true });
  addEventListener("resize", ends);
  ends();

  var from = null, moved = false;
  rail.addEventListener("pointerdown", function (e) {
    moved = false;
    if (e.pointerType === "mouse" && e.button === 0) from = { x: e.clientX, s: rail.scrollLeft };
  });
  addEventListener("pointermove", function (e) {
    if (!from) return;
    var dx = e.clientX - from.x;
    if (!moved && Math.abs(dx) < 6) return;
    moved = true;
    rail.classList.add("drag");
    rail.scrollLeft = from.s - dx;
  });
  function drop(e) {
    if (!from) return;
    var dx = e.clientX - from.x, target = Math.round(from.s / step()) + (Math.abs(dx) > 60 ? (dx < 0 ? 1 : -1) * Math.max(1, Math.round(Math.abs(dx) / step())) : 0);
    from = null;
    if (!moved) return;
    rail.scrollTo({ left: target * step(), behavior: calm.matches ? "auto" : "smooth" });
    setTimeout(function () { rail.classList.remove("drag"); }, 450);
  }
  addEventListener("pointerup", drop);
  addEventListener("pointercancel", drop);

  /* Fiches */
  function current() { return document.querySelector("dialog.ag-d[open]"); }
  function show(id) {
    var next = id && document.getElementById(id), now = current();
    if (next && !next.matches("dialog.ag-d")) next = null;
    if (next === now) return;
    var card = !now && next && rail.querySelector('[data-a="' + id + '"] .ag-p');
    var back = !next && now && rail.querySelector('[data-a="' + now.id + '"] .ag-p');
    function swap() {
      if (card) card.style.viewTransitionName = "";
      if (now) { now.close(); }
      if (next) {
        next.showModal();
        next.scrollTop = 0;
        next.querySelector("h2").focus({ preventScroll: true });
      } else if (now) {
        var a = rail.querySelector('[data-a="' + now.id + '"] a');
        if (a) a.focus({ preventScroll: true });
      }
      if (back) back.style.viewTransitionName = "ag-photo";
    }
    if (!document.startViewTransition || calm.matches) { back = null; swap(); return; }
    if (card) card.style.viewTransitionName = "ag-photo";
    var vt = document.startViewTransition(swap);
    vt.ready.catch(function () {}); /* passage encore en cours : la fiche s'ouvre sans animation */
    vt.finished.then(function () { if (back) back.style.viewTransitionName = ""; });
  }
  function sync() { show(location.hash.slice(1)); }
  function close() {
    if (pushed > 0) { var n = pushed; pushed = 0; history.go(-n); }
    else { history.replaceState(null, "", location.pathname + location.search); sync(); }
  }
  var sel = document.getElementById("ag-choix");
  document.addEventListener("click", function (e) {
    var a = e.target.closest("[data-open]");
    if (a) {
      e.preventDefault();
      if (moved && rail.contains(a)) { moved = false; return; }
      if (a.dataset.agent) sel.value = a.dataset.agent;
      history.pushState(null, "", a.getAttribute("href"));
      pushed++;
      sync();
    } else if (e.target.closest("[data-close]")) close();
  });
  document.querySelectorAll("dialog.ag-d").forEach(function (d) {
    d.addEventListener("cancel", function (e) { e.preventDefault(); close(); });
  });
  addEventListener("popstate", function () { if (pushed > 0) pushed--; sync(); });
  sync();

  /* Démos : approuver ou refuser */
  document.querySelectorAll("[data-demo]").forEach(function (d) {
    var res = d.querySelector(".ag-res"), bs = d.querySelectorAll("button");
    bs.forEach(function (b) {
      b.setAttribute("aria-pressed", "false");
      b.addEventListener("click", function () {
        bs.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        d.setAttribute("data-done", b.dataset.v);
        res.textContent = d.getAttribute("data-" + b.dataset.v);
      });
    });
  });
})();
