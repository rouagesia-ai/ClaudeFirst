/* Rouages IA — suggestion de langue.
   Aucune redirection automatique (Google doit pouvoir lire chaque langue).
   Si la langue du navigateur ne correspond pas à la page et qu'une version
   traduite existe (<link rel="alternate" hreflang>), on propose un lien. */
(function () {
  try {
    var KEY = 'rouages_lang_banner_closed';
    if (localStorage.getItem(KEY)) return;
    var pageLang = (document.documentElement.lang || 'fr').slice(0, 2);
    var nav = (navigator.language || 'fr').toLowerCase().slice(0, 2);
    if (nav !== 'en' && nav !== 'fr') return;
    if (nav === pageLang) return;
    var alt = document.querySelector('link[rel="alternate"][hreflang^="' + nav + '"]');
    if (!alt) return;
    var text = nav === 'en'
      ? { msg: 'This page is available in English.', link: 'Read in English →', close: 'Close' }
      : { msg: 'Cette page existe en français.', link: 'Lire en français →', close: 'Fermer' };
    var css = document.createElement('style');
    css.textContent = '.lang-banner{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:200;display:flex;align-items:center;gap:14px;background:#161618;color:#F3F1EC;border:1px solid #F3F1EC;border-radius:4px;padding:10px 14px;font:14px "Funnel Sans",sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.4);max-width:calc(100% - 24px)}@media (max-width:600px){.lang-banner{left:12px;right:12px;transform:none;max-width:none;justify-content:space-between;font-size:13px}.lang-banner a{white-space:nowrap}}.lang-banner a{color:#F3F1EC;font-weight:600;text-decoration:none}.lang-banner button{background:none;border:none;color:rgba(237,234,225,.55);font-size:18px;cursor:pointer;line-height:1}';
    document.head.appendChild(css);
    var bar = document.createElement('div');
    bar.className = 'lang-banner';
    bar.setAttribute('role', 'region');
    bar.setAttribute('lang', nav);
    var span = document.createElement('span');
    span.textContent = text.msg;
    var a = document.createElement('a');
    a.href = alt.getAttribute('href');
    a.hreflang = nav;
    a.textContent = text.link;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.setAttribute('aria-label', text.close);
    btn.textContent = '×';
    btn.onclick = function () {
      try { localStorage.setItem(KEY, '1'); } catch (e) {}
      bar.remove();
    };
    bar.appendChild(span); bar.appendChild(a); bar.appendChild(btn);
    var show = function () { document.body.appendChild(bar); };
    var consentPending = false;
    try { consentPending = !localStorage.getItem('rouages_consent') && !!document.querySelector('script[src*="consent.js"]'); } catch (e) {}
    var start = function () { if (document.body) show(); else document.addEventListener('DOMContentLoaded', show); };
    // Ne pas empiler avec le bandeau de consentement : on attend que le visiteur ait choisi.
    if (consentPending) document.addEventListener('rouages:consent', start, { once: true }); else start();
  } catch (e) {}
})();
