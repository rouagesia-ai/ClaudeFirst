/* Liste d'attente : présélectionne le forfait reçu dans l'URL (?forfait=site, etc.). */
(function () {
  var map = {
    "site": "Site",
    "site-automatisation": "Site + Automatisation",
    "recrutement-pro": "Recrutement Pro",
    "suite-ia": "Suite IA Complète"
  };
  var sel = document.getElementById("wl-forfait");
  if (!sel) return;
  var key = new URLSearchParams(window.location.search).get("forfait");
  if (key && map[key]) sel.value = map[key];
})();
