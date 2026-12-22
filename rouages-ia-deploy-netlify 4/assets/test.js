/* Test gratuit « Qu'est-ce qui tombe entre deux chaises? »
   Tout se passe dans le navigateur : aucune réponse n'est envoyée ni conservée.
   Le score vient seulement des réponses (aucun chiffre externe). */
(function () {
  var root = document.getElementById('quiz');
  if (!root) return;
  var en = (document.documentElement.lang || 'fr').indexOf('en') === 0;
  var CAL = 'https://cal.com/rouagesia/appel-decouverte';

  var T = en ? {
    start: 'Start the check', next: 'Next', back: 'Back', of: 'of', q: 'Question',
    see: 'See my result', again: 'Retake the check', book: 'Book a 20-min call',
    scoreLbl: 'Solidity score', prio: 'Your 3 priorities',
    note: 'This score comes only from your answers. It is not an audit. Nothing was sent or saved: your answers stay in your browser.',
    bands: [
      [80, 'It runs well', 'Few things slip through the cracks. The goal now is to keep it that way as you grow, without adding work.'],
      [50, 'A few gears are grinding', 'The basics hold up, but some requests, follow-ups or payments depend on someone remembering. That is where things slip.'],
      [0, 'Things are slipping through the cracks', 'Several important steps depend on memory or luck. Good news: these are often the easiest to automate.']
    ]
  } : {
    start: 'Commencer le test', next: 'Suivant', back: 'Retour', of: 'sur', q: 'Question',
    see: 'Voir mon résultat', again: 'Refaire le test', book: 'Réserver un appel de 20 min',
    scoreLbl: 'Score de solidité', prio: 'Vos 3 priorités',
    note: "Ce score vient seulement de vos réponses. Ce n'est pas un audit. Rien n'a été envoyé ni conservé : vos réponses restent dans votre navigateur.",
    bands: [
      [80, 'Ça roule', "Peu de choses vous échappent. L'enjeu maintenant : que ça reste vrai quand vous grossissez, sans ajouter de travail."],
      [50, 'Quelques rouages grincent', "La base tient, mais certaines demandes, relances ou paiements dépendent de la mémoire de quelqu'un. C'est là que ça tombe entre deux chaises."],
      [0, 'Ça tombe entre deux chaises', "Plusieurs étapes importantes reposent sur la mémoire ou la chance. Bonne nouvelle : ce sont souvent les plus simples à automatiser."]
    ]
  };

  // Chaque réponse : [texte, points de risque 0-3]
  var Q = en ? [
    {z: 'Incoming requests', t: 'A quote request comes in on Friday at 4:30 p.m. What happens?', a: [
      ['The person gets an acknowledgment right away and we call back Monday morning', 0],
      ['Someone sees it Monday, if it is not buried in the inbox', 2],
      ['It depends on who sees it first', 3],
      ['Requests come in everywhere: email, phone, Facebook, texts', 3]],
      fix: 'An instant acknowledgment, every request in one list, and an alert if nobody has answered within a few hours.'},
    {z: 'Follow-ups', t: 'A prospect has not answered your quote in 5 days. What do you do?', a: [
      ['A follow-up goes out on a set date, prepared in advance', 0],
      ['We follow up when we think of it', 2],
      ['We wait for them to come back', 3]],
      fix: 'A follow-up prepared automatically after a set number of days, which you approve before it goes out.'},
    {z: 'Appointments', t: 'How are your appointments confirmed?', a: [
      ['Confirmation and reminder go out automatically', 0],
      ['Someone calls or texts the day before', 1],
      ['They are not confirmed', 3],
      ['We do not take appointments', 0]],
      fix: 'Online booking with an automatic confirmation and a reminder the day before.'},
    {z: 'Invoices and payments', t: 'An invoice is 30 days overdue. How do you find out?', a: [
      ['Reminders go out on their own and I see a list of what is unpaid', 0],
      ['I check once a month', 2],
      ['Often too late, when I look at my account', 3]],
      fix: 'A list of unpaid invoices updated on its own, and polite reminders at 15, 30 and 45 days.'},
    {z: 'Client information', t: 'Where is your client information?', a: [
      ['In one tool the whole team uses', 0],
      ['In a spreadsheet and in emails', 2],
      ['A bit everywhere, and a lot of it in my head', 3]],
      fix: 'One place for every client, filled in automatically from your forms and emails.'},
    {z: 'Law 25', t: 'Do you know who has access to your clients\' information, and how long you keep it?', a: [
      ['Yes, it is written down and applied', 0],
      ['Roughly', 2],
      ['Not really', 3]],
      fix: 'A simple map of where your data lives, access limited to who needs it, and automatic deletion when the period is over.'},
    {z: 'The right hand', t: 'You leave for a week. What happens?', a: [
      ['Everything keeps running, I check a summary', 0],
      ['A few calls and emails to manage', 1],
      ['It piles up until I get back', 2],
      ['I do not leave', 3]],
      fix: 'A daily summary of what came in, what went out and what is waiting for you, so the business runs without you watching everything.'}
  ] : [
    {z: 'Demandes entrantes', t: 'Une demande de soumission arrive un vendredi à 16 h 30. Que se passe-t-il?', a: [
      ['La personne reçoit un accusé de réception tout de suite, et on rappelle lundi matin', 0],
      ["Quelqu'un la voit lundi, si elle n'est pas noyée dans la boîte", 2],
      ['Ça dépend de qui la voit en premier', 3],
      ['Les demandes arrivent partout : courriel, téléphone, Facebook, textos', 3]],
      fix: "Un accusé de réception immédiat, toutes les demandes dans une seule liste, et une alerte si personne n'a répondu après quelques heures."},
    {z: 'Relances', t: "Un client potentiel n'a pas répondu à votre soumission depuis 5 jours. Que faites-vous?", a: [
      ['Une relance part à une date prévue, préparée d’avance', 0],
      ['On relance quand on y pense', 2],
      ["On attend qu'il revienne", 3]],
      fix: "Une relance préparée automatiquement après un nombre de jours fixé, que vous approuvez avant l'envoi."},
    {z: 'Rendez-vous', t: 'Comment vos rendez-vous sont-ils confirmés?', a: [
      ['La confirmation et le rappel partent tout seuls', 0],
      ["Quelqu'un appelle ou texte la veille", 1],
      ['Ils ne sont pas confirmés', 3],
      ["On ne prend pas de rendez-vous", 0]],
      fix: 'La prise de rendez-vous en ligne, avec une confirmation automatique et un rappel la veille.'},
    {z: 'Factures et paiements', t: 'Une facture est en retard de 30 jours. Comment le savez-vous?', a: [
      ['Les rappels partent seuls et je vois la liste des impayés', 0],
      ['Je vérifie une fois par mois', 2],
      ['Souvent trop tard, en regardant mon compte', 3]],
      fix: 'Une liste des impayés à jour toute seule, et des rappels polis à 15, 30 et 45 jours.'},
    {z: 'Informations clients', t: 'Où sont les informations de vos clients?', a: [
      ["Dans un seul outil que toute l'équipe utilise", 0],
      ['Dans un tableur et dans les courriels', 2],
      ['Un peu partout, et beaucoup dans ma tête', 3]],
      fix: 'Une seule place pour chaque client, remplie automatiquement à partir de vos formulaires et courriels.'},
    {z: 'Loi 25', t: 'Savez-vous qui a accès aux renseignements de vos clients, et combien de temps vous les gardez?', a: [
      ["Oui, c'est écrit et appliqué", 0],
      ['À peu près', 2],
      ['Pas vraiment', 3]],
      fix: 'Une carte simple de vos données, des accès limités à ceux qui en ont besoin, et une destruction automatique quand le délai est passé.'},
    {z: 'Le bras droit', t: 'Vous partez une semaine. Que se passe-t-il?', a: [
      ['Tout continue, je regarde un résumé', 0],
      ['Quelques appels et courriels à gérer', 1],
      ["Ça s'accumule jusqu'à mon retour", 2],
      ['Je ne pars pas', 3]],
      fix: "Un résumé quotidien de ce qui est entré, sorti et de ce qui vous attend, pour que l'entreprise roule sans que vous surveilliez tout."}
  ];

  var step = -1, ans = [];

  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function focusH(h) { h.setAttribute('tabindex', '-1'); h.focus({preventScroll: true}); var r = root.getBoundingClientRect(); if (r.top < 0 || r.top > window.innerHeight * 0.4) root.scrollIntoView({behavior: 'smooth', block: 'start'}); }

  function go() {
    var hb = document.querySelector('.quiz-hero-start'); if (hb) hb.remove();
    var wasIdle = root.classList.contains('quiz-idle');
    root.classList.remove('quiz-idle'); step = 0; render();
    if (wasIdle) { var rm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches; root.scrollIntoView({ behavior: rm ? 'auto' : 'smooth', block: 'start' }); }
  }
  function intro() {
    root.innerHTML = '';
    var hero = document.querySelector('.page-hero');
    if (hero) {
      // Un seul bouton « Commencer » (dans le haut); la boîte du test reste cachée jusqu'au clic.
      root.classList.add('quiz-idle');
      if (!hero.querySelector('.quiz-hero-start')) {
        var w = el('div', 'quiz-hero-start'), hb2 = el('button', 'btn-primary quiz-start', T.start); hb2.type = 'button';
        hb2.addEventListener('click', go); w.appendChild(hb2); hero.appendChild(w);
      }
      return;
    }
    var b = el('button', 'btn-primary quiz-start', T.start); b.type = 'button';
    b.addEventListener('click', go);
    root.appendChild(b);
  }

  function render() {
    root.innerHTML = '';
    if (step >= Q.length) return result();
    var q = Q[step];
    var bar = el('div', 'quiz-bar'); bar.setAttribute('role', 'progressbar'); bar.setAttribute('aria-valuemin', '0'); bar.setAttribute('aria-valuemax', String(Q.length)); bar.setAttribute('aria-valuenow', String(step + 1));
    bar.setAttribute('aria-label', T.q + ' ' + (step + 1) + ' ' + T.of + ' ' + Q.length);
    var fill = el('span'); fill.style.width = ((step + 1) / Q.length * 100) + '%'; bar.appendChild(fill);
    root.appendChild(bar);
    root.appendChild(el('p', 'quiz-count', T.q + ' ' + (step + 1) + ' ' + T.of + ' ' + Q.length + ' : ' + q.z));
    var h = el('h2', 'quiz-q', q.t); root.appendChild(h);
    var list = el('div', 'quiz-choices'); list.setAttribute('role', 'group'); list.setAttribute('aria-label', q.t);
    q.a.forEach(function (a, i) {
      var b = el('button', 'quiz-choice' + (ans[step] === i ? ' on' : ''), a[0]); b.type = 'button';
      b.setAttribute('aria-pressed', ans[step] === i ? 'true' : 'false');
      b.addEventListener('click', function () { ans[step] = i; step++; render(); });
      list.appendChild(b);
    });
    root.appendChild(list);
    if (step > 0) { var bk = el('button', 'quiz-back', '← ' + T.back); bk.type = 'button'; bk.addEventListener('click', function () { step--; render(); }); root.appendChild(bk); }
    focusH(h);
  }

  function result() {
    var risk = [], tot = 0, max = 0;
    Q.forEach(function (q, i) {
      var m = Math.max.apply(null, q.a.map(function (a) { return a[1]; }));
      var p = q.a[ans[i]][1]; tot += p; max += m; risk.push({i: i, p: p});
    });
    var score = Math.round(100 - tot / max * 100);
    var band = T.bands.filter(function (b) { return score >= b[0]; })[0];
    var card = el('div', 'quiz-result');
    card.appendChild(el('p', 'quiz-count', T.scoreLbl));
    var big = el('p', 'quiz-score'); big.appendChild(el('strong', null, String(score))); big.appendChild(el('span', null, ' / 100')); card.appendChild(big);
    var h = el('h2', 'quiz-q', band[1]); card.appendChild(h);
    card.appendChild(el('p', 'quiz-txt', band[2]));
    var top = risk.filter(function (r) { return r.p > 0; }).sort(function (a, b) { return b.p - a.p || a.i - b.i; }).slice(0, 3);
    if (top.length) {
      card.appendChild(el('h3', 'quiz-h3', T.prio));
      var ol = el('ol', 'quiz-prio');
      top.forEach(function (r) { var li = el('li'); li.appendChild(el('strong', null, Q[r.i].z)); li.appendChild(el('span', null, Q[r.i].fix)); ol.appendChild(li); });
      card.appendChild(ol);
    }
    var act = el('div', 'quiz-actions');
    var a = el('a', 'btn-primary', T.book); a.href = CAL; a.target = '_blank'; a.rel = 'noopener'; act.appendChild(a);
    var again = el('button', 'quiz-back', T.again); again.type = 'button'; again.addEventListener('click', function () { ans = []; step = 0; render(); }); act.appendChild(again);
    card.appendChild(act);
    card.appendChild(el('p', 'quiz-note', T.note));
    root.appendChild(card);
    focusH(h);
  }

  intro();
})();
