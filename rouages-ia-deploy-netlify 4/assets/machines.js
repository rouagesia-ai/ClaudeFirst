/* Machines : présélectionne la machine du formulaire (lien ?machine=...). */
(function () {
  var sel = document.getElementById('mc-machine');
  if (!sel) return;
  var q = new URLSearchParams(location.search).get('machine');
  if (q) { for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === q) sel.value = q; }
})();
