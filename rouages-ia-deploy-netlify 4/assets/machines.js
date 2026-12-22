/* Machines : un bouton « Commander » présélectionne la machine dans le formulaire. */
(function () {
  var sel = document.getElementById('mc-machine');
  if (!sel) return;
  document.querySelectorAll('[data-machine]').forEach(function (a) {
    a.addEventListener('click', function () { sel.value = a.getAttribute('data-machine'); });
  });
  var q = new URLSearchParams(location.search).get('machine');
  if (q) { for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === q) sel.value = q; }
})();
