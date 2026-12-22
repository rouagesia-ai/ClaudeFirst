/* Démos des machines (données fictives) + effets propres à chaque page. */
(function () {
  var root = document.querySelector('.mdemo');
  if (!root) return;
  var id = root.getAttribute('data-demo');
  var fr = root.getAttribute('data-lang') !== 'en';
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function t(a, b) { return fr ? a : b; }
  function el(tag, cls, txt) { var n = document.createElement(tag); if (cls) n.className = cls; if (txt != null) n.textContent = txt; return n; }
  function btn(txt, cls) { var b = el('button', 'md-btn' + (cls ? ' ' + cls : ''), txt); b.type = 'button'; return b; }

  /* ---------- Je vous reviens ---------- */
  function relances() {
    var rows = [
      { c: 'Mme Gagnon', p: t('Rénovation de salle de bain', 'Bathroom renovation'), s: t('lun. 12 janv.', 'Mon. Jan. 12'), st: 'wait' },
      { c: 'Garage Lavoie', p: t('Entretien de flotte, 6 camions', 'Fleet maintenance, 6 trucks'), s: t('lun. 12 janv.', 'Mon. Jan. 12'), st: 'wait' },
      { c: 'M. Bouchard', p: t('Terrasse en bois', 'Wooden deck'), s: t('mar. 13 janv.', 'Tue. Jan. 13'), st: 'wait' }
    ];
    var day = 0, queue = [];
    root.innerHTML = '';
    var bar = el('div', 'md-row');
    var adv = btn(t('Avancer de 2 jours ouvrables', 'Move 2 business days ahead'));
    var reset = btn(t('Recommencer', 'Start over'), 'md-btn-ghost');
    bar.appendChild(adv); bar.appendChild(reset); root.appendChild(bar);
    var wrap = el('div', 'md-wrap'); wrap.tabIndex = 0; wrap.setAttribute('role', 'region'); wrap.setAttribute('aria-label', t('Liste des soumissions', 'Quote list')); var tbl = el('table', 'md-table'); wrap.appendChild(tbl); root.appendChild(wrap);
    var mailBox = el('div'); root.appendChild(mailBox);
    var label = {
      wait: t('En attente', 'Waiting'), ready: t('Relance prête', 'Follow-up ready'),
      sent: t('Relancé', 'Followed up'), replied: t('Répondu : arrêt', 'Replied: stopped')
    };
    function draw() {
      tbl.innerHTML = '<thead><tr><th>' + t('Client', 'Customer') + '</th><th>' + t('Soumission', 'Quote') + '</th><th>' + t('Envoyée le', 'Sent') + '</th><th>' + t('Statut', 'Status') + '</th><th><span class="sr-only">' + t('Action', 'Action') + '</span></th></tr></thead>';
      var tb = el('tbody');
      rows.forEach(function (r) {
        var tr = el('tr');
        [r.c, r.p, r.s].forEach(function (v) { tr.appendChild(el('td', null, v)); });
        var td = el('td'); td.appendChild(el('span', 'md-pill' + (r.st === 'sent' || r.st === 'replied' ? ' ok' : r.st === 'ready' ? ' warn' : ''), label[r.st]));
        if (r.st === 'sent') { var vu = el('span', 'md-vu'); vu.setAttribute('title', t('Vu, vu : le Revenant est passé', 'Seen, seen: the Revenant went back')); vu.appendChild(el('i', null, '✓')); vu.appendChild(el('i', null, '✓')); td.appendChild(vu); }
        tr.appendChild(td);
        var td2 = el('td');
        if (r.st !== 'replied') {
          var b = btn(t('Le client a répondu', 'Customer replied'), 'md-btn-ghost');
          b.style.fontSize = '13px'; b.style.minHeight = '40px'; b.style.padding = '8px 12px';
          b.addEventListener('click', function () { r.st = 'replied'; queue = queue.filter(function (q) { return q !== r; }); draw(); showMail(); });
          td2.appendChild(b);
        }
        tr.appendChild(td2); tb.appendChild(tr);
      });
      tbl.appendChild(tb);
    }
    function showMail() {
      mailBox.innerHTML = '';
      var r = queue[0];
      if (!r) return;
      var m = el('div', 'md-mail');
      m.appendChild(el('small', null, t('À : ', 'To: ') + r.c + t(' (brouillon, en attente de votre approbation)', ' (draft, waiting for your approval)')));
      m.appendChild(el('p', null, t('Bonjour, je voulais simplement m\'assurer que vous aviez bien reçu notre soumission pour « ' + r.p.toLowerCase() + ' ». Avez-vous des questions? Je suis disponible pour en parler.', 'Hello, I just wanted to make sure you received our quote for “' + r.p.toLowerCase() + '”. Any questions? I\'m happy to talk it through.')));
      var row = el('div', 'md-row'); row.style.margin = '14px 0 0';
      var ok = btn(t('Approuver', 'Approve')), no = btn(t('Pas maintenant', 'Not now'), 'md-btn-ghost');
      no.style.color = '#111'; no.style.borderColor = 'rgba(0,0,0,.35)';
      row.appendChild(ok); row.appendChild(no); m.appendChild(row); mailBox.appendChild(m);
      ok.addEventListener('click', function () {
        ok.disabled = true; no.disabled = true;
        m.appendChild(el('span', 'md-stamp', t('APPROUVÉ', 'APPROVED')));
        setTimeout(function () { r.st = 'sent'; queue.shift(); draw(); showMail(); }, RM ? 300 : 1300);
      });
      no.addEventListener('click', function () { queue.shift(); queue.push(r); showMail(); });
    }
    adv.addEventListener('click', function () {
      day++;
      rows.forEach(function (r) { if (r.st === 'wait') { r.st = 'ready'; queue.push(r); } });
      adv.disabled = true; draw(); showMail();
    });
    reset.addEventListener('click', relances);
    draw();
  }

  /* ---------- Aucune demande oubliée ---------- */
  function demandes() {
    var people = [
      [t('Julie R.', 'Julie R.'), t('Soumission pour une cuisine', 'Quote for a kitchen')],
      ['Marc T.', t('Rendez-vous la semaine prochaine?', 'Appointment next week?')],
      ['Sophie L.', t('Prix pour l\'entretien annuel', 'Price for yearly maintenance')],
      ['Karim B.', t('Disponible samedi?', 'Available Saturday?')],
      ['Anne D.', t('Réparation urgente d\'une fuite', 'Urgent leak repair')],
      ['Luc P.', t('Devis pour 3 fenêtres', 'Quote for 3 windows')],
      ['Nadia F.', t('Question sur vos délais', 'Question about lead times')],
      ['Éric M.', t('Visite pour estimation', 'Visit for an estimate')]
    ];
    var n = 0, list = [];
    root.innerHTML = '';
    var bar = el('div', 'md-row');
    var send = btn(t('Envoyer une demande', 'Send a request'));
    var adv = btn(t('Avancer de 2 jours ouvrables', 'Move 2 business days ahead'), 'md-btn-ghost');
    var reset = btn(t('Recommencer', 'Start over'), 'md-btn-ghost');
    [send, adv, reset].forEach(function (b) { bar.appendChild(b); }); root.appendChild(bar);
    root.appendChild(el('p', 'mp-demo-p', t('Les 8 tours du Standardiste versent dans un seul bassin :', 'The Switchboard Operator\'s 8 towers pour into one basin:')));
    var arms = el('div', 'md-arms');
    for (var i = 0; i < 8; i++) arms.appendChild(el('span', 'md-arm', String(i + 1)));
    root.appendChild(arms);
    var basin = el('div', 'md-basin', t('Bassin : 0 demande', 'Basin: 0 requests')); root.appendChild(basin);
    var g = el('div', 'md-grid');
    var o1 = el('div', 'md-out'), o2 = el('div', 'md-out'), o3 = el('div', 'md-out');
    o1.innerHTML = '<h3>' + t('1. Réponse au client', '1. Reply to the customer') + '</h3><p>' + t('En attente d\'une demande…', 'Waiting for a request…') + '</p>';
    o2.innerHTML = '<h3>' + t('2. Votre liste', '2. Your list') + '</h3>';
    o3.innerHTML = '<h3>' + t('3. Alerte pour vous', '3. Alert for you') + '</h3><p>' + t('Rien pour l\'instant.', 'Nothing yet.') + '</p>';
    var ul = el('ul'); ul.style.margin = '0'; ul.style.paddingLeft = '18px'; o2.appendChild(ul);
    g.appendChild(o1); g.appendChild(o2); g.appendChild(o3); root.appendChild(g);
    function drawList() {
      ul.innerHTML = '';
      list.forEach(function (it) {
        var li = el('li', null, it.who + ' : ' + it.what + ' ');
        li.appendChild(el('span', 'md-pill' + (it.late ? ' warn' : ' ok'), it.late ? t('Rappel envoyé', 'Reminder sent') : t('Nouvelle', 'New')));
        ul.appendChild(li);
      });
    }
    send.addEventListener('click', function () {
      if (n >= 8) return;
      var p = people[n]; var arm = arms.children[n];
      arm.classList.add('full'); arm.textContent = p[0].split(' ')[0];
      list.push({ who: p[0], what: p[1], late: false }); n++;
      basin.textContent = t('Bassin : ' + n + ' demande' + (n > 1 ? 's' : '') + ', aucune à côté', 'Basin: ' + n + ' request' + (n > 1 ? 's' : '') + ', none missed'); basin.style.setProperty('--fill', (n / 8 * 100) + '%');
      o1.innerHTML = '<h3>' + t('1. Réponse au client', '1. Reply to the customer') + '</h3><p><strong>' + t('Envoyée en moins d\'une minute', 'Sent in under a minute') + '</strong></p><p>' + t('« Bonjour ' + p[0].split(' ')[0] + ', on a bien reçu votre demande. On vous revient d\'ici demain. »', '“Hi ' + p[0].split(' ')[0] + ', we got your request. We\'ll get back to you by tomorrow.”') + '</p>';
      o3.innerHTML = '<h3>' + t('3. Alerte pour vous', '3. Alert for you') + '</h3><p>' + t('Nouvelle demande de ', 'New request from ') + p[0] + ' : ' + p[1] + '</p>';
      drawList();
      if (n >= 8) send.disabled = true;
    });
    adv.addEventListener('click', function () {
      var late = list.filter(function (it) { return !it.late; });
      late.forEach(function (it) { it.late = true; });
      drawList();
      o3.innerHTML = '<h3>' + t('3. Alerte pour vous', '3. Alert for you') + '</h3><p>' + (late.length ? t(late.length + ' demande(s) sans suivi depuis 2 jours ouvrables : rappel envoyé.', late.length + ' request(s) with no follow-up for 2 business days: reminder sent.') : t('Aucune demande en retard.', 'No late requests.')) + '</p>';
    });
    reset.addEventListener('click', demandes);
  }

  /* ---------- Bilan IA ---------- */
  function bilan() {
    var tabs = [
      [t('Vos tâches', 'Your tasks'), '<h3>' + t('Atelier Morin (entreprise fictive) : vos tâches répétitives', 'Morin Workshop (fictional business): your repetitive tasks') + '</h3><div class="md-wrap" tabindex="0" role="region" aria-label="' + t('Tableau des tâches', 'Task table') + '"><table class="md-table"><thead><tr><th>' + t('Tâche', 'Task') + '</th><th>' + t('Qui', 'Who') + '</th><th>' + t('Fréquence (selon vous)', 'How often (your estimate)') + '</th><th>' + t('Automatisable?', 'Automatable?') + '</th></tr></thead><tbody>' +
        [[t('Répondre aux demandes de soumission', 'Reply to quote requests'), t('Le patron', 'The owner'), t('10 par semaine', '10 a week'), t('Oui', 'Yes')],
         [t('Relancer les soumissions sans réponse', 'Follow up on unanswered quotes'), t('Le patron', 'The owner'), t('Quand il y pense', 'When he remembers'), t('Oui', 'Yes')],
         [t('Copier les factures dans Excel', 'Copy invoices into Excel'), t('L\'adjointe', 'The assistant'), t('Chaque vendredi', 'Every Friday'), t('En partie', 'Partly')],
         [t('Choisir le bon matériau pour un client', 'Choose the right material for a customer'), t('Le patron', 'The owner'), t('Chaque projet', 'Every project'), t('Non : c\'est votre métier', 'No: that\'s your trade')]]
        .map(function (r) { return '<tr><td>' + r.join('</td><td>') + '</td></tr>'; }).join('') + '</tbody></table></div>'],
      [t('Nos recommandations', 'Our recommendations'), '<h3>' + t('Par où commencer', 'Where to start') + '</h3><ol><li><strong>' + t('Réponse immédiate aux demandes', 'Instant reply to requests') + '</strong> : ' + t('simple, avec votre Gmail et un Google Sheets que vous avez déjà.', 'simple, with the Gmail and Google Sheets you already have.') + '</li><li><strong>' + t('Relance des soumissions après 2 jours', 'Follow up on quotes after 2 days') + '</strong> : ' + t('simple, vous approuvez chaque relance.', 'simple, you approve each follow-up.') + '</li><li><strong>' + t('Factures vers Excel', 'Invoices into Excel') + '</strong> : ' + t('moyen, à revoir après les deux premières.', 'medium, to revisit after the first two.') + '</li></ol>'],
      [t('Ce qu\'on ne recommande pas', 'What we don\'t recommend'), '<h3>' + t('À garder humain', 'Keep it human') + '</h3><ul><li>' + t('Laisser l\'IA choisir les matériaux ou fixer les prix : c\'est votre expertise.', 'Letting AI choose materials or set prices: that\'s your expertise.') + '</li><li>' + t('Payer un nouveau logiciel de soumission : vos outils actuels suffisent pour commencer.', 'Paying for new quoting software: your current tools are enough to start.') + '</li></ul>']
    ];
    root.innerHTML = '';
    var tl = el('div', 'md-tabs'); tl.setAttribute('role', 'tablist'); tl.setAttribute('aria-label', t('Extrait de rapport', 'Report excerpt'));
    var panel = el('div', 'md-report'); panel.setAttribute('role', 'tabpanel'); panel.id = 'md-panel'; panel.tabIndex = 0;
    var bs = tabs.map(function (tb, i) {
      var b = el('button', 'md-tab', tb[0]); b.type = 'button'; b.setAttribute('role', 'tab'); b.id = 'md-tab-' + i; b.setAttribute('aria-controls', 'md-panel');
      b.addEventListener('click', function () { sel(i); });
      b.addEventListener('keydown', function (ev) { if (ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') { var j = (i + (ev.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length; sel(j); bs[j].focus(); } });
      tl.appendChild(b); return b;
    });
    function sel(i) { bs.forEach(function (b, j) { b.setAttribute('aria-selected', i === j ? 'true' : 'false'); b.tabIndex = i === j ? 0 : -1; }); panel.innerHTML = tabs[i][1]; panel.setAttribute('aria-labelledby', 'md-tab-' + i); }
    root.appendChild(tl); root.appendChild(panel); sel(0);
    // Œil de L'Inspecteur : une lentille révèle les tâches cachées (une seule mise en évidence : la première à automatiser)
    var hero = document.querySelector('.mhero');
    if (hero && window.matchMedia('(pointer:fine)').matches) {
      var words = fr ? ['Relancer les soumissions', 'Copier les factures', 'Confirmer les rendez-vous', 'Répondre au formulaire', 'Rappeler Mme Gagnon', 'Mettre à jour Excel', 'Trier la boîte courriel', 'Envoyer le rapport', 'Classer les reçus', 'Remplir le registre', 'Suivre les dépôts', 'Copier les adresses', 'Planifier la semaine', 'Écrire aux fournisseurs']
        : ['Follow up on quotes', 'Copy the invoices', 'Confirm appointments', 'Answer the web form', 'Call Mrs. Gagnon back', 'Update Excel', 'Sort the inbox', 'Send the report', 'File the receipts', 'Fill in the log', 'Track deposits', 'Copy addresses', 'Plan the week', 'Email suppliers'];
      var lay = el('div', 'mloupe'); lay.setAttribute('aria-hidden', 'true');
      var pos = [[58, 36], [46, 14], [70, 12], [50, 26], [74, 24], [44, 40], [72, 44], [52, 52], [76, 58], [46, 66], [66, 70], [50, 80], [72, 84], [60, 92]];
      words.forEach(function (w, i) { var s = el('span', i === 0 ? 'lime' : null, w); s.style.left = pos[i][0] + '%'; s.style.top = pos[i][1] + '%'; lay.appendChild(s); });
      var ring = el('div', 'mloupe-ring'); ring.setAttribute('aria-hidden', 'true');
      hero.appendChild(lay); hero.appendChild(ring);
      hero.addEventListener('pointerleave', function () { [lay, ring].forEach(function (n) { n.style.setProperty('--x', '-400px'); n.style.setProperty('--y', '-400px'); }); });
      hero.addEventListener('pointermove', function (ev) {
        var r = hero.getBoundingClientRect(); var x = ev.clientX - r.left, y = ev.clientY - r.top;
        [lay, ring].forEach(function (n) { n.style.setProperty('--x', x + 'px'); n.style.setProperty('--y', y + 'px'); });
      });
    }
  }

  /* ---------- Entretien mensuel ---------- */
  function entretien() {
    var items = fr ? [['Le déclencheur répond', 'ok'], ['Connexion Gmail valide', 'ok'], ['Dernière demande traitée il y a 2 h', 'ok'], ['Liste Google Sheets accessible', 'ok'], ['Mot de passe d\'application : expire dans 12 jours, renouvelé', 'warn'], ['Petit ajustement demandé : nouveau texte de réponse, fait', 'ok']]
      : [['Trigger responds', 'ok'], ['Gmail connection valid', 'ok'], ['Last request handled 2 h ago', 'ok'], ['Google Sheets list reachable', 'ok'], ['App password: expires in 12 days, renewed', 'warn'], ['Small adjustment requested: new reply text, done', 'ok']];
    root.innerHTML = '';
    var bar = el('div', 'md-row'); var go = btn(t('Lancer la tournée', 'Start the round')); bar.appendChild(go); root.appendChild(bar);
    var ul = el('ul', 'md-check');
    items.forEach(function (it) { var li = el('li'); li.appendChild(el('span', 'md-dot', '')); li.appendChild(el('span', null, it[0])); ul.appendChild(li); });
    root.appendChild(ul);
    var sum = el('p', 'mp-demo-p'); root.appendChild(sum);
    go.addEventListener('click', function () {
      go.disabled = true; sum.textContent = '';
      Array.prototype.forEach.call(ul.children, function (li) { li.className = ''; li.firstChild.textContent = ''; });
      items.forEach(function (it, i) {
        setTimeout(function () {
          var li = ul.children[i]; li.className = 'done' + (it[1] === 'warn' ? ' warn' : ''); li.firstChild.textContent = it[1] === 'warn' ? '!' : '✓';
          if (i === items.length - 1) { sum.textContent = t('Tournée terminée : tout tourne. Un mot de passe renouvelé avant qu\'il bloque.', 'Round done: everything runs. One password renewed before it broke.'); go.disabled = false; go.textContent = t('Refaire la tournée', 'Run it again'); }
        }, RM ? 0 : 450 * (i + 1));
      });
    });
    // Goutte du Soudeur qui descend avec le défilement
    if (!RM) {
      var d = el('div', 'moil'); d.setAttribute('aria-hidden', 'true');
      d.innerHTML = '<svg viewBox="0 0 22 30"><path d="M11 1C11 1 2 13 2 19a9 9 0 0 0 18 0C20 13 11 1 11 1z" fill="#B2C0CC" stroke="#0B0B0C" stroke-width="2"/></svg>';
      document.body.appendChild(d);
      var tick = false;
      function place() { tick = false; var h = document.documentElement.scrollHeight - innerHeight; var p = h > 0 ? scrollY / h : 0; d.style.setProperty('--oy', (90 + p * (innerHeight - 160)) + 'px'); }
      addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(place); } }, { passive: true });
      place();
    }
  }

  ({ relances: relances, demandes: demandes, bilan: bilan, entretien: entretien })[id]();
})();
