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
