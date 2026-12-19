"""Articles ajoutés en décembre 2026 (pour PME en général, pas seulement le recrutement).

Mêmes règles que blog.py : aucun chiffre, client ou témoignage inventé; sources officielles;
avis « pas un avis juridique » sur les articles juridiques.
"""

LOI_FR = "https://www.legisquebec.gouv.qc.ca/fr/document/lc/P-39.1"
LOI_EN = "https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1"
CRTC_FAQ_FR = "https://crtc.gc.ca/fra/com500/faq500.htm"
CRTC_FAQ_EN = "https://crtc.gc.ca/eng/com500/faq500.htm"
LCAP_FR = "https://ised-isde.canada.ca/site/loi-canadienne-anti-pourriel/fr"
LCAP_EN = "https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en"

LEGAL_LCAP_FR = ("Cet article vulgarise la Loi canadienne anti-pourriel et les explications du CRTC et du gouvernement fédéral. "
                 "Ce n'est pas un avis juridique : pour votre situation précise, consultez un avocat.")
LEGAL_LCAP_EN = ("This article explains Canada's anti-spam legislation and the guidance of the CRTC and the federal government in plain language. "
                 "It is not legal advice: for your specific situation, consult a lawyer.")

POSTS_PLUS = []

POSTS_PLUS.append(dict(
    key="post-site-loi25",
    date="2026-12-12",
    fr=dict(
        slug="loi-25-site-web-pme",
        title="Loi 25 et votre site web : ce que toute PME québécoise doit y afficher | Rouages IA",
        desc="Responsable de la protection des renseignements personnels, politique de confidentialité, formulaires, témoins et outils hébergés hors Québec : la liste de ce que la Loi 25 demande sur le site d'une PME.",
        h1="Loi 25 et votre site web : ce que toute PME québécoise doit y afficher",
        lead="Un formulaire de contact, Google Analytics, un outil de réservation : dès que votre site recueille des renseignements personnels, la Loi 25 s'applique. Voici ce qui doit s'y trouver, article par article, sans jargon.",
        card="Responsable, politique de confidentialité, formulaires, témoins, hébergement hors Québec : la liste de ce que la loi demande sur votre site.",
        sources=[("Loi sur la protection des renseignements personnels dans le secteur privé (RLRQ, c. P-39.1)", LOI_FR)],
        body=f"""
<section class="block prose">
  <p>Bien des PME pensent que la Loi 25 vise surtout les grandes entreprises. Pourtant, la <a href="{LOI_FR}" rel="noopener">Loi sur la protection des renseignements personnels dans le secteur privé</a>, modernisée par la Loi 25, s'applique à toute personne qui exploite une entreprise au Québec, peu importe sa taille. Et votre site web est souvent le premier endroit où vous recueillez des renseignements personnels. Voici ce qu'il devrait contenir.</p>

  <h2>1. Le nom (ou le titre) du responsable, et comment le joindre</h2>
  <p>Dans une entreprise, la personne qui exerce la plus haute autorité est d'office responsable de la protection des renseignements personnels. Elle peut déléguer cette fonction par écrit (art. 3.1). Le titre et les coordonnées de ce responsable doivent être publiés sur le site de l'entreprise (art. 3.1 et 3.2). Pour une PME, c'est souvent le propriétaire, avec une adresse courriel dédiée.</p>

  <h2>2. Vos politiques et pratiques, en termes simples</h2>
  <p>Toute entreprise doit établir des politiques et des pratiques de gouvernance des renseignements personnels, approuvées par le responsable. Des informations détaillées à leur sujet doivent être publiées sur le site, en termes simples et clairs (art. 3.2). On y explique, par exemple, qui a accès aux renseignements, combien de temps on les garde et comment on les détruit.</p>

  <h2>3. Une politique de confidentialité si vous recueillez par un moyen technologique</h2>
  <p>Un formulaire en ligne, un outil de réservation ou un témoin d'analyse, c'est une collecte par un moyen technologique. Dans ce cas, la loi demande de publier sur votre site une politique de confidentialité rédigée en termes simples et clairs (art. 8.2).</p>

  <h2>4. Informer au moment de la collecte</h2>
  <p>Quand vous recueillez des renseignements, vous devez informer la personne des fins de la collecte, des moyens utilisés, de ses droits d'accès et de rectification, et de son droit de retirer son consentement (art. 8). Sur un formulaire, une ou deux phrases sous le bouton « Envoyer », avec un lien vers la politique, font l'affaire.</p>
  <p>Profitez-en pour faire le ménage : un formulaire de contact a rarement besoin d'une adresse postale ou d'une date de naissance. Demandez seulement ce qui est nécessaire.</p>

  <h2>5. Témoins et outils de suivi</h2>
  <p>Si vous utilisez une technologie qui permet d'identifier, de localiser ou de profiler une personne, vous devez d'abord l'en informer, ainsi que des moyens offerts pour activer ces fonctions (art. 8.1). En pratique, c'est la raison des bandeaux de consentement : les outils d'analyse comme Google Analytics ne devraient se charger qu'après l'accord du visiteur.</p>

  <h2>6. Vos outils hébergés hors du Québec</h2>
  <p>Votre formulaire envoie les réponses dans un outil américain? Votre outil de réservation héberge ses données en Ontario? Avant de communiquer des renseignements personnels à l'extérieur du Québec, la loi exige une évaluation des facteurs relatifs à la vie privée (art. 17). Ce n'est pas une raison de tout changer, mais il faut l'avoir faite et documentée.</p>

  <h2>7. Un registre des incidents, même vide</h2>
  <p>Ça ne s'affiche pas sur le site, mais ça va avec : toute entreprise doit tenir un registre des incidents de confidentialité (art. 3.8). Si un incident présente un risque de préjudice sérieux, il faut aviser la Commission d'accès à l'information et les personnes concernées (art. 3.5). Un simple document tenu à jour suffit pour commencer.</p>

  <h2>La liste courte</h2>
  <ul>
    <li>Titre et coordonnées du responsable de la protection des renseignements personnels, sur le site.</li>
    <li>Une page qui explique vos politiques et pratiques, en termes simples.</li>
    <li>Une politique de confidentialité, si vous avez un formulaire, un outil de réservation ou de l'analytique.</li>
    <li>Un court texte d'information sous chaque formulaire.</li>
    <li>Un bandeau de consentement avant de charger les outils de suivi.</li>
    <li>Une évaluation pour chaque outil qui héberge des données hors Québec.</li>
    <li>Un registre des incidents.</li>
  </ul>

  <h2>Où l'automatisation aide</h2>
  <p>La plupart de ces points se règlent une fois, au moment de bâtir ou de refaire le site. D'autres demandent de la constance : noter la date d'un consentement, rappeler qu'un dossier doit être détruit, alimenter le registre quand quelque chose arrive. C'est là qu'une petite automatisation évite les oublis. C'est d'ailleurs ce que nous avons fait sur notre propre site : les outils d'analyse ne se chargent qu'après votre accord.</p>
  <p>Vous êtes un cabinet de recrutement? Lisez aussi <a href="/blog/loi-25-cv-candidats">Loi 25 et CV</a>. Pour les autres secteurs, voyez nos pages <a href="/secteurs/">Autres secteurs</a>.</p>
</section>
"""),
    en=dict(
        slug="law-25-small-business-website",
        title="Law 25 and your website: what every Quebec small business must display | Rouages IA",
        desc="Person in charge of personal information, privacy policy, forms, cookies and tools hosted outside Quebec: the list of what Law 25 requires on a small business website.",
        h1="Law 25 and your website: what every Quebec small business must display",
        lead="A contact form, Google Analytics, a booking tool: as soon as your website collects personal information, Law 25 applies. Here is what needs to be there, section by section, without the jargon.",
        card="Person in charge, privacy policy, forms, cookies, hosting outside Quebec: the list of what the law requires on your website.",
        sources=[("Act respecting the protection of personal information in the private sector (CQLR, c. P-39.1)", LOI_EN)],
        body=f"""
<section class="block prose">
  <p>Many small businesses think Law 25 is mainly for large companies. Yet the <a href="{LOI_EN}" rel="noopener">Act respecting the protection of personal information in the private sector</a>, modernized by Law 25, applies to every person carrying on an enterprise in Quebec, whatever its size. And your website is often the first place you collect personal information. Here is what it should contain.</p>

  <h2>1. The name (or title) of the person in charge, and how to reach them</h2>
  <p>In a business, the person with the highest authority is by default in charge of protecting personal information. They can delegate this role in writing (s. 3.1). The title and contact details of this person must be published on the business's website (ss. 3.1 and 3.2). For a small business, that's often the owner, with a dedicated email address.</p>

  <h2>2. Your policies and practices, in plain language</h2>
  <p>Every business must establish governance policies and practices for personal information, approved by the person in charge. Detailed information about them must be published on the website, in clear and simple terms (s. 3.2). For example: who has access to information, how long it is kept and how it is destroyed.</p>

  <h2>3. A privacy policy if you collect by technological means</h2>
  <p>An online form, a booking tool or an analytics cookie is collection by technological means. In that case, the Act requires you to publish a privacy policy written in clear and simple terms on your website (s. 8.2).</p>

  <h2>4. Inform at the time of collection</h2>
  <p>When you collect information, you must inform the person of the purposes of the collection, the means used, their rights of access and rectification, and their right to withdraw consent (s. 8). On a form, one or two sentences under the "Send" button, with a link to the policy, will do.</p>
  <p>Take the opportunity to clean up: a contact form rarely needs a mailing address or a date of birth. Ask only for what is necessary.</p>

  <h2>5. Cookies and tracking tools</h2>
  <p>If you use technology that can identify, locate or profile a person, you must first inform them of it and of the means available to activate those functions (s. 8.1). In practice, that's why consent banners exist: analytics tools like Google Analytics should only load after the visitor agrees.</p>

  <h2>6. Tools hosted outside Quebec</h2>
  <p>Your form sends answers to an American tool? Your booking tool hosts data in Ontario? Before communicating personal information outside Quebec, the Act requires a privacy impact assessment (s. 17). That's not a reason to change everything, but it must be done and documented.</p>

  <h2>7. An incident register, even an empty one</h2>
  <p>It doesn't appear on the website, but it goes with it: every business must keep a register of confidentiality incidents (s. 3.8). If an incident presents a risk of serious injury, you must notify the Commission d'accès à l'information and the people concerned (s. 3.5). A simple, up-to-date document is enough to start.</p>

  <h2>The short list</h2>
  <ul>
    <li>Title and contact details of the person in charge of personal information, on the website.</li>
    <li>A page explaining your policies and practices, in plain language.</li>
    <li>A privacy policy, if you have a form, a booking tool or analytics.</li>
    <li>A short notice under each form.</li>
    <li>A consent banner before tracking tools load.</li>
    <li>An assessment for each tool that hosts data outside Quebec.</li>
    <li>An incident register.</li>
  </ul>

  <h2>Where automation helps</h2>
  <p>Most of these points are settled once, when building or redoing the website. Others require consistency: recording a consent date, remembering that a file must be destroyed, updating the register when something happens. That's where a small automation prevents oversights. It's also what we did on our own site: analytics tools only load after you agree.</p>
  <p>Are you a recruitment agency? Also read <a href="/en/blog/law-25-candidate-resumes">Law 25 and resumes</a>. For other industries, see our <a href="/en/industries/">Other industries</a> pages.</p>
</section>
"""),
))

POSTS_PLUS.append(dict(
    key="post-lcap",
    date="2026-12-12",
    fr=dict(
        slug="loi-anti-pourriel-relances-rappels",
        title="Relances, rappels et infolettres : ce que la loi anti-pourriel permet d'automatiser | Rouages IA",
        desc="Message commercial ou non, consentement exprès ou tacite, 2 ans et 6 mois, désabonnement en 10 jours ouvrables, textos : la Loi canadienne anti-pourriel expliquée pour les PME qui automatisent leurs messages.",
        h1="Relances, rappels et infolettres : ce que la loi anti-pourriel permet d'automatiser",
        lead="Automatiser des courriels et des textos fait gagner beaucoup de temps. Mais un message automatique reste un message : s'il est commercial, la Loi canadienne anti-pourriel (LCAP) s'applique. Voici comment faire la différence et rester du bon côté.",
        card="Message commercial ou non, consentement, désabonnement, textos : ce qu'il faut savoir avant d'automatiser vos messages.",
        legal=LEGAL_LCAP_FR,
        sources=[("CRTC : Foire aux questions au sujet de la Loi canadienne anti-pourriel", CRTC_FAQ_FR),
                 ("Gouvernement du Canada : La Loi canadienne anti-pourriel", LCAP_FR)],
        body=f"""
<section class="block prose">
  <p>Un rappel de rendez-vous, une relance après une soumission, une infolettre mensuelle : ce sont trois messages très différents aux yeux de la <a href="{LCAP_FR}" rel="noopener">Loi canadienne anti-pourriel</a>. Avant d'automatiser quoi que ce soit, il faut savoir dans quelle catégorie tombe chaque message.</p>

  <h2>1. La question de départ : le message est-il commercial?</h2>
  <p>La loi vise les messages électroniques commerciaux. Selon le <a href="{CRTC_FAQ_FR}" rel="noopener">CRTC</a>, un message est commercial si l'un de ses buts est d'encourager la participation à une activité commerciale. Ajouter votre logo ou vos coordonnées ne rend pas un message commercial à lui seul. Ajouter une promotion, oui.</p>
  <p>Conséquence pratique : un rappel de rendez-vous strictement informatif et le même rappel avec « -15 % sur votre prochain achat » ne sont pas traités de la même façon.</p>

  <h2>2. Courriels et textos : même règle</h2>
  <p>La loi s'applique aux messages envoyés à une adresse électronique, ce qui comprend les textos. Un texto commercial demande donc un consentement, l'identification de l'expéditeur et un moyen de se désabonner (par exemple, répondre « ARRÊT »).</p>

  <h2>3. Les messages qui n'exigent pas de consentement préalable</h2>
  <p>La loi prévoit des exceptions à l'exigence de consentement pour des messages qui servent seulement, par exemple, à :</p>
  <ul>
    <li>fournir une soumission ou une estimation que la personne a demandée;</li>
    <li>faciliter, compléter ou confirmer une transaction commerciale que la personne a déjà acceptée;</li>
    <li>donner des renseignements de garantie, de rappel ou de sécurité sur un produit ou un service utilisé;</li>
    <li>donner un avis factuel sur un abonnement, un compte ou une relation en cours.</li>
  </ul>
  <p>Une confirmation de commande, un avis « prêt à ramasser » ou l'envoi d'une soumission demandée entrent généralement ici, tant qu'ils ne contiennent pas de promotion.</p>

  <h2>4. Consentement exprès ou tacite</h2>
  <p>Pour les messages commerciaux, il faut un consentement. Le consentement <strong>exprès</strong> est donné clairement (une case cochée par la personne, un « oui » verbal) et ne s'éteint pas avec le temps, tant que la personne ne le retire pas. Le consentement <strong>tacite</strong> découle notamment d'une relation d'affaires existante. Selon le gouvernement fédéral, il est limité dans le temps : jusqu'à 2 ans après un achat, ou 6 mois après une demande de renseignements.</p>
  <p>Attention au commerce en ligne : selon le CRTC, un panier abandonné n'est pas un achat. Il ne donne pas les 2 ans de consentement tacite.</p>
  <p>Dans tous les cas, gardez une trace : qui a consenti, quand, comment. C'est à vous de pouvoir le prouver.</p>

  <h2>5. Ce que chaque message commercial doit contenir</h2>
  <ul>
    <li>Le nom de votre entreprise (et de la personne pour qui vous envoyez, si c'est différent).</li>
    <li>Des coordonnées valides pour vous joindre.</li>
    <li>Un moyen simple de se désabonner. La demande doit être traitée sans délai, au plus tard dans les 10 jours ouvrables, et le lien doit rester valide au moins 60 jours après l'envoi.</li>
  </ul>

  <h2>Comment automatiser sans se mettre en faute</h2>
  <ul>
    <li><strong>Séparez les flux :</strong> les messages informatifs (rappels, confirmations) d'un côté, les messages promotionnels de l'autre. Ne glissez pas de promo dans un rappel.</li>
    <li><strong>Enregistrez le consentement :</strong> source et date, dans votre CRM ou votre fichier clients.</li>
    <li><strong>Laissez l'outil compter :</strong> un consentement tacite qui expire peut retirer automatiquement la personne de la liste promotionnelle.</li>
    <li><strong>Désabonnement automatique :</strong> le clic de désabonnement doit mettre à jour la liste tout de suite, pas attendre qu'une personne s'en occupe.</li>
  </ul>
  <p>C'est le genre de mécanique que nous intégrons dès le départ, que ce soit pour un <a href="/secteurs/commerces">commerce</a>, un <a href="/secteurs/courtiers-immobiliers">courtier immobilier</a> ou un <a href="/relances-candidats-automatiques">cabinet de recrutement</a>.</p>
</section>
"""),
    en=dict(
        slug="anti-spam-law-follow-ups-reminders",
        title="Follow-ups, reminders and newsletters: what Canada's anti-spam law lets you automate | Rouages IA",
        desc="Commercial or not, express or implied consent, 2 years and 6 months, unsubscribe within 10 business days, texts: Canada's anti-spam legislation explained for small businesses automating their messages.",
        h1="Follow-ups, reminders and newsletters: what Canada's anti-spam law lets you automate",
        lead="Automating emails and texts saves a lot of time. But an automatic message is still a message: if it's commercial, Canada's anti-spam legislation (CASL) applies. Here's how to tell the difference and stay on the right side.",
        card="Commercial or not, consent, unsubscribe, texts: what to know before automating your messages.",
        legal=LEGAL_LCAP_EN,
        sources=[("CRTC: Frequently Asked Questions about Canada's Anti-Spam Legislation", CRTC_FAQ_EN),
                 ("Government of Canada: Canada's anti-spam legislation", LCAP_EN)],
        body=f"""
<section class="block prose">
  <p>An appointment reminder, a follow-up after a quote, a monthly newsletter: these are three very different messages in the eyes of <a href="{LCAP_EN}" rel="noopener">Canada's anti-spam legislation</a>. Before automating anything, you need to know which category each message falls into.</p>

  <h2>1. The starting question: is the message commercial?</h2>
  <p>The law covers commercial electronic messages. According to the <a href="{CRTC_FAQ_EN}" rel="noopener">CRTC</a>, a message is commercial if one of its purposes is to encourage participation in a commercial activity. Adding your logo or contact details doesn't make a message commercial on its own. Adding a promotion does.</p>
  <p>In practice: a strictly informational appointment reminder and the same reminder with "15% off your next purchase" are not treated the same way.</p>

  <h2>2. Emails and texts: same rule</h2>
  <p>The law applies to messages sent to an electronic address, which includes text messages. A commercial text therefore requires consent, sender identification and a way to unsubscribe (for example, replying "STOP").</p>

  <h2>3. Messages that don't require prior consent</h2>
  <p>The law provides exceptions to the consent requirement for messages that solely serve, for example, to:</p>
  <ul>
    <li>provide a quote or estimate the person requested;</li>
    <li>facilitate, complete or confirm a commercial transaction the person already agreed to;</li>
    <li>provide warranty, recall or safety information about a product or service in use;</li>
    <li>provide factual notice about an ongoing subscription, account or relationship.</li>
  </ul>
  <p>An order confirmation, a "ready for pickup" notice or sending a requested quote generally fall here, as long as they contain no promotion.</p>

  <h2>4. Express or implied consent</h2>
  <p>Commercial messages require consent. <strong>Express</strong> consent is given clearly (a box the person checks, a verbal "yes") and doesn't expire as long as the person doesn't withdraw it. <strong>Implied</strong> consent arises notably from an existing business relationship. According to the federal government, it is time-limited: up to 2 years after a purchase, or 6 months after an inquiry.</p>
  <p>Watch out with e-commerce: according to the CRTC, an abandoned cart is not a purchase. It doesn't give you 2 years of implied consent.</p>
  <p>In every case, keep a record: who consented, when, how. It's up to you to prove it.</p>

  <h2>5. What every commercial message must contain</h2>
  <ul>
    <li>Your business name (and the person you're sending on behalf of, if different).</li>
    <li>Valid contact information.</li>
    <li>A simple way to unsubscribe. The request must be processed without delay, within 10 business days at the latest, and the link must remain valid for at least 60 days after sending.</li>
  </ul>

  <h2>How to automate without getting into trouble</h2>
  <ul>
    <li><strong>Separate the flows:</strong> informational messages (reminders, confirmations) on one side, promotional ones on the other. Don't slip a promo into a reminder.</li>
    <li><strong>Record consent:</strong> source and date, in your CRM or customer file.</li>
    <li><strong>Let the tool count:</strong> implied consent that expires can automatically remove the person from the promotional list.</li>
    <li><strong>Automatic unsubscribe:</strong> the unsubscribe click should update the list immediately, not wait for someone to handle it.</li>
  </ul>
  <p>That's the kind of mechanics we build in from the start, whether for a <a href="/en/industries/retail-shops">retail shop</a>, a <a href="/en/industries/real-estate-brokers">real estate broker</a> or a <a href="/en/automated-candidate-follow-ups">recruitment agency</a>.</p>
</section>
"""),
))

POSTS_PLUS.append(dict(
    key="post-quoi-automatiser",
    date="2026-12-12",
    fr=dict(
        slug="quoi-automatiser-en-premier-pme",
        title="Quoi automatiser en premier dans une PME : une méthode simple en 5 questions | Rouages IA",
        desc="Avant d'acheter un outil ou de parler d'IA : 5 questions pour choisir la première tâche à automatiser dans une petite entreprise, et les pièges à éviter.",
        h1="Quoi automatiser en premier dans une PME : une méthode simple en 5 questions",
        lead="Tout le monde parle d'automatisation et d'IA, mais par où commencer quand on a une petite équipe et peu de temps? Voici une grille simple que vous pouvez appliquer seul, avec un crayon.",
        card="Cinq questions pour choisir la première tâche à automatiser, et les pièges qui font échouer les projets.",
        body="""
<section class="block prose">
  <p>La plupart des projets d'automatisation qui échouent ne ratent pas à cause de la technologie. Ils ratent parce qu'on a commencé par la mauvaise tâche : trop grosse, trop floue, ou pas assez fréquente pour que ça vaille la peine. Avant de choisir un outil, prenez une semaine pour noter les tâches répétitives de votre équipe, puis passez chacune dans ces cinq questions.</p>

  <h2>1. Est-ce que ça revient souvent?</h2>
  <p>Une tâche qui revient chaque jour ou chaque semaine rapporte vite. Une tâche qui arrive deux fois par année, même pénible, ne justifie souvent pas le temps de mise en place. Notez la fréquence réelle, pas celle que vous avez l'impression qu'elle a.</p>

  <h2>2. Est-ce que les étapes sont toujours les mêmes?</h2>
  <p>Si vous pouvez écrire la tâche comme une recette (« quand X arrive, on fait Y, puis Z »), elle s'automatise bien. Si chaque cas demande du jugement, il vaut mieux automatiser seulement la préparation (rassembler l'information, créer la tâche) et laisser la décision à une personne.</p>

  <h2>3. Qu'est-ce que ça coûte quand on l'oublie?</h2>
  <p>Certaines tâches sont courtes, mais leur oubli coûte cher : un client qui n'a jamais reçu de réponse, une soumission jamais relancée, un rendez-vous manqué. Ce sont souvent les meilleures candidates, parce que l'automatisation ne sert pas seulement à gagner du temps, elle sert à ne plus échapper de balles.</p>

  <h2>4. Les données sont-elles déjà quelque part?</h2>
  <p>Une automatisation a besoin d'un point de départ : un formulaire, un calendrier, un tableau, un CRM. Si l'information est dans la tête de quelqu'un ou dans des notes éparpillées, la première étape est de la structurer. C'est moins excitant, mais c'est souvent là que se fait le plus gros gain.</p>

  <h2>5. Qu'est-ce qui arrive si l'automatisation se trompe?</h2>
  <p>Un rappel envoyé en double est un petit irritant. Un candidat rejeté par erreur, un message promotionnel envoyé sans consentement ou un renseignement personnel envoyé à la mauvaise personne, c'est autre chose. Plus l'erreur coûte cher, plus il faut une validation humaine et des tests. Commencez par des tâches où une erreur est facile à rattraper.</p>

  <h2>Les pièges les plus fréquents</h2>
  <ul>
    <li><strong>Acheter l'outil avant de connaître le besoin.</strong> Commencez par la tâche, l'outil vient après. Souvent, vous payez déjà pour un logiciel qui fait le travail, mal configuré.</li>
    <li><strong>Tout automatiser d'un coup.</strong> Une tâche à la fois, mesurée pendant quelques semaines avec vos propres données, puis la suivante.</li>
    <li><strong>Oublier les règles.</strong> Renseignements personnels (Loi 25) et messages commerciaux (loi anti-pourriel) s'appliquent aux messages automatiques comme aux autres. Voyez nos articles sur <a href="/blog/loi-25-site-web-pme">la Loi 25 et votre site</a> et sur <a href="/blog/loi-anti-pourriel-relances-rappels">la loi anti-pourriel</a>.</li>
    <li><strong>Mettre de l'IA partout.</strong> Beaucoup de gains viennent de règles simples (« si pas de réponse après 3 jours, relancer »). L'IA est utile pour lire, résumer ou classer du texte, pas pour remplacer une règle claire.</li>
  </ul>

  <h2>Un exercice pour cette semaine</h2>
  <p>Faites un tableau à cinq colonnes, une par question. Listez les dix tâches répétitives de votre équipe et donnez une note simple à chacune. Celle qui revient souvent, suit toujours les mêmes étapes, coûte cher quand on l'oublie, a déjà ses données quelque part et pardonne les erreurs : c'est votre première automatisation.</p>
  <p>Vous voulez un deuxième avis? C'est exactement ce qu'on fait pendant l'appel de 20 minutes. Selon votre secteur, voyez aussi nos pages pour les <a href="/automatisation-recrutement">cabinets de recrutement</a> et pour les <a href="/secteurs/">autres secteurs</a>.</p>
</section>
"""),
    en=dict(
        slug="what-to-automate-first-small-business",
        title="What to automate first in a small business: a simple 5-question method | Rouages IA",
        desc="Before buying a tool or talking about AI: 5 questions to choose the first task to automate in a small business, and the pitfalls to avoid.",
        h1="What to automate first in a small business: a simple 5-question method",
        lead="Everyone talks about automation and AI, but where do you start with a small team and little time? Here is a simple grid you can apply on your own, with a pencil.",
        card="Five questions to choose the first task to automate, and the pitfalls that make projects fail.",
        body="""
<section class="block prose">
  <p>Most automation projects that fail don't fail because of technology. They fail because they started with the wrong task: too big, too vague, or not frequent enough to be worth it. Before choosing a tool, spend a week listing your team's repetitive tasks, then run each one through these five questions.</p>

  <h2>1. Does it come up often?</h2>
  <p>A task that comes up every day or every week pays off quickly. A task that happens twice a year, however painful, often doesn't justify the setup time. Write down the real frequency, not the one it feels like.</p>

  <h2>2. Are the steps always the same?</h2>
  <p>If you can write the task as a recipe ("when X happens, we do Y, then Z"), it automates well. If each case requires judgment, it's better to automate only the preparation (gathering information, creating the task) and leave the decision to a person.</p>

  <h2>3. What does it cost when it's forgotten?</h2>
  <p>Some tasks are short, but forgetting them is costly: a client who never got an answer, a quote never followed up, a missed appointment. These are often the best candidates, because automation isn't only about saving time, it's about not dropping the ball anymore.</p>

  <h2>4. Is the data already somewhere?</h2>
  <p>An automation needs a starting point: a form, a calendar, a spreadsheet, a CRM. If the information lives in someone's head or in scattered notes, the first step is to structure it. Less exciting, but that's often where the biggest gain is.</p>

  <h2>5. What happens if the automation gets it wrong?</h2>
  <p>A reminder sent twice is a minor irritant. A candidate rejected by mistake, a promotional message sent without consent or personal information sent to the wrong person is another matter. The more costly the error, the more you need human validation and testing. Start with tasks where an error is easy to fix.</p>

  <h2>The most common pitfalls</h2>
  <ul>
    <li><strong>Buying the tool before knowing the need.</strong> Start with the task; the tool comes after. Often, you already pay for software that does the job, poorly configured.</li>
    <li><strong>Automating everything at once.</strong> One task at a time, measured for a few weeks with your own data, then the next.</li>
    <li><strong>Forgetting the rules.</strong> Personal information (Law 25) and commercial messages (anti-spam law) apply to automated messages like any others. See our articles on <a href="/en/blog/law-25-small-business-website">Law 25 and your website</a> and on <a href="/en/blog/anti-spam-law-follow-ups-reminders">anti-spam law</a>.</li>
    <li><strong>Putting AI everywhere.</strong> Many gains come from simple rules ("if no reply after 3 days, follow up"). AI is useful for reading, summarizing or classifying text, not for replacing a clear rule.</li>
  </ul>

  <h2>An exercise for this week</h2>
  <p>Make a five-column table, one per question. List your team's ten repetitive tasks and give each a simple score. The one that comes up often, always follows the same steps, is costly when forgotten, already has its data somewhere and forgives mistakes: that's your first automation.</p>
  <p>Want a second opinion? That's exactly what we do in the 20-minute call. Depending on your industry, also see our pages for <a href="/en/recruitment-automation">recruitment agencies</a> and for <a href="/en/industries/">other industries</a>.</p>
</section>
"""),
))

POSTS_PLUS.append(dict(
    key="post-ia-pme",
    date="2026-12-18",
    fr=dict(
        slug="integrer-ia-pme-quebec",
        title="Intégrer l'IA dans une PME au Québec : par où commencer | Rouages IA",
        desc="Ce que l'IA fait bien, ce qu'elle fait mal, quand une simple règle suffit, où garder un humain et ce que la Loi 25 demande : un guide clair pour les PME.",
        h1="Intégrer l'IA dans une PME au Québec : par où commencer",
        lead="L'IA peut faire gagner du temps à une petite équipe, à condition de lui confier les bonnes tâches. Voici ce qu'elle fait bien, ce qu'elle fait mal, où garder un humain et ce que la Loi 25 demande avant d'y envoyer des renseignements personnels.",
        card="Ce que l'IA fait bien, ce qu'elle fait mal, où garder un humain et ce que la Loi 25 demande.",
        sources=[("Loi sur la protection des renseignements personnels dans le secteur privé (RLRQ, c. P-39.1)", LOI_FR)],
        body=f"""
<section class="block prose">
  <p>« Il faudrait bien mettre de l'IA dans l'entreprise. » Beaucoup de propriétaires de PME se le disent, sans trop savoir par quoi commencer. La bonne nouvelle : pas besoin d'un grand projet. La plupart des gains viennent de petites tâches précises, bien choisies et bien encadrées.</p>

  <h2>1. Ce que l'IA fait bien</h2>
  <p>Les outils d'IA générative sont bons avec le texte. Dans une PME, ça donne par exemple :</p>
  <ul>
    <li><strong>Rédiger un premier jet</strong> : réponse à une demande de soumission, courriel de suivi, description de produit.</li>
    <li><strong>Résumer</strong> : un long courriel, des notes de réunion, un document reçu d'un client.</li>
    <li><strong>Classer</strong> : trier les demandes qui arrivent (soumission, plainte, question, facture) et les envoyer à la bonne personne.</li>
    <li><strong>Extraire</strong> : sortir un nom, une date, un montant ou une adresse d'un courriel ou d'un PDF pour les mettre dans un tableau.</li>
    <li><strong>Répondre aux questions fréquentes</strong>, à partir de vos propres textes (heures, services, politique de retour).</li>
  </ul>

  <h2>2. Ce qu'elle fait mal</h2>
  <ul>
    <li><strong>Elle peut inventer.</strong> Un modèle d'IA peut donner une réponse fausse avec beaucoup d'assurance. Il ne connaît pas vos prix ni vos délais si vous ne les lui donnez pas.</li>
    <li><strong>Les calculs exacts</strong> (taxes, paie, inventaire) se font mieux avec une formule ou votre logiciel comptable.</li>
    <li><strong>Les décisions sensibles</strong> (embaucher, refuser un client, accorder un crédit) ne devraient pas lui être laissées seules.</li>
  </ul>

  <h2>3. Souvent, une simple règle suffit</h2>
  <p>Avant de parler d'IA, demandez-vous si une règle fixe ferait le travail. « Quand un formulaire arrive, créer une fiche client et envoyer un accusé de réception » : aucune IA nécessaire. C'est plus simple, moins cher et plus prévisible. L'IA devient utile quand la tâche demande de comprendre un texte libre, par exemple lire un courriel et deviner ce que la personne veut. Notre <a href="/demo-tri-cv">démo de tri de CV</a> fonctionne d'ailleurs avec des règles, sans IA, et on le dit sur la page.</p>

  <h2>4. Gardez un humain dans la boucle</h2>
  <p>Le modèle le plus sûr pour commencer : l'IA prépare, un humain approuve. L'outil rédige la réponse, la met en brouillon, et quelqu'un de l'équipe la relit avant l'envoi. Vous gagnez le temps de rédaction sans perdre le contrôle. Une fois que les brouillons sont bons semaine après semaine, vous pouvez laisser partir seuls les messages les plus simples.</p>

  <h2>5. Ce que la Loi 25 demande</h2>
  <p>Dès que vous envoyez des renseignements personnels (noms, courriels, CV, dossiers clients) à un outil d'IA, la <a href="{LOI_FR}" rel="noopener">Loi sur la protection des renseignements personnels dans le secteur privé</a> s'applique. Trois points à retenir :</p>
  <ul>
    <li><strong>Nouveau système, évaluation.</strong> Un projet d'acquisition ou de développement d'un système qui traite des renseignements personnels demande une évaluation des facteurs relatifs à la vie privée (art. 3.3).</li>
    <li><strong>Hors Québec, évaluation aussi.</strong> Plusieurs outils d'IA sont hébergés ailleurs. Avant de communiquer des renseignements à l'extérieur du Québec, il faut faire cette évaluation (art. 17).</li>
    <li><strong>Décision automatisée, on informe.</strong> Si une décision est fondée exclusivement sur un traitement automatisé, vous devez en informer la personne au plus tard quand vous lui communiquez la décision (art. 12.1). Un humain qui révise vraiment la décision change la donne.</li>
  </ul>
  <p>Le plus simple : n'envoyer à l'outil que ce qui est nécessaire, et retirer les renseignements inutiles avant.</p>

  <h2>6. Un premier projet en 5 étapes</h2>
  <ol>
    <li><strong>Choisir une seule tâche</strong>, fréquente et répétitive. Notre article <a href="/blog/quoi-automatiser-en-premier-pme">Quoi automatiser en premier</a> donne une grille pour ça.</li>
    <li><strong>Écrire comment vous la faites aujourd'hui</strong>, étape par étape, avec quelques vrais exemples.</li>
    <li><strong>Tester sans rien envoyer</strong> : l'outil prépare, vous comparez avec ce que vous auriez fait.</li>
    <li><strong>Mettre en service avec approbation</strong> : brouillons relus par un humain.</li>
    <li><strong>Revoir après quelques semaines</strong> : ce qui marche, ce qui accroche, ce qu'on peut laisser aller seul.</li>
  </ol>

  <h2>Où on peut aider</h2>
  <p>C'est exactement le genre de petit projet par lequel nous commençons avec une PME : une tâche, bien encadrée, avec un humain qui garde le dernier mot. Voyez notre page <a href="/automatisation-pme">Automatisation IA pour PME au Québec</a>, nos <a href="/forfaits">forfaits</a>, ou les exemples par <a href="/secteurs/">secteur</a>.</p>
</section>
"""),
    en=dict(
        slug="ai-small-business-quebec",
        title="Bringing AI into a Quebec small business: where to start | Rouages IA",
        desc="What AI does well, what it does badly, when a simple rule is enough, where to keep a human and what Law 25 requires: a clear guide for small businesses.",
        h1="Bringing AI into a Quebec small business: where to start",
        lead="AI can save a small team time, as long as you give it the right tasks. Here is what it does well, what it does badly, where to keep a human, and what Law 25 requires before you send it personal information.",
        card="What AI does well, what it does badly, where to keep a human and what Law 25 requires.",
        sources=[("Act respecting the protection of personal information in the private sector (CQLR, c. P-39.1)", LOI_EN)],
        body=f"""
<section class="block prose">
  <p>"We should really be using AI." Many small business owners say it without quite knowing where to start. The good news: you don't need a big project. Most of the gains come from small, specific tasks, well chosen and well supervised.</p>

  <h2>1. What AI does well</h2>
  <p>Generative AI tools are good with text. In a small business, that means for example:</p>
  <ul>
    <li><strong>Writing a first draft</strong>: a reply to a quote request, a follow-up email, a product description.</li>
    <li><strong>Summarizing</strong>: a long email, meeting notes, a document received from a client.</li>
    <li><strong>Sorting</strong>: classifying incoming requests (quote, complaint, question, invoice) and routing them to the right person.</li>
    <li><strong>Extracting</strong>: pulling a name, date, amount or address out of an email or PDF into a spreadsheet.</li>
    <li><strong>Answering frequent questions</strong>, based on your own texts (hours, services, return policy).</li>
  </ul>

  <h2>2. What it does badly</h2>
  <ul>
    <li><strong>It can make things up.</strong> An AI model can give a wrong answer with great confidence. It doesn't know your prices or timelines unless you give them to it.</li>
    <li><strong>Exact calculations</strong> (taxes, payroll, inventory) are better done with a formula or your accounting software.</li>
    <li><strong>Sensitive decisions</strong> (hiring, turning down a client, granting credit) shouldn't be left to it alone.</li>
  </ul>

  <h2>3. Often, a simple rule is enough</h2>
  <p>Before talking about AI, ask whether a fixed rule would do the job. "When a form comes in, create a client record and send an acknowledgment": no AI needed. It's simpler, cheaper and more predictable. AI becomes useful when the task requires understanding free text, for example reading an email and figuring out what the person wants. Our <a href="/en/demo-resume-screening">resume screening demo</a> actually runs on rules, without AI, and the page says so.</p>

  <h2>4. Keep a human in the loop</h2>
  <p>The safest model to start with: AI prepares, a human approves. The tool writes the reply, saves it as a draft, and someone on the team reviews it before it goes out. You save the writing time without losing control. Once the drafts are good week after week, you can let the simplest messages go out on their own.</p>

  <h2>5. What Law 25 requires</h2>
  <p>As soon as you send personal information (names, emails, resumes, client files) to an AI tool, the <a href="{LOI_EN}" rel="noopener">Act respecting the protection of personal information in the private sector</a> applies. Three points to remember:</p>
  <ul>
    <li><strong>New system, assessment.</strong> A project to acquire or develop a system that processes personal information requires a privacy impact assessment (s. 3.3).</li>
    <li><strong>Outside Quebec, assessment too.</strong> Many AI tools are hosted elsewhere. Before communicating information outside Quebec, that assessment must be done (s. 17).</li>
    <li><strong>Automated decision, inform.</strong> If a decision is based exclusively on automated processing, you must inform the person no later than when you inform them of the decision (s. 12.1). A human who genuinely reviews the decision changes the picture.</li>
  </ul>
  <p>The simplest approach: send the tool only what is necessary, and remove unneeded information first.</p>

  <h2>6. A first project in 5 steps</h2>
  <ol>
    <li><strong>Pick a single task</strong>, frequent and repetitive. Our article <a href="/en/blog/what-to-automate-first-small-business">What to automate first</a> gives a grid for that.</li>
    <li><strong>Write down how you do it today</strong>, step by step, with a few real examples.</li>
    <li><strong>Test without sending anything</strong>: the tool prepares, you compare with what you would have done.</li>
    <li><strong>Go live with approval</strong>: drafts reviewed by a human.</li>
    <li><strong>Review after a few weeks</strong>: what works, what sticks, what can run on its own.</li>
  </ol>

  <h2>Where we can help</h2>
  <p>This is exactly the kind of small project we start with in a small business: one task, well supervised, with a human who has the final say. See our <a href="/en/business-automation">AI Automation for Quebec Small Businesses</a> page, our <a href="/en/pricing">pricing</a>, or examples by <a href="/en/industries/">industry</a>.</p>
</section>
"""),
))
