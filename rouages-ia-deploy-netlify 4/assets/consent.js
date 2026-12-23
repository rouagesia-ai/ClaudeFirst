/* Rouages IA : consentement aux témoins (Loi 25, Google Consent Mode v2, mode « basique »).
   - Par défaut, tout est refusé et Google Analytics n'est PAS chargé.
   - GA (gtag.js) est chargé seulement après un clic sur « Accepter ».
   - Le choix est gardé 12 mois dans localStorage (clé rouages_consent), puis on redemande.
   - Tout lien [data-consent-open] rouvre le bandeau (« Préférences cookies »). */
(function () {
  var KEY = 'rouages_consent';
  var MAX_AGE = 365 * 24 * 3600 * 1000;
  var script = document.currentScript;
  var GA_ID = (script && script.getAttribute('data-ga')) || 'G-9M5EVNJFSD';
  var en = (document.documentElement.lang || 'fr').slice(0, 2) === 'en';
  var T = en ? {
    title: 'Cookies and statistics',
    msg: 'We use Google Analytics to understand how the site is used (pages visited, approximate location, device). It only loads if you accept. Your choice is kept for 12 months and you can change it anytime with “Cookie preferences” at the bottom of the page.',
    more: 'Privacy policy', href: '/en/privacy',
    yes: 'Accept', no: 'Decline', label: 'Cookie consent'
  } : {
    title: 'Témoins et statistiques',
    msg: 'Nous utilisons Google Analytics pour comprendre comment le site est utilisé (pages vues, région approximative, appareil). Il ne se charge que si vous acceptez. Votre choix est gardé 12 mois et vous pouvez le changer en tout temps avec « Préférences cookies » au bas de la page.',
    more: 'Politique de confidentialité', href: '/confidentialite',
    yes: 'Accepter', no: 'Refuser', label: 'Consentement aux témoins'
  };

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  var gaLoaded = false;

  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (v && typeof v.analytics === 'boolean' && Date.now() - v.t < MAX_AGE) return v;
    } catch (e) {}
    return null;
  }
  function save(analytics) {
    try { localStorage.setItem(KEY, JSON.stringify({ v: 1, analytics: analytics, t: Date.now() })); } catch (e) {}
  }
  function loadGA() {
    if (gaLoaded) return;
    gaLoaded = true;
    gtag('consent', 'update', { analytics_storage: 'granted' });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    gtag('js', new Date());
    gtag('config', GA_ID);
  }
  function clearGACookies() {
    var host = location.hostname, parts = host.split('.');
    var domains = ['', host, '.' + host];
    if (parts.length > 2) domains.push('.' + parts.slice(-2).join('.'));
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name === '_ga' || name.indexOf('_ga_') === 0 || name === '_gid') {
        domains.forEach(function (d) {
          document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + (d ? '; domain=' + d : '');
        });
      }
    });
  }
  function decide(analytics) {
    save(analytics);
    hide();
    if (analytics) {
      loadGA();
    } else {
      gtag('consent', 'update', { analytics_storage: 'denied' });
      clearGACookies();
      if (gaLoaded) location.reload(); // arrête GA déjà chargé dans cette page
    }
    document.dispatchEvent(new CustomEvent('rouages:consent', { detail: { analytics: analytics } }));
  }

  var bar = null;
  function hide() { if (bar) { bar.remove(); bar = null; } }
  function show() {
    if (bar) return;
    if (!document.getElementById('consent-css')) {
      var css = document.createElement('style');
      css.id = 'consent-css';
      css.textContent = '.consent-banner{position:fixed;left:16px;right:16px;bottom:16px;z-index:300;max-width:560px;margin-left:auto;background:#161618;color:#F3F1EC;border:1px solid #F3F1EC;border-radius:4px;padding:18px 20px;font:14px/1.55 "Funnel Sans",sans-serif;box-shadow:0 12px 32px rgba(0,0,0,.45)}'
        + '.consent-banner h2{font:600 15px "Funnel Display",sans-serif;margin:0 0 6px;color:#F3F1EC}'
        + '.consent-banner p{margin:0 0 14px;color:rgba(237,234,225,.78)}'
        + '.consent-banner a{color:#F3F1EC}'
        + '.consent-actions{display:flex;gap:10px;flex-wrap:wrap}'
        + '.consent-actions button{flex:1 1 120px;cursor:pointer;font:600 14px "Funnel Sans",sans-serif;padding:11px 16px;min-height:44px;border-radius:4px;border:1px solid #F3F1EC}'
        + '.consent-yes{background:#F3F1EC;color:#0B0B0C}.consent-no{background:transparent;color:#F3F1EC}'
        + '.consent-actions button:focus-visible{outline:2px solid #F3F1EC;outline-offset:2px}';
      document.head.appendChild(css);
    }
    bar = document.createElement('div');
    bar.className = 'consent-banner';
    bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-label', T.label);
    bar.innerHTML = '<h2></h2><p><span></span> <a></a></p><div class="consent-actions"><button type="button" class="consent-no"></button><button type="button" class="consent-yes"></button></div>';
    bar.querySelector('h2').textContent = T.title;
    bar.querySelector('p span').textContent = T.msg;
    var a = bar.querySelector('p a'); a.textContent = T.more; a.href = T.href;
    var no = bar.querySelector('.consent-no'), yes = bar.querySelector('.consent-yes');
    no.textContent = T.no; yes.textContent = T.yes;
    no.onclick = function () { decide(false); };
    yes.onclick = function () { decide(true); };
    document.body.appendChild(bar);
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-consent-open]');
    if (t) { e.preventDefault(); show(); }
  });

  var state = read();
  if (state && state.analytics) loadGA();
  window.rouagesConsentPending = !state;
  if (!state) {
    if (document.body) show(); else document.addEventListener('DOMContentLoaded', show);
  }
})();
