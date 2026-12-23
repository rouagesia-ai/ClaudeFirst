/* Page Agents IA : approuver ou refuser dans les démos, et choisir l'agent dans le formulaire. */
(function () {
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
  var sel = document.getElementById("ag-choix");
  document.querySelectorAll("[data-agent]").forEach(function (a) {
    a.addEventListener("click", function () { if (sel) sel.value = a.dataset.agent; });
  });
})();
