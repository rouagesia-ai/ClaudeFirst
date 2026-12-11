/* Rouages IA : assistant du site (chatbot).
   - Bouton discret en bas à droite, panneau sobre aux couleurs du site.
   - Loi 25 : avis affiché avant le premier message (assistant IA, messages
     transmis à Anthropic pour générer la réponse, rien n'est conservé par nous,
     ne pas écrire de renseignements personnels).
   - La conversation reste en mémoire dans l'onglet seulement : aucun témoin,
     aucun localStorage. Fermer ou recharger la page l'efface.
   - Les réponses viennent de la fonction Netlify /api/chat. */
(function () {
  if (window.__rouagesChat) return;
  window.__rouagesChat = true;

  var en = (document.documentElement.lang || 'fr').slice(0, 2) === 'en';
  var T = en ? {
    open: 'Questions? Ask our assistant', title: 'Rouages IA assistant', sub: 'Automated answers (AI)',
    notice: 'This assistant is an AI. Your messages are sent to Anthropic (US), the provider of the AI model, only to generate the answer. We do not keep this conversation; it disappears when you close the page. Please do not share personal information (yours or a candidate’s).',
    privacy: 'Privacy policy', privacyHref: '/en/privacy',
    placeholder: 'Your question…', send: 'Send', close: 'Close',
    hello: 'Hi! I can answer questions about our packages, prices, how we work, or what can be automated in a recruiting firm.',
    chips: ['Which package fits a recruiting firm?', 'What does Recruitment Pro include?', 'How do you handle Law 25?'],
    wait: 'Writing…',
    err: 'Sorry, the assistant is not available right now. You can write to contact@rouagesia.com or book a 20-minute call.',
    limit: 'That is a lot of questions! For more, the easiest is a 20-minute call or an email to contact@rouagesia.com.',
    book: 'Book a 20-min call'
  } : {
    open: 'Une question? Demandez à notre assistant', title: 'Assistant Rouages IA', sub: 'Réponses automatisées (IA)',
    notice: 'Cet assistant est une IA. Vos messages sont transmis à Anthropic (États-Unis), le fournisseur du modèle d’IA, seulement pour générer la réponse. Nous ne conservons pas cette conversation : elle disparaît quand vous fermez la page. N’écrivez pas de renseignements personnels (les vôtres ou ceux d’un candidat).',
    privacy: 'Politique de confidentialité', privacyHref: '/confidentialite',
    placeholder: 'Votre question…', send: 'Envoyer', close: 'Fermer',
    hello: 'Bonjour! Je peux répondre à vos questions sur nos forfaits, nos prix, notre façon de travailler ou ce qu’on peut automatiser dans un cabinet de recrutement.',
    chips: ['Quel forfait pour un cabinet de recrutement?', 'Qu’est-ce qui est inclus dans Recrutement Pro?', 'Comment gérez-vous la Loi 25?'],
    wait: 'Rédaction…',
    err: 'Désolé, l’assistant n’est pas disponible pour le moment. Vous pouvez écrire à contact@rouagesia.com ou réserver un appel de 20 minutes.',
    limit: 'Ça fait beaucoup de questions! Pour aller plus loin, le plus simple est un appel de 20 minutes ou un courriel à contact@rouagesia.com.',
    book: 'Réserver un appel de 20 min'
  };

  var MAX_USER_MSGS = 15;
  var MAX_CHARS = 1000;
  var history = [];
  var busy = false;

  var css = document.createElement('style');
  css.textContent =
    '.rc-btn{position:fixed;right:18px;bottom:18px;z-index:250;width:54px;height:54px;border-radius:50%;background:#B8823D;color:#1B1D1F;border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.35);transition:background .2s}' +
    '.rc-btn:hover{background:#D9A85C}.rc-btn svg{width:24px;height:24px}' +
    '.rc-panel{position:fixed;right:18px;bottom:84px;z-index:250;width:370px;max-width:calc(100vw - 24px);height:540px;max-height:calc(100vh - 110px);display:none;flex-direction:column;background:#26282B;color:#EDEAE1;border:1px solid rgba(237,234,225,.14);border-radius:6px;box-shadow:0 16px 40px rgba(0,0,0,.5);font:14px/1.55 Inter,sans-serif;overflow:hidden}' +
    '.rc-panel.open{display:flex}' +
    '.rc-head{display:flex;align-items:center;justify-content:space-between;padding:14px 16px;border-bottom:1px solid rgba(237,234,225,.1)}' +
    '.rc-head strong{display:block;font:600 15px "Space Grotesk",sans-serif}.rc-head span{font:11px "JetBrains Mono",monospace;color:#D9A85C;letter-spacing:.04em}' +
    '.rc-x{background:none;border:none;color:rgba(237,234,225,.6);font-size:22px;line-height:1;cursor:pointer;padding:4px}' +
    '.rc-x:hover{color:#EDEAE1}' +
    '.rc-log{flex:1;overflow-y:auto;padding:14px 16px;display:flex;flex-direction:column;gap:10px}' +
    '.rc-notice{font-size:12px;line-height:1.5;color:rgba(237,234,225,.7);border-left:2px solid #B8823D;padding:2px 0 2px 10px}' +
    '.rc-notice a{color:#D9A85C}' +
    '.rc-msg{max-width:88%;padding:9px 12px;border-radius:6px;white-space:pre-wrap;word-wrap:break-word}' +
    '.rc-bot{align-self:flex-start;background:#1B1D1F;border:1px solid rgba(237,234,225,.08)}' +
    '.rc-bot a{color:#D9A85C}' +
    '.rc-me{align-self:flex-end;background:#EDEAE1;color:#1B1D1F}' +
    '.rc-wait{color:rgba(237,234,225,.55);font-style:italic}' +
    '.rc-chips{display:flex;flex-wrap:wrap;gap:6px}' +
    '.rc-chip{background:none;border:1px solid rgba(184,130,61,.6);color:#EDEAE1;border-radius:14px;padding:5px 10px;font:12px Inter,sans-serif;cursor:pointer;text-align:left}' +
    '.rc-chip:hover{border-color:#D9A85C;color:#D9A85C}' +
    '.rc-book{align-self:flex-start;background:#B8823D;color:#1B1D1F;border:none;border-radius:2px;padding:8px 14px;font:600 13px Inter,sans-serif;cursor:pointer}' +
    '.rc-form{display:flex;gap:8px;padding:12px;border-top:1px solid rgba(237,234,225,.1)}' +
    '.rc-form textarea{flex:1;resize:none;height:42px;max-height:120px;background:#1B1D1F;color:#EDEAE1;border:1px solid rgba(237,234,225,.15);border-radius:4px;padding:10px;font:14px/1.4 Inter,sans-serif}' +
    '.rc-form textarea:focus{outline:none;border-color:#B8823D}' +
    '.rc-form button{background:#B8823D;color:#1B1D1F;border:none;border-radius:4px;padding:0 14px;font:600 13px Inter,sans-serif;cursor:pointer}' +
    '.rc-form button:disabled{opacity:.5;cursor:default}' +
    '@media (max-width:600px){.rc-panel{right:8px;left:8px;width:auto;max-width:none;bottom:80px;height:auto;top:72px;max-height:none}.rc-btn{right:12px;bottom:12px}}' +
    '@media print{.rc-btn,.rc-panel{display:none!important}}';
  document.head.appendChild(css);

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  // Texte simple; on rend cliquables les courriels, les liens du site et https://.
  function renderText(node, text) {
    var re = /(contact@rouagesia\.com|https:\/\/[^\s)]+)|(^|[\s(])(\/(?:en\/)?[a-z0-9-]+(?:\/[a-z0-9-]+)*\/?)/g;
    var last = 0, m;
    text = String(text).replace(/\*\*(.+?)\*\*/g, '$1');
    while ((m = re.exec(text))) {
      var v = m[1] || m[3];
      var start = m[1] ? m.index : m.index + m[2].length;
      var trail = v.match(/[.,;:!?]+$/);
      if (trail) v = v.slice(0, -trail[0].length);
      if (start > last) node.appendChild(document.createTextNode(text.slice(last, start)));
      var a = document.createElement('a');
      if (v.indexOf('@') > 0) a.href = 'mailto:' + v;
      else { a.href = v; if (v.indexOf('https://') === 0) { a.target = '_blank'; a.rel = 'noopener'; } }
      a.textContent = v;
      node.appendChild(a);
      last = start + v.length;
      re.lastIndex = last;
    }
    if (last < text.length) node.appendChild(document.createTextNode(text.slice(last)));
  }

  var btn = el('button', 'rc-btn');
  btn.type = 'button';
  btn.setAttribute('aria-label', T.open);
  btn.title = T.open;
  btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>';

  var panel = el('div', 'rc-panel');
  panel.setAttribute('role', 'dialog');
  panel.setAttribute('aria-label', T.title);

  var head = el('div', 'rc-head');
  var ht = el('div');
  ht.appendChild(el('strong', null, T.title));
  ht.appendChild(el('span', null, T.sub));
  var x = el('button', 'rc-x', '×');
  x.type = 'button';
  x.setAttribute('aria-label', T.close);
  head.appendChild(ht);
  head.appendChild(x);

  var log = el('div', 'rc-log');
  log.setAttribute('aria-live', 'polite');
  var notice = el('p', 'rc-notice', T.notice + ' ');
  var pl = el('a', null, T.privacy);
  pl.href = T.privacyHref;
  notice.appendChild(pl);
  log.appendChild(notice);
  log.appendChild(el('div', 'rc-msg rc-bot', T.hello));
  var chips = el('div', 'rc-chips');
  T.chips.forEach(function (c) {
    var b = el('button', 'rc-chip', c);
    b.type = 'button';
    b.addEventListener('click', function () { send(c); });
    chips.appendChild(b);
  });
  log.appendChild(chips);

  var form = el('form', 'rc-form');
  var ta = el('textarea');
  ta.placeholder = T.placeholder;
  ta.maxLength = MAX_CHARS;
  ta.rows = 1;
  ta.setAttribute('aria-label', T.placeholder);
  var sb = el('button', null, T.send);
  sb.type = 'submit';
  form.appendChild(ta);
  form.appendChild(sb);

  panel.appendChild(head);
  panel.appendChild(log);
  panel.appendChild(form);

  function scroll() { log.scrollTop = log.scrollHeight; }
  function toggle(open) {
    panel.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) { ta.focus(); scroll(); }
  }
  btn.addEventListener('click', function () { toggle(!panel.classList.contains('open')); });
  x.addEventListener('click', function () { toggle(false); btn.focus(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel.classList.contains('open')) toggle(false); });

  function addBookButton() {
    var b = el('button', 'rc-book', T.book);
    b.type = 'button';
    b.setAttribute('data-cal-link', 'momenauto-ia-xogetm');
    b.setAttribute('data-cal-config', '{"layout":"month_view"}');
    if (!window.Cal) b.addEventListener('click', function () { window.open('https://cal.com/momenauto-ia-xogetm', '_blank', 'noopener'); });
    log.appendChild(b);
  }

  function userCount() { return history.filter(function (m) { return m.role === 'user'; }).length; }

  function send(text) {
    text = String(text || '').trim().slice(0, MAX_CHARS);
    if (!text || busy) return;
    if (chips.parentNode) chips.parentNode.removeChild(chips);
    if (userCount() >= MAX_USER_MSGS) {
      log.appendChild(el('div', 'rc-msg rc-bot', T.limit));
      addBookButton();
      scroll();
      return;
    }
    history.push({ role: 'user', content: text });
    log.appendChild(el('div', 'rc-msg rc-me', text));
    var w = el('div', 'rc-msg rc-bot rc-wait', T.wait);
    log.appendChild(w);
    scroll();
    busy = true;
    sb.disabled = true;

    fetch('/api/chat', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ lang: en ? 'en' : 'fr', messages: history })
    }).then(function (r) { return r.json().catch(function () { return {}; }); })
      .then(function (d) {
        log.removeChild(w);
        var m = el('div', 'rc-msg rc-bot');
        if (d && d.reply) {
          renderText(m, d.reply);
          history.push({ role: 'assistant', content: d.reply });
        } else {
          history.pop(); // la question sans réponse n'est pas renvoyée
          renderText(m, T.err);
        }
        log.appendChild(m);
        if (!d || !d.reply) addBookButton();
      })
      .catch(function () {
        if (w.parentNode) log.removeChild(w);
        history.pop();
        var m = el('div', 'rc-msg rc-bot');
        renderText(m, T.err);
        log.appendChild(m);
        addBookButton();
      })
      .then(function () { busy = false; sb.disabled = false; scroll(); ta.focus(); });
  }

  form.addEventListener('submit', function (e) { e.preventDefault(); var v = ta.value; ta.value = ''; send(v); });
  ta.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event('submit')); }
  });

  function mount() { document.body.appendChild(panel); document.body.appendChild(btn); }
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
})();
