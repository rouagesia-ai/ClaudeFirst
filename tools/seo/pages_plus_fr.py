# Pages ajoutées en décembre 2026 (FR) : 4 pages recrutement par tâche + section « Autres secteurs ».
# Voix « nous / Rouages IA ». Aucun chiffre, client ou témoignage inventé.
# Les exemples sont étiquetés DÉMO / CONCEPT. Faits juridiques vérifiés sur LégisQuébec (P-39.1),
# la CAI et le CRTC / ISDE (Loi canadienne anti-pourriel).

LOI_FR = "https://www.legisquebec.gouv.qc.ca/fr/document/lc/P-39.1"
CAI_RECRUT = "https://www.cai.gouv.qc.ca/protection-renseignements-personnels/sujets-et-domaines-dinteret/operation-recrutemement-emploi"
CRTC_FAQ_FR = "https://crtc.gc.ca/fra/com500/faq500.htm"

DEMO = '<span class="tag-demo">DÉMO / CONCEPT</span>'
HONNETE = ('<div class="notice"><strong>Pour être transparents :</strong> Rouages IA est une jeune agence et '
           'nous n\'avons pas encore de client dans ce secteur. Les exemples présentés sur ces pages sont des concepts, '
           'pas des résultats. Les mécaniques (relances, rendez-vous, formulaires, documents) sont les mêmes d\'un secteur à l\'autre.</div>')
WAITLIST = ('<p class="prose" style="margin-top:22px;"><strong>Nouveaux mandats à partir de janvier.</strong> '
            '<a class="inline-link" href="#" data-cal-link="rouagesia/appel-decouverte" data-cal-config=\'{"layout":"month_view"}\'>Réservez un appel de 20 minutes</a> '
            'pour en parler, sans engagement.</p>')

PAGES = {}

# ---------------------------------------------------------------------------
# Recrutement : pages par tâche
# ---------------------------------------------------------------------------
PAGES["planification-entrevues-recrutement"] = dict(
    title="Planification d'entrevues automatisée pour cabinets de recrutement | Rouages IA",
    desc="Fini les allers-retours de courriels pour fixer une entrevue : lien de réservation, confirmation au candidat et au client, rappels et gestion des annulations. Pour cabinets de recrutement au Québec.",
    crumb="Planification d'entrevues",
    eyebrow="Recrutement · Planification",
    h1="Planifier les entrevues sans les allers-retours de courriels",
    lead="Trouver une plage qui convient au candidat, au recruteur et au client employeur peut prendre plus de messages que l'entrevue elle-même. Nous automatisons la partie mécanique : proposer, confirmer, rappeler, et réagir quand quelqu'un annule.",
    body="""
<section class="block">
  <h2>Ce qui est automatisé</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Invitation avec choix de plage</h3><p>Le candidat reçoit un lien qui montre seulement les plages libres dans le calendrier du recruteur ou du client. Il choisit, c'est réservé.</p></div>
    <div class="card"><span class="num">02</span><h3>Confirmation à tout le monde</h3><p>Candidat, recruteur et client reçoivent la même information : date, heure, lieu ou lien de visioconférence, nom des personnes présentes.</p></div>
    <div class="card"><span class="num">03</span><h3>Rappel la veille</h3><p>Un rappel court part automatiquement. Le candidat peut confirmer ou demander un changement en un clic.</p></div>
    <div class="card"><span class="num">04</span><h3>Annulations et reports</h3><p>Si le candidat annule, le recruteur est avisé tout de suite et le candidat reçoit un nouveau lien. Personne ne découvre l'absence en attendant dans une salle vide.</p></div>
    <div class="card"><span class="num">05</span><h3>Fiche à jour</h3><p>L'étape « entrevue prévue » s'inscrit dans votre ATS, votre CRM ou votre fichier de suivi, sans copier-coller.</p></div>
    <div class="card"><span class="num">06</span><h3>Après l'entrevue</h3><p>Le lendemain, le recruteur reçoit une tâche : demander la rétroaction du client. C'est souvent là que les dossiers s'endorment.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Ce qui reste entre vos mains</h2>
  <ul>
    <li>Le choix des candidats invités en entrevue.</li>
    <li>Les messages délicats : un report demandé par le client, une entrevue qui s'est mal passée.</li>
    <li>Les plages que vous ouvrez ou non. L'outil ne réserve jamais un moment que vous n'avez pas rendu disponible.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Avec quels outils</h2>
  <p>Selon ce que vous utilisez déjà : Outlook ou Google Agenda, Microsoft Bookings, Calendly ou Cal.com pour la réservation, Teams, Zoom ou Google Meet pour les rencontres à distance, et votre ATS ou un simple Google Sheets pour le suivi. Nous partons de vos outils au lieu de vous en imposer un nouveau.</p>
  <p>Un point à vérifier : où ces outils hébergent les données. Si les renseignements des candidats sortent du Québec, la Loi 25 demande une évaluation des facteurs relatifs à la vie privée avant de les communiquer. Nous vous signalons chaque cas pendant la conception.</p>
</section>

<section class="block prose">
  <h2>Un exemple concret</h2>
  <p>""" + DEMO + """</p>
  <p>Un cabinet de 8 personnes place des techniciens en maintenance. Chaque entrevue implique le candidat, un recruteur et un contremaître chez le client, souvent disponible seulement tôt le matin. Le contremaître partage 3 plages par semaine dans un calendrier. Les candidats présélectionnés reçoivent un lien vers ces plages seulement. La confirmation part aux trois personnes, avec l'adresse de l'usine. La veille, un rappel au candidat. S'il annule, le recruteur reçoit une alerte et la plage redevient libre.</p>
  <p>C'est un scénario illustratif, pas un client réel.</p>
</section>

<section class="block prose">
  <h2>Forfait et liens utiles</h2>
  <p>La planification d'entrevues fait partie du <a href="/forfait-automatisation-pro">forfait Automatisation Pro</a> (dès 2 800 $, paiement unique). Elle se combine bien avec les <a href="/relances-candidats-automatiques">relances automatiques de candidats</a> et le <a href="/rapports-clients-recrutement">suivi des mandats pour vos clients</a>. Vue d'ensemble : <a href="/automatisation-recrutement">automatisation pour cabinets de recrutement</a>.</p>
</section>
""",
    faq=[
        ("Le candidat doit-il créer un compte pour réserver?", "Non. Il clique sur un lien, choisit une plage et entre son nom et son courriel. C'est tout."),
        ("Est-ce que ça fonctionne si le client employeur gère son propre calendrier?", "Oui, si le client accepte de partager ses disponibilités (par exemple quelques plages fixes par semaine). Sinon, le recruteur propose les plages lui-même et le reste de la mécanique (confirmation, rappel, suivi) reste automatique."),
        ("Les rappels peuvent-ils partir par texto?", "Oui, si vos outils le permettent et que le candidat a fourni son numéro. Un rappel d'entrevue sans contenu promotionnel n'est généralement pas un message commercial au sens de la loi canadienne anti-pourriel, mais nous gardons ces messages strictement informatifs."),
    ],
    cta_h="Combien de courriels pour fixer une seule entrevue?",
    cta_p="En 20 minutes, on regarde votre façon de planifier et on vous dit ce qui peut être automatisé, et ce qui ne vaut pas la peine.",
)

PAGES["relances-candidats-automatiques"] = dict(
    title="Relances automatiques de candidats et de clients | Rouages IA",
    desc="Relances de candidats silencieux, rappels internes aux recruteurs, suivis de rétroaction client : des séquences simples qui s'arrêtent dès qu'une personne répond. Pour cabinets de recrutement au Québec.",
    crumb="Relances automatiques",
    eyebrow="Recrutement · Relances",
    h1="Des relances qui partent à temps, et qui s'arrêtent quand il faut",
    lead="Un bon candidat qui ne répond plus, un client qui tarde à donner sa rétroaction, un dossier oublié dans la pile : les relances sont la tâche que tout le monde sait importante et que personne n'a le temps de faire. Nous les rendons automatiques, sans qu'elles sonnent comme un robot.",
    body="""
<section class="block">
  <h2>Les relances que nous mettons en place</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Le rappel interne</h3><p>Pas de réponse d'un candidat après le délai que vous choisissez? Le recruteur reçoit une tâche. C'est la base, et souvent ce qui règle le plus d'oublis.</p></div>
    <div class="card"><span class="num">02</span><h3>La relance au candidat</h3><p>Un message court, écrit avec vos mots, qui part après quelques jours de silence. Une deuxième au plus, puis le dossier passe à « inactif ».</p></div>
    <div class="card"><span class="num">03</span><h3>La rétroaction du client</h3><p>Une présentation de candidat sans nouvelle du client? Le recruteur est avisé, ou un rappel poli part au client, selon votre choix.</p></div>
    <div class="card"><span class="num">04</span><h3>Fermer la boucle</h3><p>Un message respectueux aux candidats non retenus à l'étape du tri, au lieu du silence. Votre réputation auprès des candidats en dépend.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Les règles qui évitent l'effet « robot »</h2>
  <ul>
    <li><strong>Arrêt immédiat :</strong> dès qu'une personne répond, la séquence s'arrête et un humain prend le relais.</li>
    <li><strong>Peu de messages :</strong> deux relances au maximum. Au-delà, ça nuit plus que ça aide.</li>
    <li><strong>Vos mots :</strong> les modèles sont écrits avec vous, signés par le recruteur, et adaptés au mandat.</li>
    <li><strong>Pas de mauvaises nouvelles automatiques après une entrevue :</strong> un candidat qui a rencontré votre client mérite un message personnel.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Et la loi?</h2>
  <p>Une relance liée à une candidature en cours, sans promotion, sert le processus pour lequel le candidat vous a donné ses coordonnées. Les choses changent quand le message devient commercial (offrir vos services à un employeur, par exemple) : la loi canadienne anti-pourriel exige alors un consentement, l'identification de l'expéditeur et un moyen de se désabonner. Nous gardons les deux types de messages bien séparés.</p>
  <p>Côté Loi 25, les renseignements des candidats servent aux fins pour lesquelles ils ont été recueillis. Une relance pour un autre mandat demande le consentement du candidat à conserver son dossier. Plus de détails dans notre article <a href="/blog/loi-25-cv-candidats">Loi 25 et CV</a>.</p>
</section>

<section class="block prose">
  <h2>Pour aller plus loin</h2>
  <p>Notre article <a href="/blog/relancer-candidats-automatisation">Relancer les candidats sans y passer vos journées</a> détaille quoi automatiser et quoi garder humain. Le <a href="/cas-usage">cas d'usage du candidat silencieux</a> montre un exemple (DÉMO / CONCEPT). Les relances font partie du <a href="/forfait-automatisation-pro">forfait Automatisation Pro</a> (dès 2 800 $).</p>
</section>
""",
    faq=[
        ("Peut-on commencer petit?", "Oui, c'est même ce que nous recommandons : une seule situation (par exemple le candidat qui ne répond pas après un premier contact), un rappel interne et une relance. On mesure avec vos propres données, puis on ajoute la suivante."),
        ("Les relances partent-elles de notre adresse courriel?", "Oui. Elles partent de la boîte du recruteur ou d'une adresse de votre cabinet, pas d'un domaine inconnu. Les réponses arrivent donc au bon endroit."),
        ("Et si notre ATS a déjà des séquences?", "Tant mieux. Nous commençons par configurer ce que vous payez déjà avant de construire quoi que ce soit."),
    ],
    cta_h="Combien de bons candidats perdez-vous faute de relance?",
    cta_p="Un appel de 20 minutes pour regarder où les dossiers s'endorment chez vous.",
)

PAGES["loi-25-cabinets-recrutement"] = dict(
    title="Loi 25 pour cabinets de recrutement : automatiser la conformité au quotidien | Rouages IA",
    desc="Avis aux candidats, consentements datés, rappels de destruction, registre des incidents : comment des automatisations simples aident un cabinet de recrutement à appliquer la Loi 25 au quotidien.",
    crumb="Loi 25 et recrutement",
    eyebrow="Recrutement · Loi 25",
    h1="Loi 25 : appliquer les règles au quotidien sans y penser à chaque fois",
    lead="La plupart des cabinets savent ce que la Loi 25 demande. Le vrai problème, c'est d'y penser à chaque candidature, chaque présentation et chaque mandat fermé. Nous automatisons les gestes répétitifs pour que la règle s'applique même dans une semaine de fou.",
    body=f"""
<section class="block prose">
  <div class="notice"><strong>Important :</strong> nous ne sommes pas des avocats et cette page n'est pas un avis juridique. Nous configurons des outils de façon prudente. Vos politiques devraient être validées par un professionnel. Sources : <a href="{LOI_FR}" rel="noopener">Loi sur la protection des renseignements personnels dans le secteur privé (P-39.1)</a> et la page <a href="{CAI_RECRUT}" rel="noopener">recrutement de la CAI</a>.</div>
</section>

<section class="block">
  <h2>Ce que la loi demande, et ce qu'on peut automatiser</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Informer le candidat</h3><p>La loi (art. 8) demande d'informer la personne des fins de la collecte et de ses droits. <strong>Automatisé :</strong> le bon texte dans le formulaire et dans l'accusé de réception, toujours le même, toujours envoyé.</p></div>
    <div class="card"><span class="num">02</span><h3>Consentement avant de transmettre un CV</h3><p>Communiquer un CV à un client demande le consentement du candidat, sauf exception (art. 13). <strong>Automatisé :</strong> une demande d'accord au candidat, et la date de sa réponse notée au dossier.</p></div>
    <div class="card"><span class="num">03</span><h3>Garder un CV pour un autre poste</h3><p>Un renseignement sert aux fins prévues, à moins que la personne consente à une autre utilisation (art. 12). <strong>Automatisé :</strong> une case distincte au formulaire, et le consentement enregistré avec sa date.</p></div>
    <div class="card"><span class="num">04</span><h3>Détruire à la fin du mandat</h3><p>Une fois les fins atteintes, les renseignements sont détruits ou anonymisés (art. 23). <strong>Automatisé :</strong> à la fermeture d'un mandat, une liste des dossiers à traiter et un rappel au responsable. La destruction reste une décision humaine.</p></div>
    <div class="card"><span class="num">05</span><h3>Décision entièrement automatisée</h3><p>Si une décision est fondée exclusivement sur un traitement automatisé, la personne doit en être informée (art. 12.1). <strong>Notre choix :</strong> aucun rejet automatique par défaut. Une personne décide.</p></div>
    <div class="card"><span class="num">06</span><h3>Registre des incidents</h3><p>Toute entreprise doit tenir un registre des incidents de confidentialité (art. 3.8) et aviser la CAI et les personnes en cas de risque de préjudice sérieux (art. 3.5). <strong>Automatisé :</strong> un formulaire interne simple qui alimente le registre et avise le responsable.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Vos outils hébergés hors du Québec</h2>
  <p>Beaucoup d'ATS, de CRM et d'outils d'IA hébergent leurs données ailleurs au Canada ou aux États-Unis. Avant de communiquer des renseignements personnels à l'extérieur du Québec, la loi exige une évaluation des facteurs relatifs à la vie privée (art. 17). Quand nous concevons une automatisation, nous dressons la liste des outils qui touchent aux données des candidats et de l'endroit où ils les hébergent. C'est un bon point de départ pour vos évaluations.</p>
  <p>Même chose pour l'IA : la CAI recommande d'informer les candidats dès le début du processus si vous utilisez un système d'IA. Notre article <a href="/blog/ia-tri-candidatures-loi-25">IA et tri des candidatures</a> fait le tour de la question.</p>
</section>

<section class="block prose">
  <h2>Ce que nous ne faisons pas</h2>
  <ul>
    <li>Rédiger votre politique de confidentialité à la place d'un avocat.</li>
    <li>Vous garantir la conformité. Les outils aident à appliquer les règles, ils ne remplacent pas la responsabilité de la personne en charge de la protection des renseignements personnels dans votre cabinet.</li>
    <li>Supprimer des dossiers automatiquement sans validation humaine.</li>
  </ul>
  <p>Pour comprendre les règles en détail, lisez <a href="/blog/loi-25-cv-candidats">Loi 25 et CV : quoi faire avec les candidatures</a>. Pour voir comment on les intègre à un projet, consultez le <a href="/forfait-automatisation-pro">forfait Automatisation Pro</a>.</p>
</section>
""",
    faq=[
        ("Qui est responsable de la protection des renseignements personnels dans un petit cabinet?", "Par défaut, la personne qui exerce la plus haute autorité dans l'entreprise. Elle peut déléguer cette fonction par écrit (art. 3.1). Son titre et ses coordonnées doivent être publiés sur le site de l'entreprise (art. 3.2)."),
        ("Est-ce qu'un CV anonymisé échappe aux règles?", "La loi permet d'anonymiser pour des fins sérieuses et légitimes, mais la CAI juge qu'il est quasi impossible de garantir qu'un renseignement ne sera jamais réidentifié, et elle privilégie la destruction. Nous suivons cette prudence."),
        ("Pouvez-vous faire l'évaluation des facteurs relatifs à la vie privée pour nous?", "Non, ce n'est pas notre métier. Nous vous fournissons l'information technique (quels outils, quelles données, où elles sont hébergées) qui sert de base à cette évaluation."),
    ],
    cta_h="La règle, vous la connaissez. Le temps pour l'appliquer, c'est autre chose.",
    cta_p="En 20 minutes, on regarde où les gestes Loi 25 se perdent dans votre processus.",
)

PAGES["rapports-clients-recrutement"] = dict(
    title="Suivi des mandats et rapports automatiques aux clients employeurs | Rouages IA",
    desc="Un résumé hebdomadaire par mandat, prêt à envoyer au client employeur : candidats présentés, entrevues, rétroactions en attente. Généré à partir de vos outils, relu par le recruteur.",
    crumb="Rapports aux clients",
    eyebrow="Recrutement · Suivi des mandats",
    h1="Tenir vos clients employeurs au courant, sans écrire le rapport à la main",
    lead="Un client qui n'a pas de nouvelles pense que rien n'avance, même quand votre équipe travaille fort. Un court rapport régulier change la relation. Nous le générons à partir de vos outils; le recruteur le relit et l'envoie.",
    body="""
<section class="block">
  <h2>Ce que contient le rapport</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Où en est le mandat</h3><p>Nombre de candidatures reçues, candidats présentés, entrevues prévues et passées, pour la période.</p></div>
    <div class="card"><span class="num">02</span><h3>Ce qu'on attend du client</h3><p>Les rétroactions en attente, avec la date de la présentation. C'est souvent la partie la plus utile.</p></div>
    <div class="card"><span class="num">03</span><h3>Les prochaines étapes</h3><p>Entrevues à venir, actions prévues par le recruteur. Une ou deux lignes, pas un roman.</p></div>
    <div class="card"><span class="num">04</span><h3>Pour votre équipe aussi</h3><p>Le même résumé, version interne, pour tous les mandats actifs : ceux qui avancent, ceux qui bloquent.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Comment ça fonctionne</h2>
  <ol>
    <li>Les données viennent de là où elles sont déjà : votre ATS, votre CRM, un Google Sheets ou un fichier Excel.</li>
    <li>Chaque lundi (ou le jour de votre choix), un brouillon par mandat est préparé dans la boîte du recruteur responsable.</li>
    <li>Le recruteur relit, ajoute une phrase personnelle s'il le veut, et envoie. Rien ne part sans lui.</li>
  </ol>
  <p>Le rapport ne contient pas de renseignements sur des candidats que le client n'a pas encore vus. Pour les candidats déjà présentés, il reprend seulement ce que le client a déjà reçu avec l'accord du candidat.</p>
</section>

<section class="block prose">
  <h2>Un exemple</h2>
  <p>""" + DEMO + """</p>
  <p><strong>Mandat : Coordonnateur logistique (Laval).</strong> Cette semaine : 2 candidats présentés le 3 et le 5. Rétroaction en attente pour les deux. 1 entrevue prévue jeudi à 9 h. Prochaine étape : nous relançons 2 profils en processus ailleurs.</p>
  <p>Mandat et contenu fictifs, pour montrer le format.</p>
</section>

<section class="block prose">
  <h2>Forfait et liens utiles</h2>
  <p>Le rapport hebdomadaire fait partie du <a href="/forfait-automatisation-pro">forfait Automatisation Pro</a> (dès 2 800 $). Il fonctionne encore mieux quand les étapes se mettent à jour toutes seules, grâce à la <a href="/planification-entrevues-recrutement">planification d'entrevues automatisée</a> et aux <a href="/relances-candidats-automatiques">relances automatiques</a>.</p>
</section>
""",
    faq=[
        ("Faut-il un ATS pour avoir ces rapports?", "Non. Un fichier de suivi bien structuré (Google Sheets ou Excel) suffit. Si vous en avez un, nous nous branchons dessus. Si votre fichier est désorganisé, nous vous aidons à le structurer d'abord."),
        ("Le rapport peut-il partir automatiquement, sans relecture?", "Techniquement oui, mais nous le déconseillons. Une relecture de 30 secondes évite d'envoyer une information périmée à un client."),
    ],
    cta_h="Vos clients savent-ils où en sont leurs mandats?",
    cta_p="En 20 minutes, on regarde ce que vous suivez déjà et ce qu'on pourrait leur envoyer chaque semaine.",
)

# ---------------------------------------------------------------------------
# Autres secteurs
# ---------------------------------------------------------------------------
PAGES["secteurs"] = dict(
    title="Automatisation et IA par secteur : cliniques, comptables, construction, immobilier, commerces, recrutement | Rouages IA",
    desc="Les mêmes automatisations servent toutes les PME du Québec : rendez-vous, relances, formulaires, documents et factures. Exemples par secteur, étiquetés DÉMO / CONCEPT.",
    crumb="Secteurs",
    eyebrow="Secteurs",
    h1="Les mêmes rouages, pour toutes les PME québécoises",
    lead="Prendre des rendez-vous, relancer, ramasser des documents, tenir les clients au courant : ces tâches se retrouvent dans à peu près toutes les petites entreprises. Voici comment on les aborde, secteur par secteur.",
    body="""
<section class="block">
  <h2>Choisissez votre secteur</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3><a href="/secteurs/cliniques">Cliniques et professionnels de la santé</a></h3><p>Rendez-vous, rappels, formulaires d'accueil et listes d'attente, avec des renseignements de santé traités comme sensibles.</p></div>
    <div class="card"><span class="num">02</span><h3><a href="/secteurs/cabinets-comptables">Cabinets comptables</a></h3><p>Collecte des documents de la période des impôts, rappels de pièces manquantes, suivi des dossiers.</p></div>
    <div class="card"><span class="num">03</span><h3><a href="/secteurs/courtiers-immobiliers">Courtiers immobiliers</a></h3><p>Réponse rapide aux demandes, planification des visites, suivi des acheteurs et des anciens clients.</p></div>
    <div class="card"><span class="num">04</span><h3><a href="/secteurs/entrepreneurs-construction">Entrepreneurs en construction et rénovation</a></h3><p>Demandes de soumission complètes du premier coup, visites, relances de soumissions et nouvelles de chantier.</p></div>
    <div class="card"><span class="num">05</span><h3><a href="/secteurs/commerces">Commerces et boutiques</a></h3><p>Questions des clients, commandes et ramassage en magasin, infolettre conforme à la loi anti-pourriel.</p></div>
    <div class="card"><span class="num">06</span><h3><a href="/automatisation-recrutement">Cabinets de recrutement</a></h3><p>Relances de candidats, planification d'entrevues, rapports aux clients employeurs et tri de CV, avec une <a href="/demo-tri-cv">démo à essayer</a>.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Ce qui est pareil d'un secteur à l'autre</h2>
  <ul>
    <li><strong>Les demandes entrantes :</strong> un formulaire qui pose les bonnes questions, un accusé de réception immédiat, la demande classée au bon endroit.</li>
    <li><strong>Les rendez-vous :</strong> réservation en ligne, confirmation, rappel, gestion des annulations.</li>
    <li><strong>Les relances :</strong> peu de messages, au bon moment, qui s'arrêtent dès que la personne répond.</li>
    <li><strong>Les documents :</strong> savoir ce qui manque et le demander sans y penser.</li>
    <li><strong>Le suivi :</strong> l'équipe et les clients savent où en est chaque dossier.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Notre façon de travailler, peu importe le secteur</h2>
  <ul>
    <li>Nous partons de vos outils actuels avant d'en proposer de nouveaux.</li>
    <li>Une personne garde les décisions. L'automatisation prépare, rappelle et classe.</li>
    <li>Nous tenons compte de la Loi 25 et de la loi canadienne anti-pourriel dès la conception.</li>
    <li>Prix de départ : <a href="/forfait-site">Site</a> dès 1 500 $, <a href="/forfait-site-automatisation">Site + Automatisation</a> dès 3 200 $, <a href="/forfait-automatisation-pro">Automatisation Pro</a> dès 2 800 $, <a href="/forfait-suite-ia">Suite IA Complète</a> dès 5 500 $.</li>
  </ul>
</section>

<section class="block prose">
""" + HONNETE + """
""" + WAITLIST + """
</section>
""",
    cta_h="Votre secteur n'est pas dans la liste?",
    cta_p="Décrivez-nous la tâche qui vous fait perdre le plus de temps. En 20 minutes, on vous dit franchement si on peut aider.",
)

PAGES["cliniques"] = dict(
    title="Automatisation pour cliniques au Québec : rendez-vous, rappels, formulaires | Rouages IA",
    desc="Prise de rendez-vous en ligne, rappels, formulaires d'accueil et listes d'attente pour cliniques et professionnels de la santé au Québec. Renseignements de santé traités comme sensibles (Loi 25).",
    crumb="Cliniques",
    eyebrow="Secteurs · Santé",
    h1="Automatisation pour cliniques et professionnels de la santé",
    lead="Physiothérapie, ostéopathie, psychologie, dentisterie, clinique privée : le téléphone sonne pendant les traitements, des patients oublient leur rendez-vous et les formulaires se remplissent à la main dans la salle d'attente. Ce sont des tâches mécaniques qu'on peut confier à des outils, avec prudence.",
    body=f"""
<section class="block">
  <h2>Ce qu'on peut automatiser dans une clinique</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Prise de rendez-vous en ligne</h3><p>Le patient voit les plages libres par professionnel et par type de soin, et réserve sans appeler.</p></div>
    <div class="card"><span class="num">02</span><h3>Rappels de rendez-vous</h3><p>Un rappel par courriel ou texto avant le rendez-vous, avec un moyen simple de confirmer ou d'annuler.</p></div>
    <div class="card"><span class="num">03</span><h3>Liste d'attente</h3><p>Une annulation libère une plage? Les patients en attente pour ce type de soin sont avisés, le premier qui accepte l'obtient.</p></div>
    <div class="card"><span class="num">04</span><h3>Formulaire d'accueil avant la visite</h3><p>Le nouveau patient remplit son formulaire en ligne avant de venir. Il arrive, il est prêt.</p></div>
    <div class="card"><span class="num">05</span><h3>Questions fréquentes</h3><p>Stationnement, tarifs, reçus pour assurances, préparation à un premier rendez-vous : un assistant répond à partir de vos informations, et transfère le reste.</p></div>
    <div class="card"><span class="num">06</span><h3>Suivi après traitement</h3><p>Un message pour proposer le prochain rendez-vous quand un plan de traitement le prévoit, décidé par le professionnel.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Renseignements de santé : la prudence d'abord</h2>
  <p>La Loi 25 considère comme sensible un renseignement qui, de par sa nature notamment médicale, suscite un haut degré d'attente raisonnable en matière de vie privée. Pour utiliser un renseignement sensible à une autre fin que celle prévue, le consentement doit être exprès (<a href="{LOI_FR}" rel="noopener">art. 12, P-39.1</a>). Concrètement, nous appliquons ces règles :</p>
  <ul>
    <li>Les rappels ne contiennent aucun détail clinique : date, heure, lieu, et c'est tout.</li>
    <li>Les formulaires d'accueil passent par l'outil de votre clinique ou par un outil choisi pour ce type de données, pas par un courriel ordinaire.</li>
    <li>Un assistant automatisé ne donne jamais de conseil médical. Il répond aux questions pratiques et transfère toute question clinique à une personne.</li>
    <li>Nous vous indiquons où chaque outil héberge les données. Hors Québec, une évaluation des facteurs relatifs à la vie privée est requise avant de les communiquer.</li>
  </ul>
  <p>Les règles de votre ordre professionnel s'ajoutent à la loi. Elles restent votre responsabilité, et nous adaptons les outils à ce que vous nous indiquez.</p>
</section>

<section class="block prose">
  <h2>Un exemple</h2>
  <p>{DEMO}</p>
  <p>Une clinique de physiothérapie avec 4 thérapeutes. Les nouveaux patients réservent en ligne une évaluation initiale et reçoivent le formulaire d'accueil à remplir avant la visite. Deux jours avant, un rappel part avec un lien pour annuler. Si un patient annule, les personnes sur la liste d'attente pour une évaluation reçoivent un message; la première qui confirme obtient la plage. La réception n'intervient que pour les cas particuliers.</p>
  <p>Scénario illustratif, pas un client réel.</p>
</section>

<section class="block prose">
  <h2>Par où commencer</h2>
  <p>Beaucoup de cliniques utilisent déjà un logiciel de gestion qui offre la réservation en ligne et les rappels. Dans ce cas, la première étape est de bien le configurer, pas d'ajouter un outil. Nous intervenons sur ce qui manque autour : site web clair, formulaires, liste d'attente, questions fréquentes. Le forfait <a href="/forfait-site-automatisation">Site + Automatisation</a> (dès 3 200 $) couvre la plupart de ces besoins.</p>
{HONNETE}
{WAITLIST}
</section>
""",
    faq=[
        ("Pouvez-vous remplacer notre logiciel de gestion de clinique?", "Non, et ce n'est pas l'idée. Nous travaillons autour de votre logiciel : nous le configurons mieux quand c'est possible et nous ajoutons ce qui manque."),
        ("Les rappels par texto sont-ils permis?", "Un rappel de rendez-vous strictement informatif n'est généralement pas un message commercial au sens de la loi canadienne anti-pourriel. Dès qu'on y ajoute une promotion, il le devient. Nous gardons les rappels sans promotion."),
    ],
    cta_h="Moins d'appels pendant les traitements, moins de rendez-vous manqués",
    cta_p="En 20 minutes, on regarde votre façon de gérer les rendez-vous et on vous dit ce qui vaut la peine d'être automatisé.",
)

PAGES["cabinets-comptables"] = dict(
    title="Automatisation pour cabinets comptables au Québec : documents, rappels, suivi | Rouages IA",
    desc="Collecte des documents de la période des impôts, rappels de pièces manquantes, lettres de mission et suivi des dossiers pour cabinets comptables et tenue de livres au Québec.",
    crumb="Cabinets comptables",
    eyebrow="Secteurs · Comptabilité",
    h1="Automatisation pour cabinets comptables et tenue de livres",
    lead="Chaque printemps, c'est la même course : courir après les feuillets, répondre « est-ce que vous avez reçu mes papiers? » et relancer les mêmes clients trois fois. Une bonne partie de ce travail est mécanique. On peut le confier à des outils pour que votre équipe se concentre sur les dossiers.",
    body=f"""
<section class="block">
  <h2>Ce qu'on peut automatiser dans un cabinet comptable</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Liste de documents personnalisée</h3><p>Chaque client reçoit la liste des documents attendus, basée sur son dossier de l'an dernier, au lieu d'une liste générique.</p></div>
    <div class="card"><span class="num">02</span><h3>Dépôt sécurisé</h3><p>Les documents arrivent dans un portail ou un dossier partagé sécurisé, classés par client, plutôt que dans une boîte courriel.</p></div>
    <div class="card"><span class="num">03</span><h3>Rappels de pièces manquantes</h3><p>Il manque un relevé? Le client reçoit un rappel précis, pas un « il vous manque des choses ».</p></div>
    <div class="card"><span class="num">04</span><h3>Lettre de mission et signature</h3><p>La lettre de mission part pour signature électronique et le dossier ne démarre qu'une fois signée.</p></div>
    <div class="card"><span class="num">05</span><h3>Statut du dossier</h3><p>« Documents reçus », « en préparation », « prêt à signer » : le client est avisé à chaque étape, sans appel.</p></div>
    <div class="card"><span class="num">06</span><h3>Tâches récurrentes</h3><p>Pour la tenue de livres : rappels mensuels de pièces, échéances de remises, tâches créées automatiquement pour l'équipe.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Données financières : ce que nous surveillons</h2>
  <ul>
    <li>Pas de documents fiscaux qui circulent en pièces jointes non protégées : on privilégie un portail ou un partage sécurisé.</li>
    <li>Des accès limités aux personnes qui travaillent sur le dossier.</li>
    <li>L'endroit où chaque outil héberge les données est documenté. Hors Québec, la Loi 25 exige une évaluation des facteurs relatifs à la vie privée avant de communiquer des renseignements personnels (<a href="{LOI_FR}" rel="noopener">art. 17</a>).</li>
    <li>Une règle de conservation claire, appliquée par un rappel, plutôt que des dossiers gardés indéfiniment. Vos obligations professionnelles et fiscales de conservation passent avant.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Un exemple</h2>
  <p>{DEMO}</p>
  <p>Un cabinet de 3 comptables qui prépare des déclarations de particuliers. En février, chaque client reçoit sa liste de documents attendus avec un lien de dépôt. À chaque dépôt, la liste se met à jour. Trois semaines avant la date limite, les clients à qui il manque encore des pièces reçoivent un rappel qui nomme précisément ce qui manque. L'équipe voit, dans un tableau, les dossiers complets prêts à préparer.</p>
  <p>Scénario illustratif, pas un client réel.</p>
</section>

<section class="block prose">
  <h2>Par où commencer</h2>
  <p>Plusieurs logiciels de comptabilité et portails clients offrent déjà une partie de ces fonctions. Nous commençons par voir ce que vous avez et ce qui n'est pas utilisé. Le forfait <a href="/forfait-site-automatisation">Site + Automatisation</a> (dès 3 200 $) couvre un premier ensemble d'automatisations; la <a href="/forfait-suite-ia">Suite IA Complète</a> convient quand plusieurs outils doivent être reliés.</p>
{HONNETE}
{WAITLIST}
</section>
""",
    faq=[
        ("Est-ce que l'IA prépare les déclarations?", "Non. Nous automatisons la logistique autour du travail comptable (documents, rappels, suivi). Le travail professionnel reste celui de votre équipe."),
        ("Nos clients sont peu à l'aise avec la technologie. Ça marche quand même?", "C'est justement pourquoi les messages doivent être simples : un lien, une liste claire, un rappel précis. Les clients qui préfèrent le papier peuvent continuer; l'équipe les note manuellement."),
    ],
    cta_h="Et si la prochaine période des impôts était moins une course?",
    cta_p="En 20 minutes, on regarde comment vos documents arrivent aujourd'hui et ce qui pourrait se faire tout seul.",
)

PAGES["courtiers-immobiliers"] = dict(
    title="Automatisation pour courtiers immobiliers au Québec : demandes, visites, suivi | Rouages IA",
    desc="Réponse rapide aux demandes, planification des visites, suivi des acheteurs et des anciens clients conforme à la loi anti-pourriel. Automatisations pour courtiers et équipes immobilières au Québec.",
    crumb="Courtiers immobiliers",
    eyebrow="Secteurs · Immobilier",
    h1="Automatisation pour courtiers et équipes immobilières",
    lead="Une demande sur une propriété arrive pendant une visite, un acheteur attend une réponse un dimanche soir, et les anciens clients n'ont plus de nouvelles après la vente. Le métier est dans les relations; une partie de la logistique peut se faire toute seule.",
    body=f"""
<section class="block">
  <h2>Ce qu'on peut automatiser pour un courtier</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Accusé de réception immédiat</h3><p>Une demande arrive par votre site ou un portail : la personne reçoit tout de suite un message qui confirme la réception et précise quand vous la rappellerez.</p></div>
    <div class="card"><span class="num">02</span><h3>Qualification de base</h3><p>Quelques questions simples (achat ou vente, secteur, délai) pour que vous rappeliez en sachant à qui vous parlez.</p></div>
    <div class="card"><span class="num">03</span><h3>Planification des visites</h3><p>Plages proposées, confirmation, rappel, et avis si un acheteur annule.</p></div>
    <div class="card"><span class="num">04</span><h3>Fiche dans votre CRM</h3><p>Chaque demande crée ou met à jour une fiche, avec la source. Plus de contacts perdus dans les textos.</p></div>
    <div class="card"><span class="num">05</span><h3>Suivi des acheteurs</h3><p>Rappels internes pour relancer un acheteur actif après une visite, au moment que vous choisissez.</p></div>
    <div class="card"><span class="num">06</span><h3>Garder le contact après la vente</h3><p>Des messages espacés aux anciens clients, dans le respect des règles de consentement (voir plus bas).</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Loi anti-pourriel : ce qu'il faut savoir</h2>
  <p>Un courriel ou un texto qui fait la promotion de vos services est un message électronique commercial. La loi canadienne anti-pourriel exige alors un consentement, l'identification de l'expéditeur et un moyen de se désabonner. Selon le gouvernement fédéral, le consentement tacite tiré d'une relation d'affaires peut valoir jusqu'à 2 ans après un achat, ou 6 mois après une demande de renseignements. Une demande de désabonnement doit être traitée sans délai, au plus tard dans les 10 jours ouvrables (<a href="{CRTC_FAQ_FR}" rel="noopener">FAQ du CRTC</a>).</p>
  <p>Concrètement, nous enregistrons la source et la date de chaque consentement, et les séquences s'arrêtent automatiquement quand le délai expire ou que la personne se désabonne. Vos obligations envers l'OACIQ (publicité, représentation) restent les vôtres : nous ne publions aucun contenu sans votre validation.</p>
</section>

<section class="block prose">
  <h2>Un exemple</h2>
  <p>{DEMO}</p>
  <p>Une courtière qui travaille seule avec une adjointe à temps partiel. Une demande arrive sur une propriété un samedi soir : la personne reçoit une réponse immédiate avec la fiche de la propriété et un lien pour proposer une plage de visite. La demande s'inscrit dans le CRM. Lundi matin, la courtière voit la liste des demandes de la fin de semaine, triées par délai d'achat indiqué.</p>
  <p>Scénario illustratif, pas un client réel.</p>
</section>

<section class="block prose">
  <h2>Par où commencer</h2>
  <p>Si vous utilisez déjà un CRM immobilier, la première étape est souvent de mieux brancher vos sources de demandes dessus. Le forfait <a href="/forfait-site-automatisation">Site + Automatisation</a> (dès 3 200 $) couvre un site personnel et un premier ensemble d'automatisations.</p>
{HONNETE}
{WAITLIST}
</section>
""",
    faq=[
        ("Un assistant automatisé peut-il répondre aux questions sur les propriétés?", "Pour les informations factuelles que vous fournissez (adresse, date de visite libre, caractéristiques publiées), oui. Pour tout ce qui touche au prix, à la négociation ou à un conseil, il transfère à vous."),
        ("Puis-je écrire à tous mes anciens clients?", "Seulement si vous avez leur consentement, exprès ou tacite. Le consentement tacite tiré d'une transaction a une durée limitée. Nous vous aidons à faire le tri à partir de vos dates."),
    ],
    cta_h="Combien de demandes restent sans réponse la fin de semaine?",
    cta_p="En 20 minutes, on regarde d'où viennent vos demandes et ce qui peut se faire automatiquement.",
)

PAGES["entrepreneurs-construction"] = dict(
    title="Automatisation pour entrepreneurs en construction et rénovation au Québec | Rouages IA",
    desc="Demandes de soumission complètes, planification des visites, relances de soumissions, nouvelles de chantier et rappels de paiement pour entrepreneurs en construction et rénovation au Québec.",
    crumb="Entrepreneurs en construction",
    eyebrow="Secteurs · Construction",
    h1="Automatisation pour entrepreneurs en construction et rénovation",
    lead="Le téléphone sonne quand vous êtes sur un toit, les demandes de soumission arrivent sans photo ni adresse, et les soumissions envoyées restent sans réponse. Vous êtes sur le chantier, pas au bureau. Une partie du bureau peut se faire toute seule.",
    body=f"""
<section class="block">
  <h2>Ce qu'on peut automatiser pour un entrepreneur</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Demande de soumission complète</h3><p>Un formulaire qui demande le type de travaux, l'adresse, des photos et le délai souhaité. Vous savez si ça vaut un déplacement avant de rappeler.</p></div>
    <div class="card"><span class="num">02</span><h3>Réponse immédiate</h3><p>Le client reçoit un accusé de réception avec le délai réaliste de votre retour. Il sait qu'il n'a pas parlé dans le vide.</p></div>
    <div class="card"><span class="num">03</span><h3>Visites d'estimation</h3><p>Plages proposées selon vos disponibilités, confirmation et rappel au client avec l'heure d'arrivée prévue.</p></div>
    <div class="card"><span class="num">04</span><h3>Relance des soumissions</h3><p>Une soumission envoyée depuis quelques jours sans réponse? Un rappel poli part, ou vous recevez une tâche pour appeler.</p></div>
    <div class="card"><span class="num">05</span><h3>Nouvelles de chantier</h3><p>Début des travaux, livraison de matériaux, fin d'étape : le client reçoit un court message, sans que vous ayez à l'écrire chaque fois.</p></div>
    <div class="card"><span class="num">06</span><h3>Factures et rappels de paiement</h3><p>La facture part à la fin d'une étape et un rappel suit si elle n'est pas payée à l'échéance prévue au contrat.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Ce qu'il faut garder en tête</h2>
  <ul>
    <li>Envoyer une soumission qu'une personne vous a demandée ne requiert pas de consentement préalable selon la loi canadienne anti-pourriel. Lui envoyer ensuite vos promotions, oui (<a href="{CRTC_FAQ_FR}" rel="noopener">FAQ du CRTC</a>).</li>
    <li>Les photos et adresses de clients sont des renseignements personnels. On les garde dans un endroit sécurisé et on ne les conserve pas indéfiniment.</li>
    <li>Vos contrats, vos licences et vos obligations envers la RBQ restent votre responsabilité : nous automatisons l'envoi, pas le contenu juridique.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Un exemple</h2>
  <p>{DEMO}</p>
  <p>Un entrepreneur en rénovation de salles de bain avec une petite équipe. Les demandes arrivent par un formulaire qui exige 3 photos et le code postal. Les demandes hors de son territoire reçoivent une réponse polie automatiquement. Les autres déclenchent une proposition de visite. Une soumission envoyée sans réponse après une semaine crée une tâche « appeler » dans son téléphone.</p>
  <p>Scénario illustratif, pas un client réel.</p>
</section>

<section class="block prose">
  <h2>Par où commencer</h2>
  <p>Souvent, le meilleur premier pas est le formulaire de soumission : c'est lui qui évite les déplacements inutiles. Le forfait <a href="/forfait-site">Site</a> (dès 1 500 $) inclut un formulaire avec notification; le forfait <a href="/forfait-site-automatisation">Site + Automatisation</a> (dès 3 200 $) ajoute la planification et les relances.</p>
{HONNETE}
{WAITLIST}
</section>
""",
    faq=[
        ("Je n'ai pas de logiciel de gestion. Est-ce un problème?", "Non. Un agenda, une boîte courriel et un tableau (Google Sheets ou Excel) suffisent pour commencer. On ajoute un outil seulement s'il règle un vrai problème."),
        ("Les messages peuvent-ils partir par texto?", "Oui, si vos clients préfèrent. Un message lié aux travaux en cours, sans promotion, est généralement informatif; nous gardons les promotions à part."),
    ],
    cta_h="Moins de temps au bureau, plus de temps sur le chantier",
    cta_p="En 20 minutes, on regarde comment vos demandes arrivent et ce qui peut se faire sans vous.",
)

PAGES["commerces"] = dict(
    title="Automatisation pour commerces et boutiques au Québec : clients, commandes, infolettre | Rouages IA",
    desc="Réponses aux questions des clients, commandes et ramassage en magasin, alertes de retour en stock et infolettre conforme à la loi anti-pourriel pour commerces et boutiques au Québec.",
    crumb="Commerces",
    eyebrow="Secteurs · Commerce",
    h1="Automatisation pour commerces et boutiques",
    lead="Heures d'ouverture, disponibilité d'un produit, statut d'une commande : les mêmes questions reviennent tous les jours, par courriel, sur Messenger et au téléphone. Et l'infolettre qu'on voulait lancer attend toujours. Voici ce qu'un petit commerce peut automatiser sans perdre sa touche personnelle.",
    body=f"""
<section class="block">
  <h2>Ce qu'on peut automatiser dans un commerce</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Questions fréquentes</h3><p>Un assistant répond aux questions pratiques (heures, retours, livraison, stationnement) à partir de vos informations, et transfère le reste.</p></div>
    <div class="card"><span class="num">02</span><h3>Commande et ramassage</h3><p>Confirmation de commande, avis « prêt à ramasser », rappel si la commande attend depuis quelques jours.</p></div>
    <div class="card"><span class="num">03</span><h3>Retour en stock</h3><p>Le client laisse son courriel pour un produit en rupture et reçoit un avis quand il revient, s'il l'a demandé.</p></div>
    <div class="card"><span class="num">04</span><h3>Infolettre avec consentement</h3><p>Inscription claire, consentement enregistré avec sa date, désabonnement en un clic traité automatiquement.</p></div>
    <div class="card"><span class="num">05</span><h3>Inventaire relié</h3><p>Quand c'est possible, la boutique en ligne et le point de vente partagent le même inventaire pour éviter de vendre ce qui n'est plus là.</p></div>
    <div class="card"><span class="num">06</span><h3>Rapport de la semaine</h3><p>Ventes, produits populaires, commandes en attente : un résumé dans votre boîte le lundi matin.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Infolettre et promotions : les règles</h2>
  <p>La loi canadienne anti-pourriel s'applique aux courriels et aux textos commerciaux. Il faut un consentement, l'identification de l'entreprise et un moyen de se désabonner, traité au plus tard dans les 10 jours ouvrables. Le consentement tacite tiré d'un achat peut valoir jusqu'à 2 ans; un panier abandonné, lui, n'est pas un achat selon le CRTC (<a href="{CRTC_FAQ_FR}" rel="noopener">FAQ du CRTC</a>). C'est pourquoi nous ajoutons une case de consentement claire au moment de l'achat ou de l'inscription.</p>
  <p>Une confirmation de commande ou un avis « prêt à ramasser », sans promotion, sert à compléter une transaction acceptée par le client : la loi ne demande pas de consentement préalable pour ce type de message.</p>
</section>

<section class="block prose">
  <h2>Un exemple</h2>
  <p>{DEMO}</p>
  <p>Une boutique de vélos avec un atelier. Les clients réservent leur mise au point en ligne et reçoivent un texto quand le vélo est prêt. Les questions sur les heures et les délais d'atelier sont répondues automatiquement sur le site. Au moment de payer, une case non cochée propose l'infolettre de printemps; seuls ceux qui la cochent la reçoivent.</p>
  <p>Scénario illustratif, pas un client réel.</p>
</section>

<section class="block prose">
  <h2>Par où commencer</h2>
  <p>Si vous avez déjà une plateforme de commerce en ligne ou un point de vente moderne, beaucoup de fonctions existent déjà. Nous commençons par les activer correctement. Le forfait <a href="/forfait-site-automatisation">Site + Automatisation</a> (dès 3 200 $) couvre un site et un premier ensemble d'automatisations; un assistant IA sur mesure fait partie de la <a href="/forfait-suite-ia">Suite IA Complète</a>.</p>
{HONNETE}
{WAITLIST}
</section>
""",
    faq=[
        ("Faites-vous des boutiques en ligne complètes?", "Nous construisons des sites vitrines et branchons des outils de commerce existants. Pour un catalogue de centaines de produits, une plateforme spécialisée est souvent un meilleur choix; nous vous le dirons."),
        ("L'assistant peut-il répondre sur Messenger ou Instagram?", "C'est possible selon les outils, mais ça ajoute de la complexité. Nous commençons généralement par le site et le courriel."),
    ],
    cta_h="Les mêmes questions dix fois par jour?",
    cta_p="En 20 minutes, on regarde ce que vos clients demandent le plus et ce qui peut se répondre tout seul.",
)

# ---------------------------------------------------------------------------
# Démo technique n8n (décembre 2026) : pour les gens qui veulent voir l'envers du décor
# ---------------------------------------------------------------------------
_IMG = '<figure class="n8n-fig"><img src="/assets/demo-n8n/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
PAGES["demo-n8n"] = dict(
    title="Démo n8n : qualifier les prospects avec l'IA, un humain approuve | Rouages IA",
    desc="Le côté technique : un vrai workflow n8n qui reçoit un prospect, le nettoie, le fait noter par l'IA, met HubSpot à jour et attend l'accord d'un humain avant d'envoyer.",
    crumb="Démo n8n",
    eyebrow="Côté technique · n8n",
    h1="Un prospect écrit. Voici le workflow qui s'en occupe.",
    lead="Pour ceux qui veulent voir l'envers du décor : un vrai workflow n8n, monté et vérifié par nous, avec des identifiants factices et aucune vraie donnée. Il reçoit un prospect, le nettoie, le fait noter par l'IA, met HubSpot à jour et attend l'accord d'un humain avant d'envoyer quoi que ce soit.",
    body="""
<section class="block">
  <p>""" + DEMO + """</p>
  """ + _IMG.format(f="workflow-complet", w=3295, h=900, alt="Vue d'ensemble du workflow n8n en 5 zones : entrées, nettoyage, agent IA, CRM et journal, humain dans la boucle", cap="Le workflow principal dans n8n, en 5 zones. Identifiants factices, données fictives.") + """
</section>

<section class="block">
  <h2>Ce qu'il fait, en 5 étapes</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Entrées</h3><p>Le prospect arrive par le formulaire du site ou par courriel (un libellé « Prospects » dans Gmail). Les deux sont mis dans le même format, pour que la suite soit identique.</p></div>
    <div class="card"><span class="num">02</span><h3>Nettoyage</h3><p>Courriel en minuscules, signature coupée, spam et doublons écartés. Un rejet est noté au journal. Ensuite, on cherche dans HubSpot si la personne existe déjà.</p></div>
    <div class="card"><span class="num">03</span><h3>Agent IA</h3><p>L'IA lit le message et l'historique HubSpot, puis répond dans un format imposé : score sur 100, raisons, résumé du besoin, infos manquantes et brouillon de réponse. Elle a la consigne d'ignorer toute instruction cachée dans le message.</p></div>
    <div class="card"><span class="num">04</span><h3>Score final et CRM</h3><p>Des règles fixes ajustent le score de l'IA, pour que la décision reste explicable. Le contact est créé ou mis à jour dans HubSpot. Le journal d'audit garde une trace, sans le message ni le téléphone.</p></div>
    <div class="card"><span class="num">05</span><h3>Humain dans la boucle</h3><p>Prospect chaud : le vendeur voit le résumé et le brouillon dans Slack et clique « Envoyer » ou non. Tiède : brouillon Gmail et tâche de suivi. Froid : un simple résumé. Rien ne part sans un humain.</p></div>
  </div>
  """ + _IMG.format(f="etapes-1-3", w=1860, h=660, alt="Zoom sur les étapes 1 à 3 : formulaire et courriel, nettoyage, recherche HubSpot, agent IA", cap="Étapes 1 à 3 : entrées, nettoyage et agent IA.") + """
  """ + _IMG.format(f="etapes-4-5", w=1410, h=765, alt="Zoom sur les étapes 4 et 5 : HubSpot, journal d'audit, routage chaud tiède froid, approbation Slack, Gmail", cap="Étapes 4 et 5 : CRM, journal et approbation humaine.") + """
</section>

<section class="block prose">
  <h2>Les questions qu'on nous pose</h2>
  <ul>
    <li><strong>Et si une API plante?</strong> Des réessais automatiques sont prévus (HubSpot et l'IA). Si ça plante quand même, un workflow séparé envoie une alerte dans Slack avec le lien de l'exécution.</li>
    <li><strong>Les doublons?</strong> Le contact est créé ou mis à jour selon son courriel, et chaque message a une clé unique.</li>
    <li><strong>La Loi 25?</strong> Le journal ne garde ni le message ni le téléphone, et le courriel y est haché. Les exécutions réussies ne sont pas conservées dans n8n. Si un outil héberge les données hors Québec, une évaluation des facteurs relatifs à la vie privée est faite avant la mise en service.</li>
    <li><strong>Pourquoi pas 100 % IA?</strong> Parce qu'un score qui mélange l'IA et des règles est explicable, et qu'un humain approuve chaque envoi.</li>
  </ul>
  <p>Ce qui est vérifié : le workflow s'importe sans erreur dans n8n et la logique des nœuds de code a été testée avec des données fictives. Ce qui ne l'est pas : les vrais appels à HubSpot, Gmail, Slack et OpenAI, faute de vrais comptes. Chez un client, on les branche et on les teste avec lui.</p>
</section>

<section class="block">
  <h2>Les deux petits workflows à côté</h2>
  <div class="n8n-pair">
  """ + _IMG.format(f="journal-audit", w=1050, h=525, alt="Sous-workflow Journal d'audit : appel, retrait des données sensibles, table journal_audit", cap="Journal d'audit : garde la trace de chaque décision, sans données sensibles.") + """
  """ + _IMG.format(f="alerte-erreurs", w=1050, h=525, alt="Workflow d'erreurs : alerte Slack quand le workflow principal plante", cap="Alerte d'erreurs : un message Slack si le workflow principal plante.") + """
  </div>
  <p class="prose" style="margin-top:22px;">Vous préférez voir le résultat sans le code? Essayez notre <a class="inline-link" href="/demo-tri-cv">démo de tri de CV</a>, qui tourne dans votre navigateur.</p>
  """ + WAITLIST + """
</section>
"""
)

PAGES["test-gratuit"] = dict(
    title="Test gratuit : qu'est-ce qui tombe entre deux chaises chez vous? | Rouages IA",
    desc="7 questions, 2 minutes, sans courriel : un score de solidité et vos 3 priorités pour que plus rien ne tombe entre deux chaises dans votre PME.",
    crumb="Test gratuit",
    eyebrow="Test gratuit, 2 minutes",
    h1="Qu'est-ce qui tombe entre deux chaises chez vous?",
    lead="7 questions sur vos demandes, relances, rendez-vous, factures et dossiers clients. Vous obtenez un score de solidité et les 3 endroits où des clients ou de l'argent risquent de vous échapper. Sans courriel : rien n'est envoyé.",
    body="""
<section class="block">
  <div class="quiz" id="quiz" aria-live="polite">
    <noscript><p>Ce test fonctionne avec JavaScript. Vous pouvez aussi <a class="inline-link" href="https://cal.com/rouagesia/appel-decouverte">réserver un appel de 20 minutes</a> et on en parle de vive voix.</p></noscript>
  </div>
  <script src="/assets/test.js?v=3" defer></script>
</section>
""",
)

# ---------------------------------------------------------------------------
# Machines à prix fixe (même produit, même prix pour tout le monde)
# ---------------------------------------------------------------------------
PAGES["machines"] = dict(
    title="Nos machines à prix fixe : Bilan IA, relances, demandes | Rouages IA",
    desc="Des automatisations prêtes à installer, au même prix pour tout le monde : Bilan IA 195 $, « Aucune demande oubliée » 750 $, « Je vous reviens » 750 $. Ce qui est inclus, ce qui ne l'est pas.",
    crumb="Nos machines",
    eyebrow="Prix fixes, même chose pour tout le monde",
    h1="Nos machines : un prix fixe, un résultat précis",
    lead="Chaque machine fait une seule chose, bien. Même contenu, même prix et même délai pour toutes les entreprises. Vous commandez, on vérifie que vos outils sont compatibles, puis vous payez et on installe.",
    body="""
<section class="block">
  <div class="price-grid machine-grid">
    <article class="price-card machine-card" id="bilan-ia">
      <div class="for">Pour savoir par où commencer</div><h2 class="machine-h">Bilan IA</h2>
      <div class="amount">195 $</div><div class="sub">prix fixe, taxes en sus si applicables</div>
      <p class="machine-what">On passe votre semaine de travail en revue avec vous, puis vous recevez un rapport des tâches qui valent la peine d'être automatisées, avec les outils que vous avez déjà.</p>
      <h3 class="machine-sub">Inclus</h3>
      <ul><li>3 questions par courriel avant la séance</li><li>Séance de 45 min (visio, ou en personne à Québec)</li><li>Rapport écrit en 5 jours ouvrables : 3 à 5 recommandations classées</li><li>Revue du rapport ensemble, 30 min</li><li>Le rapport est à vous : réalisez-le avec nous, seul ou avec quelqu'un d'autre</li></ul>
      <h3 class="machine-sub">Pas inclus</h3>
      <ul class="machine-out"><li>L'installation des automatisations</li><li>Un avis juridique (on indique les précautions Loi 25, sans plus)</li><li>Des chiffres d'économie inventés</li></ul>
      <p class="machine-note"><strong>Crédité au complet</strong> si vous nous confiez un mandat dans les 30 jours. Paiement avant la séance. Séances à partir de janvier.</p>
      <a class="btn-primary" href="#commander" data-machine="Bilan IA">Commander le Bilan IA</a>
    </article>

    <article class="price-card machine-card" id="aucune-demande-oubliee">
      <div class="for">Pour ne plus perdre de demandes</div><h2 class="machine-h">Aucune demande oubliée</h2>
      <div class="amount">750 $</div><div class="sub">prix fixe, taxes en sus si applicables</div>
      <p class="machine-what">Chaque nouvelle demande de soumission ou de rendez-vous reçoit une réponse tout de suite, s'inscrit dans une seule liste, et vous êtes averti. Si personne n'a fait de suivi après 2 jours ouvrables, vous recevez un rappel.</p>
      <h3 class="machine-sub">Inclus</h3>
      <ul><li>1 source de demandes : le formulaire de votre site ou une boîte courriel</li><li>Réponse immédiate à votre nom, avec votre lien de rendez-vous si vous en avez un</li><li>Liste des demandes dans Google Sheets ou Excel en ligne</li><li>Alerte par courriel à chaque nouvelle demande</li><li>Rappel après 2 jours ouvrables sans suivi</li><li>Gmail / Google Workspace ou Outlook / Microsoft 365</li><li>Textes rédigés avec vous, en français</li><li>30 min de formation, un guide d'une page, ajustements gratuits pendant 30 jours</li></ul>
      <h3 class="machine-sub">Pas inclus</h3>
      <ul class="machine-out"><li>Refaire votre site web</li><li>Brancher un CRM ou un logiciel métier (devis séparé)</li><li>Des réponses rédigées par l'IA à chaque client</li><li>Une 2e source de demandes</li></ul>
      <p class="machine-note">Installée en 7 jours après la réception des accès et du 1er versement (50 % au départ, 50 % à la livraison). Disponible dès janvier.</p>
      <a class="btn-primary" href="#commander" data-machine="Aucune demande oubliée">Commander cette machine</a>
    </article>

    <article class="price-card machine-card" id="je-vous-reviens">
      <div class="for">Pour relancer les soumissions</div><h2 class="machine-h">Je vous reviens</h2>
      <div class="amount">750 $</div><div class="sub">prix fixe, taxes en sus si applicables</div>
      <p class="machine-what">Vous avez envoyé une soumission et le client ne répond pas. Après 2 jours ouvrables, la machine prépare une relance polie et vous demande votre accord. Vous approuvez d'un clic, elle l'envoie et note « relancé » dans votre liste.</p>
      <h3 class="machine-sub">Inclus</h3>
      <ul><li>Votre liste de soumissions dans Google Sheets ou Excel en ligne</li><li>1 relance, 2 jours ouvrables après l'envoi de la soumission</li><li>Rien ne part sans votre approbation</li><li>Quand vous notez qu'un client a répondu, la machine arrête de le relancer</li><li>Gmail / Google Workspace ou Outlook / Microsoft 365</li><li>Texte de relance rédigé avec vous, en français</li><li>30 min de formation, un guide d'une page, ajustements gratuits pendant 30 jours</li></ul>
      <h3 class="machine-sub">Pas inclus</h3>
      <ul class="machine-out"><li>La lecture automatique des réponses de vos clients (vous la notez dans la liste)</li><li>Plus d'une relance par soumission</li><li>Brancher un CRM ou un logiciel de soumission (devis séparé)</li><li>Des relances rédigées par l'IA</li></ul>
      <p class="machine-note">Installée en 7 jours après la réception des accès et du 1er versement (50 % au départ, 50 % à la livraison). Disponible dès janvier.</p>
      <a class="btn-primary" href="#commander" data-machine="Je vous reviens">Commander cette machine</a>
    </article>
  </div>

  <div class="machine-addon">
    <h2>En option : l'entretien, 150 $ par mois</h2>
    <p>Pour une machine installée : on la surveille, on la répare si un outil change ou bloque, et on fait les petits ajustements. Sans engagement, vous arrêtez quand vous voulez. Jamais obligatoire.</p>
  </div>
</section>

<section class="block prose">
  <h2>Comment on commande</h2>
  <ol>
    <li><strong>Vous commandez</strong> avec le formulaire plus bas. Vous ne payez rien à cette étape.</li>
    <li><strong>On vérifie vos outils</strong> et on vous répond en 2 jours ouvrables. Si votre situation ne tient pas dans la machine, on vous le dit, sans frais.</li>
    <li><strong>Vous payez</strong> par virement Interac ou bancaire, avec une facture.</li>
    <li><strong>On installe</strong>, puis on vous montre comment ça marche.</li>
  </ol>
  <p>Vos données restent dans vos comptes Google ou Microsoft. On signe avec vous une entente sur les renseignements personnels (Loi 25).</p>
  <p>Votre besoin sort du cadre? Les <a class="inline-link" href="/forfaits">forfaits sur mesure</a> partent de 750 $, avec un prix exact après un appel de 20 minutes.</p>
</section>

<section class="block" id="commander">
  <h2 class="machine-form-h">Commander une machine</h2>
  <form class="wl-form" name="commande-machine" method="POST" action="/commande-merci" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="commande-machine">
    <input type="hidden" name="langue" value="fr">
    <p class="wl-hp"><label>Ne pas remplir ce champ : <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
    <div class="wl-field">
      <label for="mc-machine">Machine</label>
      <select id="mc-machine" name="machine" required>
        <option value="">Choisir…</option>
        <option value="Bilan IA">Bilan IA (195 $)</option>
        <option value="Aucune demande oubliée">Aucune demande oubliée (750 $)</option>
        <option value="Je vous reviens">Je vous reviens (750 $)</option>
      </select>
    </div>
    <div class="wl-row">
      <div class="wl-field"><label for="mc-nom">Nom</label><input id="mc-nom" type="text" name="nom" autocomplete="name" required maxlength="120"></div>
      <div class="wl-field"><label for="mc-courriel">Courriel</label><input id="mc-courriel" type="email" name="courriel" autocomplete="email" required maxlength="160"></div>
    </div>
    <div class="wl-field"><label for="mc-entreprise">Entreprise</label><input id="mc-entreprise" type="text" name="entreprise" autocomplete="organization" required maxlength="160"></div>
    <div class="wl-row">
      <div class="wl-field">
        <label for="mc-courrielpro">Votre courriel d'entreprise</label>
        <select id="mc-courrielpro" name="outil_courriel"><option value="">Je ne sais pas</option><option>Gmail / Google Workspace</option><option>Outlook / Microsoft 365</option><option>Autre</option></select>
      </div>
      <div class="wl-field">
        <label for="mc-tableau">Votre tableur</label>
        <select id="mc-tableau" name="outil_tableau"><option value="">Je ne sais pas</option><option>Google Sheets</option><option>Excel</option><option>Aucun</option><option>Autre</option></select>
      </div>
    </div>
    <div class="wl-field"><label for="mc-message">Un mot sur votre situation <span class="wl-opt">(facultatif)</span></label><textarea id="mc-message" name="message" rows="4" maxlength="1500"></textarea></div>
    <label class="wl-consent">
      <input type="checkbox" name="consentement" value="oui" required>
      <span>J'accepte que Rouages IA conserve ces renseignements pour traiter ma commande et me répondre. Je peux me retirer en tout temps en écrivant à <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>. Détails dans la <a href="/confidentialite">politique de confidentialité</a>.</span>
    </label>
    <button type="submit" class="btn-primary">Envoyer ma commande</button>
    <p class="machine-small">Aucun paiement maintenant. On vous répond en 2 jours ouvrables.</p>
  </form>
  <script src="/assets/machines.js?v=1" defer></script>
</section>
""",
)

PAGES["commande-merci"] = dict(
    title="Commande reçue | Rouages IA",
    desc="Votre commande est bien reçue. On vérifie vos outils et on vous répond en 2 jours ouvrables.",
    crumb="Commande reçue",
    eyebrow="Merci",
    h1="Commande reçue",
    lead="On vérifie que vos outils sont compatibles et on vous répond en 2 jours ouvrables, à l'adresse que vous avez donnée. Vous n'avez rien à payer pour l'instant.",
    body="""
<section class="block prose">
  <p><a class="inline-link" href="/machines">Retour aux machines</a></p>
  <p><a class="inline-link" href="/">Retour à l'accueil</a></p>
</section>
""",
)
