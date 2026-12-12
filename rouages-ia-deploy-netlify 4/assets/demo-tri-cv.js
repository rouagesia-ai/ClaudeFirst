/* Rouages IA : démo de tri de CV (DÉMO / CONCEPT).
 * Tout roule dans le navigateur. Aucune donnée n'est envoyée nulle part.
 * Les candidatures sont fictives. Le tri utilise des règles simples (mots-clés),
 * pas un modèle d'IA : c'est dit clairement sur la page. */
(function () {
  "use strict";
  var root = document.getElementById("demo-tri");
  if (!root) return;
  var LANG = (document.documentElement.lang || "fr").slice(0, 2) === "en" ? "en" : "fr";

  // ---------------------------------------------------------------- Textes
  var T = {
    fr: {
      job: "Le poste (fictif)",
      jobTitle: "Coordonnateur ou coordonnatrice logistique",
      jobMeta: "Poste fictif · Laval · Temps plein",
      weightsHelp: "Réglez l'importance de chaque critère. Le classement se met à jour tout seul.",
      must: "obligatoire",
      cands: "Les candidatures (fictives)",
      candsHelp: "Les noms sont masqués. Vous pouvez modifier le texte d'un CV pour voir le score changer.",
      editWarn: "Rien n'est envoyé : tout reste dans votre navigateur. Par prudence, n'y collez pas un vrai CV.",
      reset: "Remettre le texte d'origine",
      run: "Lancer le tri",
      rerun: "Relancer le tri",
      steps: ["Lecture des 4 candidatures…", "Repérage des critères dans chaque CV…", "Calcul des scores selon vos réglages…", "Rédaction des résumés pour le recruteur…"],
      results: "Résultat du tri",
      resultsHelp: "Classement proposé. Aucun candidat n'est rejeté par le système : c'est le recruteur qui décide.",
      score: "score",
      met: "critères trouvés",
      found: "Trouvé :",
      q1: "« ", q2: " »",
      notFound: "Non trouvé dans le CV",
      flagMust: "Critère obligatoire non trouvé : à valider en entrevue, pas un rejet automatique.",
      summary: "Résumé",
      questions: "Questions suggérées pour l'appel",
      decide: "Décision du recruteur",
      dMeet: "À rencontrer",
      dKeep: "À garder en banque",
      dNo: "Pas pour ce poste",
      shortTitle: "Liste courte pour le client",
      shortHelp: "Générée à partir des candidatures marquées « À rencontrer ».",
      shortEmpty: "Marquez au moins une candidature « À rencontrer » pour générer la liste courte.",
      copy: "Copier le texte",
      copied: "Copié!",
      cand: "Candidature",
      yrs: function (n) { return n + (n > 1 ? " ans" : " an") + " d'expérience en logistique"; },
      sumMet: function (a, b) { return "Répond à " + a + " critère" + (a > 1 ? "s" : "") + " sur " + b + "."; },
      sumStrong: "Points forts : ",
      sumCheck: "À vérifier : ",
      none: "aucun",
      shortIntro: "Bonjour,\n\nVoici les profils que nous vous proposons de rencontrer pour le poste de coordonnateur ou coordonnatrice logistique. Les noms sont masqués dans ce document de démonstration.\n",
      shortOutro: "\nOn peut planifier les entrevues cette semaine si ça vous convient.\n\n(Texte généré par la démo Rouages IA · données fictives)",
      demoFoot: "DÉMO / CONCEPT · données fictives · règles simples dans le navigateur, sans IA"
    },
    en: {
      job: "The position (fictional)",
      jobTitle: "Logistics Coordinator",
      jobMeta: "Fictional position · Laval · Full time",
      weightsHelp: "Set how much each criterion matters. The ranking updates on its own.",
      must: "must-have",
      cands: "The applications (fictional)",
      candsHelp: "Names are hidden. You can edit a resume's text to see the score change.",
      editWarn: "Nothing is sent: everything stays in your browser. To be safe, do not paste a real resume.",
      reset: "Restore original text",
      run: "Run the screening",
      rerun: "Run again",
      steps: ["Reading the 4 applications…", "Finding the criteria in each resume…", "Computing scores from your settings…", "Writing summaries for the recruiter…"],
      results: "Screening result",
      resultsHelp: "Suggested ranking. No candidate is rejected by the system: the recruiter decides.",
      score: "score",
      met: "criteria found",
      found: "Found:",
      q1: "\u201c", q2: "\u201d",
      notFound: "Not found in the resume",
      flagMust: "Must-have not found: check it during the interview, not an automatic rejection.",
      summary: "Summary",
      questions: "Suggested questions for the call",
      decide: "Recruiter's decision",
      dMeet: "Interview",
      dKeep: "Keep on file",
      dNo: "Not for this role",
      shortTitle: "Shortlist for the client",
      shortHelp: "Generated from the applications marked “Interview”.",
      shortEmpty: "Mark at least one application “Interview” to generate the shortlist.",
      copy: "Copy text",
      copied: "Copied!",
      cand: "Application",
      yrs: function (n) { return n + (n > 1 ? " years" : " year") + " of logistics experience"; },
      sumMet: function (a, b) { return "Meets " + a + " of " + b + " criteria."; },
      sumStrong: "Strengths: ",
      sumCheck: "To check: ",
      none: "none",
      shortIntro: "Hello,\n\nHere are the profiles we suggest you meet for the Logistics Coordinator role. Names are hidden in this demonstration document.\n",
      shortOutro: "\nWe can schedule the interviews this week if that works for you.\n\n(Text generated by the Rouages IA demo · fictional data)",
      demoFoot: "DEMO / CONCEPT · fictional data · simple rules in the browser, no AI"
    }
  }[LANG];

  // ------------------------------------------------------------- Critères
  // Chaque critère est repéré dans le texte du CV par une expression régulière.
  function yearsOf(text) {
    var m = text.match(/(?:logistique|logistics)[^\n:]*:\s*(\d+)\s*(?:ans?|years?)/i);
    return m ? parseInt(m[1], 10) : 0;
  }
  function weeksOf(text) {
    if (/(?:disponibilit[ée]|availability)\s*:\s*(?:imm[ée]diate|immediately|now)/i.test(text)) return 0;
    var m = text.match(/(?:disponibilit[ée]|availability)[^\n]*?(\d+)\s*(?:semaines?|weeks?)/i);
    return m ? parseInt(m[1], 10) : 99;
  }
  var CRIT = [
    { id: "exp", w: 30, must: true,
      fr: "3 ans ou plus en logistique ou transport", en: "3+ years in logistics or transportation",
      q: { fr: "Pouvez-vous me décrire votre expérience en logistique en dehors de votre poste actuel?", en: "Can you walk me through your logistics experience outside your current role?" },
      test: function (t) { return yearsOf(t) >= 3; },
      find: /(?:logistique|logistics)[^\n:]*:\s*\d+[^\n]*/i },
    { id: "bil", w: 20, must: true,
      fr: "Français et anglais fonctionnel", en: "English and functional French",
      q: { fr: "Seriez-vous à l'aise de faire un appel avec un transporteur en anglais?", en: "Would you be comfortable handling a call with a carrier in French?" },
      test: function (t) { return LANG === "fr" ? /anglais\s*:\s*(fonctionnel|courant|avanc[ée]|langue maternelle)/i.test(t) : /french\s*:\s*(functional|fluent|advanced|native)/i.test(t); },
      find: LANG === "fr" ? /^.*anglais.*$/im : /^.*french.*$/im },
    { id: "wms", w: 15,
      fr: "WMS ou ERP (SAP, Oracle, Manhattan…)", en: "WMS or ERP (SAP, Oracle, Manhattan…)",
      q: { fr: "Quels logiciels de gestion d'entrepôt ou ERP avez-vous utilisés au quotidien?", en: "Which warehouse or ERP software have you used day to day?" },
      test: function (t) { return /\b(SAP|WMS|ERP|Oracle|Manhattan)\b/.test(t); },
      find: /^.*\b(SAP|WMS|ERP|Oracle|Manhattan)\b.*$/m },
    { id: "car", w: 15,
      fr: "Gestion de transporteurs ou répartition", en: "Carrier management or dispatch",
      q: { fr: "Avez-vous déjà négocié ou suivi des tarifs avec des transporteurs?", en: "Have you ever negotiated or tracked rates with carriers?" },
      test: function (t) { return /transporteurs?|r[ée]partit|carriers?|dispatch/i.test(t); },
      find: /^.*(transporteurs?|r[ée]partit|carriers?|dispatch).*$/im },
    { id: "xls", w: 10,
      fr: "Excel avancé (tableaux croisés, RECHERCHEV)", en: "Advanced Excel (pivot tables, VLOOKUP)",
      q: { fr: "Quel est le fichier Excel le plus complexe que vous avez bâti?", en: "What is the most complex Excel file you have built?" },
      test: function (t) { return /tableaux crois[ée]s|RECHERCHEV|Power Query|pivot|VLOOKUP|XLOOKUP/i.test(t); },
      find: /^.*(tableaux crois[ée]s|RECHERCHEV|Power Query|pivot|VLOOKUP|XLOOKUP).*$/im },
    { id: "dis", w: 10,
      fr: "Disponible d'ici 4 semaines", en: "Available within 4 weeks",
      q: { fr: "Quelle est votre date de disponibilité réaliste, préavis compris?", en: "What is your realistic start date, including notice?" },
      test: function (t) { return weeksOf(t) <= 4; },
      find: /^.*(disponibilit[ée]|availability).*$/im }
  ];

  // --------------------------------------------------- Candidatures fictives
  var CV = {
    fr: [
      "Candidature A (fictive)\nCoordonnatrice transport, distributeur alimentaire (fictif), Laval\nExpérience en logistique : 6 ans\nPlanification quotidienne des livraisons et suivi de 12 transporteurs régionaux.\nUtilisation de SAP pour les commandes et les réceptions.\nRapports hebdomadaires dans Excel (tableaux croisés dynamiques).\nLangues : français (langue maternelle), anglais : courant\nDisponibilité : 2 semaines",
      "Candidature B (fictive)\nAgent logistique, centre de distribution (fictif), Boisbriand\nExpérience en logistique : 2 ans\nAvant : 4 ans en service à la clientèle dans le commerce de détail.\nSaisie des expéditions dans le WMS Manhattan.\nExcel : notions de base.\nLangues : français, anglais : fonctionnel\nDisponibilité : immédiate",
      "Candidature C (fictive)\nRépartiteur, entreprise de camionnage (fictive), Saint-Laurent\nExpérience en logistique : 8 ans\nRépartition de 30 camions et coordination avec les transporteurs sous-traitants.\nSuivi des coûts dans Excel (RECHERCHEV, filtres avancés).\nLangues : français, anglais : notions\nDisponibilité : 8 semaines (préavis à respecter)",
      "Candidature D (fictive)\nAcheteuse, usine de pièces (fictive), Terrebonne\nExpérience en logistique : 4 ans (approvisionnement)\nGestion des commandes fournisseurs dans Oracle ERP.\nAutomatisation de rapports avec Power Query.\nLangues : français, anglais : avancé\nDisponibilité : 3 semaines"
    ],
    en: [
      "Application A (fictional)\nTransportation Coordinator, food distributor (fictional), Laval\nLogistics experience: 6 years\nDaily delivery planning and follow-up with 12 regional carriers.\nUses SAP for orders and receiving.\nWeekly reports in Excel (pivot tables).\nLanguages: English (native), French: fluent\nAvailability: 2 weeks",
      "Application B (fictional)\nLogistics Agent, distribution centre (fictional), Boisbriand\nLogistics experience: 2 years\nBefore: 4 years in retail customer service.\nEnters shipments in the Manhattan WMS.\nExcel: basic.\nLanguages: English, French: functional\nAvailability: immediately",
      "Application C (fictional)\nDispatcher, trucking company (fictional), Saint-Laurent\nLogistics experience: 8 years\nDispatch for 30 trucks and coordination with subcontracted carriers.\nCost tracking in Excel (VLOOKUP, advanced filters).\nLanguages: English, French: basic\nAvailability: 8 weeks (notice period)",
      "Application D (fictional)\nBuyer, parts plant (fictional), Terrebonne\nLogistics experience: 4 years (procurement)\nManages supplier orders in Oracle ERP.\nAutomated reports with Power Query.\nLanguages: English, French: advanced\nAvailability: 3 weeks"
    ]
  }[LANG];

  // ------------------------------------------------------------------ État
  var state = {
    weights: CRIT.map(function (c) { return c.w; }),
    texts: CV.slice(),
    active: 0,
    ran: false,
    decisions: {}
  };
  var LETTERS = ["A", "B", "C", "D"];

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function el(id) { return document.getElementById(id); }

  // --------------------------------------------------------------- Analyse
  function analyse(i) {
    var text = state.texts[i];
    var total = 0, got = 0, rows = [];
    CRIT.forEach(function (c, k) {
      var w = state.weights[k];
      var ok = c.test(text);
      var m = text.match(c.find);
      total += w;
      if (ok) got += w;
      rows.push({ c: c, ok: ok, ev: ok && m ? m[0].trim() : "", w: w });
    });
    var score = total ? Math.round((got / total) * 100) : 0;
    var metRows = rows.filter(function (r) { return r.ok; });
    var missRows = rows.filter(function (r) { return !r.ok && r.w > 0; });
    var yrs = yearsOf(text);
    var firstLine = (text.split("\n")[1] || "").trim();
    var summary = firstLine + ". " + T.yrs(yrs) + ". " + T.sumMet(metRows.length, rows.length) + " " +
      T.sumStrong + (metRows.length ? metRows.map(function (r) { return r.c[LANG].toLowerCase(); }).join(", ") : T.none) + ". " +
      T.sumCheck + (missRows.length ? missRows.map(function (r) { return r.c[LANG].toLowerCase(); }).join(", ") : T.none) + ".";
    return {
      i: i, score: score, rows: rows, summary: summary,
      mustMiss: rows.some(function (r) { return r.c.must && !r.ok && r.w > 0; }),
      questions: missRows.map(function (r) { return r.c.q[LANG]; }).slice(0, 3)
    };
  }

  // ----------------------------------------------------------------- Rendu
  function renderCriteria() {
    el("dt-crit").innerHTML = CRIT.map(function (c, k) {
      return '<div class="dt-crit"><label for="dt-w' + k + '"><span>' + esc(c[LANG]) +
        (c.must ? ' <em class="dt-must">' + T.must + "</em>" : "") + '</span><output id="dt-o' + k + '" class="mono">' +
        state.weights[k] + '</output></label><input type="range" min="0" max="30" step="5" id="dt-w' + k + '" value="' + state.weights[k] + '"></div>';
    }).join("");
    CRIT.forEach(function (c, k) {
      el("dt-w" + k).addEventListener("input", function (e) {
        state.weights[k] = parseInt(e.target.value, 10);
        el("dt-o" + k).textContent = state.weights[k];
        if (state.ran) renderResults();
      });
    });
  }

  function renderTabs() {
    el("dt-tabs").innerHTML = LETTERS.map(function (L, i) {
      return '<button type="button" role="tab" aria-selected="' + (i === state.active) + '" data-i="' + i + '">' + T.cand + " " + L + "</button>";
    }).join("");
    Array.prototype.forEach.call(el("dt-tabs").querySelectorAll("button"), function (b) {
      b.addEventListener("click", function () {
        state.active = parseInt(b.getAttribute("data-i"), 10);
        renderTabs();
        el("dt-cv").value = state.texts[state.active];
      });
    });
  }

  function renderResults() {
    var list = state.texts.map(function (_, i) { return analyse(i); });
    list.sort(function (a, b) { return b.score - a.score || a.i - b.i; });
    el("dt-out").innerHTML = list.map(function (a, rank) {
      var d = state.decisions[a.i] || "";
      var crit = a.rows.map(function (r) {
        return '<li class="' + (r.ok ? "ok" : "ko") + (r.w === 0 ? " off" : "") + '"><span class="mono">' + (r.ok ? "✓" : "✗") + "</span> " +
          esc(r.c[LANG]) + (r.ok ? ' <small>' + T.found + " " + T.q1 + esc(r.ev) + T.q2 + "</small>" : " <small>" + T.notFound + "</small>") + "</li>";
      }).join("");
      var qs = a.questions.length ? '<h4>' + T.questions + '</h4><ul class="dt-q">' + a.questions.map(function (q) { return "<li>" + esc(q) + "</li>"; }).join("") + "</ul>" : "";
      var btn = function (v, label) {
        return '<button type="button" class="dt-dec' + (d === v ? " on" : "") + '" data-i="' + a.i + '" data-v="' + v + '" aria-pressed="' + (d === v) + '">' + label + "</button>";
      };
      return '<article class="dt-card"><header><span class="dt-rank mono">#' + (rank + 1) + '</span><h3>' + T.cand + " " + LETTERS[a.i] +
        '</h3><div class="dt-score"><span class="mono">' + a.score + '</span><small>/100 ' + T.score + '</small></div></header>' +
        '<div class="dt-bar"><span style="width:' + a.score + '%"></span></div>' +
        (a.mustMiss ? '<p class="dt-flag">' + T.flagMust + "</p>" : "") +
        '<h4>' + T.summary + '</h4><p class="dt-sum">' + esc(a.summary) + "</p>" +
        '<ul class="dt-rows">' + crit + "</ul>" + qs +
        '<div class="dt-decide"><h4>' + T.decide + "</h4>" + btn("meet", T.dMeet) + btn("keep", T.dKeep) + btn("no", T.dNo) + "</div></article>";
    }).join("");
    Array.prototype.forEach.call(el("dt-out").querySelectorAll(".dt-dec"), function (b) {
      b.addEventListener("click", function () {
        var i = b.getAttribute("data-i"), v = b.getAttribute("data-v");
        state.decisions[i] = state.decisions[i] === v ? "" : v;
        renderResults();
      });
    });
    renderShortlist(list);
  }

  function renderShortlist(list) {
    var picked = list.filter(function (a) { return state.decisions[a.i] === "meet"; });
    var box = el("dt-short");
    if (!picked.length) {
      box.innerHTML = '<p class="dt-muted">' + T.shortEmpty + "</p>";
      return;
    }
    var txt = T.shortIntro + picked.map(function (a) {
      return "\n• " + T.cand + " " + LETTERS[a.i] + " (" + a.score + "/100)\n  " + a.summary;
    }).join("\n") + "\n" + T.shortOutro;
    box.innerHTML = '<pre class="dt-pre">' + esc(txt) + '</pre><button type="button" class="btn-ghost" id="dt-copy">' + T.copy + "</button>";
    el("dt-copy").addEventListener("click", function () {
      var b = this;
      var done = function () { b.textContent = T.copied; setTimeout(function () { b.textContent = T.copy; }, 1600); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, done);
      else done();
    });
  }

  function run() {
    var btn = el("dt-run");
    btn.disabled = true;
    el("dt-results").hidden = false;
    var log = el("dt-log");
    log.innerHTML = "";
    el("dt-out").innerHTML = "";
    el("dt-short").innerHTML = "";
    var k = 0;
    (function next() {
      if (k < T.steps.length) {
        log.innerHTML += '<li class="mono">' + esc(T.steps[k]) + "</li>";
        k++;
        setTimeout(next, 450);
      } else {
        state.ran = true;
        renderResults();
        btn.disabled = false;
        btn.textContent = T.rerun;
        el("dt-results").scrollIntoView({ behavior: "smooth", block: "start" });
      }
    })();
  }

  // -------------------------------------------------------------- Montage
  root.innerHTML =
    '<div class="dt-grid">' +
      '<section class="dt-panel"><h2>' + T.job + '</h2><p class="dt-job">' + T.jobTitle + '</p><p class="dt-muted mono">' + T.jobMeta + '</p>' +
        '<p class="dt-muted">' + T.weightsHelp + '</p><div id="dt-crit"></div></section>' +
      '<section class="dt-panel"><h2>' + T.cands + '</h2><p class="dt-muted">' + T.candsHelp + '</p>' +
        '<div class="dt-tabs" role="tablist" id="dt-tabs"></div>' +
        '<textarea id="dt-cv" class="mono" rows="11" spellcheck="false" aria-label="CV"></textarea>' +
        '<p class="dt-warn">' + T.editWarn + '</p><button type="button" class="dt-link" id="dt-reset">' + T.reset + '</button></section>' +
    '</div>' +
    '<div class="dt-run-wrap"><button type="button" class="btn-primary" id="dt-run">' + T.run + '</button><span class="dt-muted mono">' + T.demoFoot + '</span></div>' +
    '<section id="dt-results" class="dt-results" hidden><h2>' + T.results + '</h2><p class="dt-muted">' + T.resultsHelp + '</p>' +
      '<ul class="dt-log" id="dt-log"></ul><div class="dt-out" id="dt-out"></div>' +
      '<div class="dt-panel dt-shortwrap"><h3>' + T.shortTitle + '</h3><p class="dt-muted">' + T.shortHelp + '</p><div id="dt-short"></div></div></section>';

  renderCriteria();
  renderTabs();
  var ta = el("dt-cv");
  ta.value = state.texts[0];
  ta.addEventListener("input", function () {
    state.texts[state.active] = ta.value;
    if (state.ran) renderResults();
  });
  el("dt-reset").addEventListener("click", function () {
    state.texts[state.active] = CV[state.active];
    ta.value = CV[state.active];
    if (state.ran) renderResults();
  });
  el("dt-run").addEventListener("click", run);
})();
