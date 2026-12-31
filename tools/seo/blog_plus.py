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
    updated="2026-12-28",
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

  <h2>Le test à faire vous-même</h2>
  <p>Avoir un bandeau ne veut pas dire qu'il bloque quelque chose. Pour le vérifier, sur un ordinateur, avec Chrome :</p>
  <ol>
    <li>Ouvrez une fenêtre de navigation privée, puis les outils de développement (touche F12, ou Cmd + Option + I sur Mac), onglet Réseau.</li>
    <li>Chargez votre site sans toucher au bandeau. Dans le filtre, tapez « google-analytics », puis « facebook ».</li>
    <li>Si des lignes apparaissent, un outil de suivi part avant l'accord du visiteur.</li>
    <li>Refusez, changez de page et regardez encore : il ne devrait toujours rien y avoir.</li>
  </ol>
  <p>Ce test ne couvre que ces deux outils. Si vous en utilisez d'autres, cherchez aussi leur nom.</p>

  <h2>Votre site est sur WordPress?</h2>
  <p>Les mêmes règles s'appliquent, mais quelques endroits méritent un coup d'œil :</p>
  <ul>
    <li><strong>Les extensions de formulaire.</strong> Plusieurs gardent une copie de chaque envoi dans la base de données du site, en plus du courriel. Ces renseignements doivent avoir une durée de conservation, puis être détruits.</li>
    <li><strong>Les extensions d'analyse et les pixels publicitaires.</strong> Ils se chargent souvent sur toutes les pages dès l'arrivée du visiteur. Avec la Loi 25, ils doivent attendre son accord (art. 8.1) : vérifiez que votre extension de consentement les bloque vraiment avant le clic sur « Accepter ».</li>
    <li><strong>L'hébergeur.</strong> Si votre site ou ses sauvegardes sont hébergés hors du Québec et contiennent des renseignements personnels, l'évaluation de l'article 17 s'applique. Notre guide <a href="/blog/efvp-loi-25-pme">EFVP et Loi 25</a> explique comment la faire simplement.</li>
    <li><strong>Les comptes administrateurs.</strong> Moins d'accès, mots de passe uniques et double authentification : ce sont des mesures de sécurité raisonnables au sens de la loi (art. 10).</li>
    <li><strong>Les réglages déjà inclus.</strong> Dans Réglages, Confidentialité, WordPress permet de choisir la page de votre politique. Dans Outils, il permet aussi d'exporter ou d'effacer les données d'une personne qui en fait la demande. Une extension qui garde ses propres données n'est pas toujours couverte : vérifiez.</li>
  </ul>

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
  <p>Pour une vue d'ensemble, lisez <a href="/blog/loi-25-resume-pme">la Loi 25 résumée pour une PME</a>, avec un exemple de formulaire de consentement, et notre guide <a href="/blog/efvp-loi-25-pme">EFVP et Loi 25</a>.</p>
  <p>Vous êtes un cabinet de recrutement? Lisez aussi <a href="/blog/loi-25-cv-candidats">Loi 25 et CV</a>. Pour les autres secteurs, voyez nos pages <a href="/secteurs/">Autres secteurs</a>.</p>
</section>
"""),
    en=dict(
        slug="law-25-small-business-website",
        title="Law 25 and your website: what every Quebec small business must display | Rouages IA",
        desc="Person in charge of personal information, privacy policy, forms, cookies and tools hosted outside Quebec: the list of what Law 25 requires on a small business website.",
        h1="Law 25 website compliance: what every Quebec small business must display",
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

  <h2>A test you can run yourself</h2>
  <p>Having a banner doesn't mean it blocks anything. To check, on a computer, with Chrome:</p>
  <ol>
    <li>Open an incognito window, then the developer tools (F12, or Cmd + Option + I on a Mac), Network tab.</li>
    <li>Load your site without touching the banner. In the filter, type "google-analytics", then "facebook".</li>
    <li>If lines appear, a tracking tool is running before the visitor agrees.</li>
    <li>Decline, change pages and look again: there should still be nothing.</li>
  </ol>
  <p>This test only covers those two tools. If you use others, search for their names too.</p>

  <h2>Is your site on WordPress?</h2>
  <p>The same rules apply, but a few places deserve a look:</p>
  <ul>
    <li><strong>Form plugins.</strong> Many keep a copy of every submission in the site's database, on top of the email. That information needs a retention period, then destruction.</li>
    <li><strong>Analytics plugins and ad pixels.</strong> They often load on every page as soon as the visitor arrives. Under Law 25, they must wait for consent (s. 8.1): check that your consent plugin actually blocks them before the click on "Accept".</li>
    <li><strong>Your host.</strong> If your site or its backups are hosted outside Quebec and contain personal information, the section 17 assessment applies. Our guide <a href="/en/blog/privacy-impact-assessment-law-25">PIAs and Law 25</a> explains how to do it simply.</li>
    <li><strong>Admin accounts.</strong> Fewer accounts, unique passwords and two-factor authentication: these are reasonable security measures under the law (s. 10).</li>
    <li><strong>The settings already included.</strong> Under Settings, Privacy, WordPress lets you choose your privacy policy page. Under Tools, it also lets you export or erase the data of a person who asks. A plugin that keeps its own data is not always covered: check.</li>
  </ul>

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
  <p>For an overview, read <a href="/en/blog/law-25-summary-small-business">the Law 25 summary for small businesses</a>, with a consent form example, and our guide <a href="/en/blog/privacy-impact-assessment-law-25">PIAs and Law 25</a>.</p>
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
    updated="2026-12-31",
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
  <p>Voici un exemple fictif, noté de 1 à 3 (3 = très bon point pour automatiser) :</p>
  <div class="table-wrap tw-pile" tabindex="0" role="region" aria-label="Exemple de grille notée"><table>
    <thead><tr><th scope="col">Tâche</th><th scope="col">Fréquence</th><th scope="col">Mêmes étapes</th><th scope="col">Coût de l'oubli</th><th scope="col">Données prêtes</th><th scope="col">Erreur rattrapable</th><th scope="col">Total</th></tr></thead>
    <tbody>
      <tr><th scope="row">Rappeler les rendez-vous</th><td data-l="Fréquence">3</td><td data-l="Étapes">3</td><td data-l="Oubli">3</td><td data-l="Données">2</td><td data-l="Erreur">3</td><td data-l="Total">14 sur 15</td></tr>
      <tr><th scope="row">Relancer les soumissions</th><td data-l="Fréquence">2</td><td data-l="Étapes">3</td><td data-l="Oubli">3</td><td data-l="Données">2</td><td data-l="Erreur">3</td><td data-l="Total">13 sur 15</td></tr>
      <tr><th scope="row">Préparer le bilan annuel</th><td data-l="Fréquence">1</td><td data-l="Étapes">2</td><td data-l="Oubli">2</td><td data-l="Données">2</td><td data-l="Erreur">1</td><td data-l="Total">8 sur 15</td></tr>
    </tbody>
  </table></div>
  <p>Ici, les rappels de rendez-vous passent en premier. Pour voir ce que ça donne une fois en place, lisez notre page <a href="/automatisation-pme">Automatisation IA pour PME au Québec</a>.</p>
  <p>Vous voulez un deuxième avis? C'est exactement ce qu'on fait pendant l'appel de 20 minutes. Pour aller plus loin, le <a href="/machines/bilan-ia">Bilan IA</a> (195&nbsp;$) passe votre semaine en revue avec vous et vous laisse un rapport écrit des tâches à automatiser, classées. Selon votre secteur, voyez aussi nos pages pour les <a href="/automatisation-recrutement">cabinets de recrutement</a> et pour les <a href="/secteurs/">autres secteurs</a>.</p>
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
  <p>Here is a fictional example, scored from 1 to 3 (3 = a strong case for automation):</p>
  <div class="table-wrap tw-pile" tabindex="0" role="region" aria-label="Example of a scored grid"><table>
    <thead><tr><th scope="col">Task</th><th scope="col">Frequency</th><th scope="col">Same steps</th><th scope="col">Cost of forgetting</th><th scope="col">Data ready</th><th scope="col">Error easy to fix</th><th scope="col">Total</th></tr></thead>
    <tbody>
      <tr><th scope="row">Remind people of appointments</th><td data-l="Frequency">3</td><td data-l="Steps">3</td><td data-l="Forgetting">3</td><td data-l="Data">2</td><td data-l="Error">3</td><td data-l="Total">14 out of 15</td></tr>
      <tr><th scope="row">Follow up on quotes</th><td data-l="Frequency">2</td><td data-l="Steps">3</td><td data-l="Forgetting">3</td><td data-l="Data">2</td><td data-l="Error">3</td><td data-l="Total">13 out of 15</td></tr>
      <tr><th scope="row">Prepare the year-end review</th><td data-l="Frequency">1</td><td data-l="Steps">2</td><td data-l="Forgetting">2</td><td data-l="Data">2</td><td data-l="Error">1</td><td data-l="Total">8 out of 15</td></tr>
    </tbody>
  </table></div>
  <p>Here, appointment reminders come first. To see what this looks like once in place, read our page on <a href="/en/business-automation">AI automation for Quebec small businesses</a>.</p>
  <p>Want a second opinion? That's exactly what we do in the 20-minute call. To go further, the <a href="/en/machines/ai-review">AI Review</a> ($195) goes through your week with you and leaves you a written, ranked report of the tasks to automate. Depending on your industry, also see our pages for <a href="/en/recruitment-automation">recruitment agencies</a> and for <a href="/en/industries/">other industries</a>.</p>
</section>
"""),
))

POSTS_PLUS.append(dict(
    key="post-ia-pme",
    date="2026-12-18",
    fr=dict(
        slug="integrer-ia-pme-quebec",
        title="Intégrer l'IA dans une PME au Québec | Rouages IA",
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
        title="AI for Quebec Small Businesses: Where to Start | Rouages IA",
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

CAI_CONS = "https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/consentement-personnes-entreprises"
CAI_CONS_LD = "https://www.cai.gouv.qc.ca/uploads/pdfs/CAI_Criteres_Validite_Consentement.pdf"
CAI_SANCT = "https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/sanctions-entreprises-poursuites"
CAI_RESP = "https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/responsable-protection-renseignements-personnels-entreprise"
CAI_REFUS = "https://www.cai.gouv.qc.ca/uploads/pdfs/CAI_ANN_Rev_Examen_Mesentente_Entrep.pdf"
CAI_EFVP = "https://www.cai.gouv.qc.ca/uploads/pdfs/CAI_GU_EFVP.pdf"

POSTS_PLUS.append(dict(
    key="post-loi25-resume",
    date="2026-12-20",
    updated="2026-12-29",
    fr=dict(
        slug="loi-25-resume-pme",
        title="Loi 25 : résumé pour une PME, avec un exemple de formulaire de consentement | Rouages IA",
        desc="La Loi 25 résumée pour une PME du Québec : responsable, consentement, témoins, incidents, EFVP, sanctions, et un exemple de texte de consentement à adapter.",
        h1="Loi 25 : le résumé pour une PME, avec un exemple de formulaire de consentement",
        lead="La Loi 25 s'applique à toutes les entreprises du Québec, même à une équipe de trois personnes. Voici ce qu'elle demande, en huit points, et un exemple de texte de consentement à adapter pour votre formulaire.",
        card="Ce que la Loi 25 demande à une PME, en huit points, et un exemple de texte de consentement à adapter.",
        sources=[
            ("Loi sur la protection des renseignements personnels dans le secteur privé (RLRQ, c. P-39.1)", LOI_FR),
            ("Commission d'accès à l'information : le consentement", CAI_CONS),
            ("Commission d'accès à l'information : lignes directrices 2023-1 sur la validité du consentement (PDF)", CAI_CONS_LD),
            ("Commission d'accès à l'information : sanctions", CAI_SANCT),
        ],
        body=f"""
<section class="block prose">
  <p>On appelle « Loi 25 » la loi adoptée en 2021 qui a modernisé la <a href="{LOI_FR}" rel="noopener">Loi sur la protection des renseignements personnels dans le secteur privé</a>. Ses obligations sont entrées en vigueur en trois temps : le 22 septembre 2022, le 22 septembre 2023 (la plus grosse partie) et le 22 septembre 2024. Elles visent toute personne qui exploite une entreprise au Québec, peu importe sa taille.</p>
  <p>Un renseignement personnel, c'est tout renseignement qui concerne une personne et permet de l'identifier : nom, courriel, numéro de téléphone, adresse, CV, numéro de dossier client. Si votre PME a une liste de clients, elle est concernée.</p>

  <h2>La Loi 25 en 8 points</h2>
  <ol>
    <li><strong>Un responsable.</strong> La personne qui a la plus haute autorité dans l'entreprise est responsable de la protection des renseignements personnels. Elle peut déléguer ce rôle par écrit. Son titre et ses coordonnées sont publiés sur votre site (art. 3.1).</li>
    <li><strong>Des politiques claires.</strong> Vous établissez et appliquez des règles simples : qui a accès aux renseignements, combien de temps vous les gardez, comment vous les détruisez, comment vous traitez les plaintes. Des informations détaillées à leur sujet sont publiées sur votre site, en termes simples (art. 3.2).</li>
    <li><strong>Informer au moment de la collecte.</strong> Vous dites à la personne pourquoi vous recueillez ses renseignements, comment, et quels sont ses droits (art. 8). Si vous recueillez par un moyen technologique, comme un formulaire en ligne, vous publiez aussi une politique de confidentialité (art. 8.2).</li>
    <li><strong>Un vrai consentement.</strong> Pour utiliser ou communiquer des renseignements à d'autres fins que celles annoncées au départ, il faut un consentement qui respecte des critères précis (art. 12 et 14). On y revient plus bas, avec un exemple.</li>
    <li><strong>Confidentialité par défaut et témoins.</strong> Les paramètres d'un produit ou d'un service technologique offrent par défaut le plus haut niveau de confidentialité (art. 9.1). Les outils qui permettent d'identifier, de localiser ou de profiler une personne doivent être désactivés par défaut et expliqués (art. 8.1). C'est la raison d'être des bandeaux de témoins.</li>
    <li><strong>Les incidents.</strong> En cas de perte, de vol ou d'accès non autorisé, vous prenez des mesures pour réduire le risque. Si l'incident présente un risque de préjudice sérieux, vous avisez la Commission d'accès à l'information et les personnes concernées (art. 3.5). Vous tenez un registre de tous les incidents, même les petits (art. 3.8).</li>
    <li><strong>L'évaluation des facteurs relatifs à la vie privée (EFVP).</strong> Elle est obligatoire avant certains projets, notamment un nouveau système qui traite des renseignements personnels (art. 3.3) ou une communication de renseignements à l'extérieur du Québec (art. 17). Voir notre guide <a href="/blog/efvp-loi-25-pme">EFVP et Loi 25</a>.</li>
    <li><strong>Les droits des personnes.</strong> Accès, rectification, retrait du consentement, et depuis 2024, le droit d'obtenir ses renseignements informatisés dans un format technologique structuré et couramment utilisé (art. 27). Quand la fin est accomplie, vous détruisez ou anonymisez les renseignements (art. 23).</li>
  </ol>

  <h2>Protection des renseignements personnels : le tableau de départ d'une PME</h2>
  <p>Avant les politiques, faites la liste de ce que vous avez. Une ligne par type de renseignement suffit. Voici un exemple fictif, à remplacer par vos vraies réponses.</p>
  <div class="table-wrap tw-pile" tabindex="0" role="region" aria-label="Exemple de tableau des renseignements personnels"><table>
    <thead><tr><th scope="col">Renseignement</th><th scope="col">Pourquoi</th><th scope="col">Où</th><th scope="col">Qui y a accès</th><th scope="col">À détruire</th></tr></thead>
    <tbody>
      <tr><th scope="row">Demandes du formulaire web</th><td data-l="Pourquoi">Préparer une soumission</td><td data-l="Où">Boîte courriel</td><td data-l="Accès">Propriétaire, adjointe</td><td data-l="À détruire">12 mois après la dernière réponse</td></tr>
      <tr><th scope="row">Dossiers clients</th><td data-l="Pourquoi">Faire le travail et facturer</td><td data-l="Où">Logiciel comptable</td><td data-l="Accès">Propriétaire, comptable</td><td data-l="À détruire">À la fin du délai fiscal</td></tr>
      <tr><th scope="row">CV reçus</th><td data-l="Pourquoi">Pourvoir un poste</td><td data-l="Où">Dossier partagé</td><td data-l="Accès">Propriétaire</td><td data-l="À détruire">6 mois après l'embauche</td></tr>
      <tr><th scope="row">Liste d'infolettre</th><td data-l="Pourquoi">Envoyer les nouvelles</td><td data-l="Où">Outil d'infolettre</td><td data-l="Accès">Adjointe</td><td data-l="À détruire">Au désabonnement</td></tr>
    </tbody>
  </table></div>
  <p>Les durées sont des exemples : la règle est de détruire ou d'anonymiser quand la fin est accomplie, sauf si une autre loi vous oblige à garder le document (art. 23). Ce tableau vous sert aussi le jour où un client demande ce que vous avez sur lui : vous avez 30 jours pour répondre, et un silence compte comme un refus (<a href="{CAI_REFUS}" rel="noopener">source : CAI</a>).</p>

  <h2>Les sanctions</h2>
  <p>La Commission peut imposer des sanctions administratives pécuniaires qui vont jusqu'à 10 millions de dollars ou 2 % du chiffre d'affaires mondial. Les amendes pénales, elles, vont de 15 000 $ jusqu'au plus élevé de 25 millions de dollars ou 4 % du chiffre d'affaires mondial (<a href="{CAI_SANCT}" rel="noopener">source : CAI</a>). Ce sont des plafonds : le but, pour une PME, n'est pas d'avoir peur, mais d'avoir fait le minimum et de pouvoir le montrer.</p>

  <h2>Le consentement : les critères de la Commission</h2>
  <p>Selon les <a href="{CAI_CONS_LD}" rel="noopener">lignes directrices de la Commission</a>, un consentement valide est :</p>
  <ul>
    <li><strong>manifeste</strong> : il montre clairement la volonté de la personne;</li>
    <li><strong>libre</strong> : donné sans contrainte ni pression;</li>
    <li><strong>éclairé</strong> : la personne sait à quoi elle consent;</li>
    <li><strong>spécifique</strong> : pour une fin précise;</li>
    <li><strong>granulaire</strong> : demandé pour chaque fin, séparément;</li>
    <li><strong>compréhensible</strong> : en termes simples et clairs;</li>
    <li><strong>temporaire</strong> : valable le temps nécessaire à la fin visée;</li>
    <li><strong>distinct</strong> : présenté à part de toute autre information quand la demande est écrite.</li>
  </ul>
  <p>Pour un renseignement sensible (santé, biométrie, ou autre renseignement intime), le consentement doit être exprès : une case à cocher ou une phrase claire, pas un silence. Pour un jeune de moins de 14 ans, c'est le parent ou le tuteur qui consent (art. 4.1).</p>

  <h2>Exemple de formulaire de consentement</h2>
  <p>Voici un exemple pour un formulaire de demande de soumission sur le site d'une PME. Il est à adapter : remplacez les éléments entre crochets et retirez ce qui ne s'applique pas.</p>
  <div class="notice">
    <p><strong>Vos renseignements</strong></p>
    <p>[Nom de l'entreprise] recueille votre nom, votre courriel, votre numéro de téléphone et la description de votre projet pour répondre à votre demande de soumission et faire le suivi. Ces renseignements sont conservés dans [outil, par exemple Google Workspace], hébergé [lieu], et accessibles seulement à [qui]. Nous les gardons [durée], puis nous les détruisons.</p>
    <p>Vous pouvez demander d'accéder à vos renseignements, de les corriger ou de retirer votre consentement en écrivant à [titre du responsable], [courriel]. Détails dans notre <a href="/confidentialite">politique de confidentialité</a>.</p>
    <p>☐ J'accepte que [Nom de l'entreprise] utilise ces renseignements pour répondre à ma demande. <em>(obligatoire pour envoyer la demande)</em></p>
    <p>☐ J'accepte de recevoir l'infolettre de [Nom de l'entreprise], environ [fréquence]. Je peux me désabonner en tout temps. <em>(facultatif, non cochée par défaut)</em></p>
  </div>
  <p>Trois détails comptent. Chaque fin a sa propre case (critère granulaire). La case facultative n'est jamais cochée d'avance. Et l'infolettre n'est pas une condition pour obtenir la soumission (critère libre). Pour l'infolettre, la <a href="/blog/loi-anti-pourriel-relances-rappels">loi anti-pourriel</a> s'applique aussi.</p>

  <h2>Par où commencer cette semaine</h2>
  <ol>
    <li>Nommer le responsable et publier son titre et une adresse courriel sur le site.</li>
    <li>Faire la liste des renseignements que vous recueillez, où ils sont rangés et qui y a accès.</li>
    <li>Ajouter le texte d'information et les cases de consentement à vos formulaires.</li>
    <li>Vérifier que les témoins d'analyse ne se chargent qu'après l'accord du visiteur.</li>
    <li>Créer le registre des incidents (un simple tableau suffit pour commencer).</li>
  </ol>
  <p>Pour le détail de ce qui doit apparaître sur votre site, lisez <a href="/blog/loi-25-site-web-pme">Loi 25 et votre site web</a>.</p>

  <h2>Où l'automatisation aide</h2>
  <p>La Loi 25 demande surtout de la constance : noter la date et la portée d'un consentement, détruire un dossier quand le délai est passé, répondre à une demande d'accès dans les délais. Ce sont des tâches répétitives qu'une petite automatisation fait sans oublier, avec un humain qui garde le contrôle. Voyez nos <a href="/forfaits">forfaits</a> ou notre page <a href="/automatisation-pme">Automatisation IA pour PME au Québec</a>.</p>
</section>
"""),
    en=dict(
        slug="law-25-summary-small-business",
        title="Quebec Law 25 summary for small businesses, with a consent form example | Rouages IA",
        desc="Quebec's Law 25 summarized for small businesses: privacy officer, consent, cookies, incidents, PIAs, penalties, and a sample consent text to adapt.",
        h1="Quebec Law 25: a summary for small businesses, with a consent form example",
        lead="Law 25 applies to every business in Quebec, even a team of three. Here is what it requires, in eight points, and a sample consent text to adapt for your form.",
        card="What Law 25 requires from a small business, in eight points, and a sample consent text to adapt.",
        sources=[
            ("Act respecting the protection of personal information in the private sector (CQLR, c. P-39.1)", LOI_EN),
            ("Commission d'accès à l'information: consent (French)", CAI_CONS),
            ("Commission d'accès à l'information: guidelines 2023-1 on valid consent (French, PDF)", CAI_CONS_LD),
            ("Commission d'accès à l'information: penalties (French)", CAI_SANCT),
        ],
        body=f"""
<section class="block prose">
  <p>"Law 25" is the 2021 law that modernized Quebec's <a href="{LOI_EN}" rel="noopener">Act respecting the protection of personal information in the private sector</a>. Its obligations came into force in three stages: September 22, 2022, September 22, 2023 (the largest part) and September 22, 2024. They apply to anyone who carries on a business in Quebec, whatever its size.</p>
  <p>Personal information is any information about a person that allows them to be identified: name, email, phone number, address, resume, client file number. If your business has a client list, it is concerned.</p>

  <h2>Law 25 in 8 points</h2>
  <ol>
    <li><strong>A person in charge.</strong> The person with the highest authority in the business is responsible for the protection of personal information. They can delegate this role in writing. Their title and contact details are published on your website (s. 3.1).</li>
    <li><strong>Clear policies.</strong> You set and apply simple rules: who has access, how long you keep information, how you destroy it, how you handle complaints. Detailed information about them is published on your website, in plain language (s. 3.2).</li>
    <li><strong>Inform at collection.</strong> You tell people why you collect their information, how, and what their rights are (s. 8). If you collect through technological means, like an online form, you also publish a privacy policy (s. 8.2).</li>
    <li><strong>Real consent.</strong> To use or share information for purposes other than those announced at the start, you need consent that meets specific criteria (ss. 12 and 14). More on that below, with an example.</li>
    <li><strong>Privacy by default and cookies.</strong> The settings of a technological product or service offer the highest level of privacy by default (s. 9.1). Tools that can identify, locate or profile a person must be off by default and explained (s. 8.1). That is why cookie banners exist.</li>
    <li><strong>Incidents.</strong> In case of loss, theft or unauthorized access, you take steps to reduce the risk. If the incident presents a risk of serious injury, you notify the Commission d'accès à l'information and the people concerned (s. 3.5). You keep a register of all incidents, even small ones (s. 3.8).</li>
    <li><strong>Privacy impact assessment (PIA).</strong> It is mandatory before certain projects, including a new system that processes personal information (s. 3.3) or communicating information outside Quebec (s. 17). See our guide <a href="/en/blog/privacy-impact-assessment-law-25">PIAs and Law 25</a>.</li>
    <li><strong>People's rights.</strong> Access, correction, withdrawing consent, and since 2024, the right to receive computerized information in a structured, commonly used technological format (s. 27). Once the purpose is achieved, you destroy or anonymize the information (s. 23).</li>
  </ol>

  <h2>Protecting personal information: a small business starter table</h2>
  <p>Before writing policies, list what you have. One line per type of information is enough. Here is a fictional example, to replace with your real answers.</p>
  <div class="table-wrap tw-pile" tabindex="0" role="region" aria-label="Example of a personal information table"><table>
    <thead><tr><th scope="col">Information</th><th scope="col">Why</th><th scope="col">Where</th><th scope="col">Who has access</th><th scope="col">Destroy</th></tr></thead>
    <tbody>
      <tr><th scope="row">Web form requests</th><td data-l="Why">Prepare a quote</td><td data-l="Where">Email inbox</td><td data-l="Access">Owner, assistant</td><td data-l="Destroy">12 months after the last reply</td></tr>
      <tr><th scope="row">Customer files</th><td data-l="Why">Do the work and invoice</td><td data-l="Where">Accounting software</td><td data-l="Access">Owner, accountant</td><td data-l="Destroy">When the tax retention period ends</td></tr>
      <tr><th scope="row">Resumes received</th><td data-l="Why">Fill a position</td><td data-l="Where">Shared folder</td><td data-l="Access">Owner</td><td data-l="Destroy">6 months after hiring</td></tr>
      <tr><th scope="row">Newsletter list</th><td data-l="Why">Send news</td><td data-l="Where">Newsletter tool</td><td data-l="Access">Assistant</td><td data-l="Destroy">On unsubscribe</td></tr>
    </tbody>
  </table></div>
  <p>The periods are examples: the rule is to destroy or anonymize once the purpose is achieved, unless another law requires you to keep the document (s. 23). This table also helps the day a customer asks what you hold about them: you have 30 days to reply, and silence counts as a refusal (<a href="{CAI_REFUS}" rel="noopener">source: CAI, in French</a>).</p>

  <h2>Penalties</h2>
  <p>The Commission can impose administrative monetary penalties of up to $10 million or 2% of worldwide turnover. Penal fines range from $15,000 up to the greater of $25 million or 4% of worldwide turnover (<a href="{CAI_SANCT}" rel="noopener">source: CAI</a>). These are ceilings: for a small business, the goal is not fear, but having done the minimum and being able to show it.</p>

  <h2>Consent: the Commission's criteria</h2>
  <p>According to the <a href="{CAI_CONS_LD}" rel="noopener">Commission's guidelines</a>, valid consent is:</p>
  <ul>
    <li><strong>manifest</strong>: it clearly shows the person's will;</li>
    <li><strong>free</strong>: given without constraint or pressure;</li>
    <li><strong>informed</strong>: the person knows what they are agreeing to;</li>
    <li><strong>specific</strong>: for a precise purpose;</li>
    <li><strong>granular</strong>: requested for each purpose, separately;</li>
    <li><strong>understandable</strong>: in plain, clear terms;</li>
    <li><strong>temporary</strong>: valid for the time needed for the purpose;</li>
    <li><strong>distinct</strong>: presented separately from any other information when the request is in writing.</li>
  </ul>
  <p>For sensitive information (health, biometrics, or other intimate information), consent must be express: a checkbox or a clear statement, not silence. For a minor under 14, a parent or tutor gives consent (s. 4.1).</p>

  <h2>Consent form example</h2>
  <p>Here is an example for a quote request form on a small business website. Adapt it: replace the items in brackets and remove what does not apply.</p>
  <div class="notice">
    <p><strong>Your information</strong></p>
    <p>[Business name] collects your name, email, phone number and project description to answer your quote request and follow up. This information is stored in [tool, e.g. Google Workspace], hosted in [location], and accessible only to [who]. We keep it for [period], then destroy it.</p>
    <p>You can ask to access your information, correct it or withdraw your consent by writing to [title of the person in charge], [email]. Details in our <a href="/en/privacy">privacy policy</a>.</p>
    <p>☐ I agree that [Business name] may use this information to answer my request. <em>(required to send the request)</em></p>
    <p>☐ I agree to receive the [Business name] newsletter, about [frequency]. I can unsubscribe at any time. <em>(optional, unchecked by default)</em></p>
  </div>
  <p>Three details matter. Each purpose has its own box (granular). The optional box is never pre-checked. And the newsletter is not a condition for getting the quote (free). For the newsletter, <a href="/en/blog/anti-spam-law-follow-ups-reminders">anti-spam law</a> also applies.</p>

  <h2>Where to start this week</h2>
  <ol>
    <li>Name the person in charge and publish their title and an email address on the website.</li>
    <li>List the information you collect, where it is stored and who has access.</li>
    <li>Add the information text and consent boxes to your forms.</li>
    <li>Check that analytics cookies load only after the visitor agrees.</li>
    <li>Create the incident register (a simple spreadsheet is enough to start).</li>
  </ol>
  <p>For the details of what must appear on your website, read <a href="/en/blog/law-25-small-business-website">Law 25 and your website</a>.</p>

  <h2>Where automation helps</h2>
  <p>Law 25 mostly requires consistency: recording the date and scope of a consent, destroying a file when the period is over, answering an access request on time. These are repetitive tasks a small automation does without forgetting, with a human staying in control. See our <a href="/en/pricing">pricing</a> or our <a href="/en/business-automation">AI Automation for Quebec Small Businesses</a> page.</p>
</section>
"""),
))

POSTS_PLUS.append(dict(
    key="post-efvp",
    date="2026-12-20",
    fr=dict(
        slug="efvp-loi-25-pme",
        title="EFVP et Loi 25 : quand une PME doit en faire une, et comment | Rouages IA",
        desc="L'évaluation des facteurs relatifs à la vie privée (EFVP) expliquée pour une PME : quand la Loi 25 l'exige, ce qu'elle contient et un plan simple en 6 étapes.",
        h1="EFVP et Loi 25 : quand une PME doit en faire une, et comment",
        lead="Un nouvel outil en ligne, un CRM hébergé aux États-Unis, une automatisation qui lit vos courriels : avant ce genre de projet, la Loi 25 demande souvent une évaluation des facteurs relatifs à la vie privée. Voici quand, et comment la faire à l'échelle d'une PME.",
        card="Quand la Loi 25 exige une EFVP, ce qu'elle contient et un plan simple en 6 étapes pour une PME.",
        sources=[
            ("Loi sur la protection des renseignements personnels dans le secteur privé (RLRQ, c. P-39.1)", LOI_FR),
            ("Commission d'accès à l'information : guide d'accompagnement pour réaliser une EFVP (PDF)", CAI_EFVP),
        ],
        body=f"""
<section class="block prose">
  <p>L'évaluation des facteurs relatifs à la vie privée, ou EFVP, est une démarche pour repérer les risques d'un projet pour les renseignements personnels, avant de le lancer, et prévoir des mesures pour les réduire. Le mot fait peur, mais pour une PME, une EFVP bien faite tient souvent en quelques pages.</p>

  <h2>Quand la Loi 25 exige une EFVP</h2>
  <p>La <a href="{LOI_FR}" rel="noopener">Loi sur la protection des renseignements personnels dans le secteur privé</a> la rend obligatoire dans trois situations principales :</p>
  <ul>
    <li><strong>Un nouveau système ou une refonte (art. 3.3).</strong> Tout projet d'acquisition, de développement ou de refonte d'un système d'information ou de prestation électronique de services qui recueille, utilise, communique, conserve ou détruit des renseignements personnels. Un nouveau CRM, un outil de prise de rendez-vous, un portail client ou une automatisation qui traite des dossiers clients en font partie.</li>
    <li><strong>Une communication hors du Québec (art. 17).</strong> Avant de communiquer des renseignements personnels à l'extérieur du Québec, y compris quand ils sont simplement hébergés chez un fournisseur ailleurs. Beaucoup d'outils infonuagiques sont dans ce cas.</li>
    <li><strong>Une communication à des fins de recherche (art. 21).</strong> Plus rare dans une PME.</li>
  </ul>
  <p>Pour la communication hors Québec, l'évaluation tient compte notamment de la sensibilité des renseignements, de la fin de leur utilisation, des mesures de protection (y compris celles prévues au contrat) et du régime juridique de l'endroit où ils vont. La communication peut se faire si l'évaluation conclut que les renseignements bénéficieraient d'une protection adéquate, et elle doit faire l'objet d'une entente écrite (art. 17).</p>

  <h2>Proportionnée : pas besoin d'un rapport de 50 pages</h2>
  <p>La loi précise que l'évaluation doit être proportionnée à la sensibilité des renseignements, à la finalité de leur utilisation, à leur quantité, à leur répartition et à leur support (art. 3.3). Un formulaire de contact qui recueille un nom et un courriel ne demande pas la même analyse qu'un système qui traite des dossiers de santé. Le responsable de la protection des renseignements personnels doit être consulté dès le début du projet (art. 3.3).</p>

  <h2>Ce que contient une EFVP</h2>
  <p>Le <a href="{CAI_EFVP}" rel="noopener">guide d'accompagnement de la Commission d'accès à l'information</a> propose de décrire le projet, d'évaluer les risques pour la vie privée, puis de prévoir des mesures pour les éviter ou les réduire, et de consigner le tout dans un rapport. Un modèle de rapport y est offert; il n'est pas obligatoire et s'adapte à chaque contexte.</p>

  <h2>Un plan simple en 6 étapes</h2>
  <ol>
    <li><strong>Décrire le projet.</strong> Ce que fait l'outil, pourquoi vous l'adoptez, qui l'utilisera.</li>
    <li><strong>Lister les renseignements.</strong> Quels renseignements, sur qui (clients, employés, candidats), combien, et lesquels sont sensibles.</li>
    <li><strong>Suivre le trajet.</strong> D'où viennent les renseignements, où ils sont stockés (pays, fournisseur), qui y a accès, combien de temps ils restent et comment ils sont détruits.</li>
    <li><strong>Repérer les risques.</strong> Accès trop large, renseignements inutiles recueillis, hébergement hors Québec, conservation trop longue, fournisseur qui réutilise les données, décision prise sans humain.</li>
    <li><strong>Prévoir les mesures.</strong> Recueillir moins, limiter les accès, activer l'authentification à deux facteurs, signer une entente avec le fournisseur, fixer un délai de destruction, garder un humain qui approuve.</li>
    <li><strong>Conclure et garder une trace.</strong> Le projet va de l'avant, avec quelles mesures, approuvé par le responsable, à quelle date. Rangez le rapport : il pourrait vous être demandé.</li>
  </ol>

  <h2>Exemple : un formulaire qui envoie les demandes dans un tableur en ligne</h2>
  <p>Une PME veut que les demandes de soumission de son site arrivent dans un tableur infonuagique, avec un courriel de confirmation automatique. Renseignements : nom, courriel, téléphone, description du projet, rien de sensible. Le fournisseur héberge les données hors Québec, donc l'article 17 s'applique. Mesures retenues : seulement les champs nécessaires, accès limité au propriétaire et à une adjointe, authentification à deux facteurs, entente avec le fournisseur (ses conditions de service et son entente de traitement des données), suppression des demandes non retenues après un délai fixé. Une ou deux pages suffisent pour documenter ça.</p>

  <h2>Où on peut aider</h2>
  <p>Quand nous montons une automatisation pour une PME, nous documentons pour chaque outil où vont les renseignements, qui y a accès et combien de temps ils restent. C'est la matière première de votre EFVP, et ça vous évite de la reconstituer après coup. La décision et l'approbation restent les vôtres. Voyez nos <a href="/forfaits">forfaits</a>, et pour une vue d'ensemble, lisez <a href="/blog/loi-25-resume-pme">la Loi 25 résumée pour une PME</a>.</p>
</section>
"""),
    en=dict(
        slug="privacy-impact-assessment-law-25",
        title="Privacy impact assessments and Law 25: when a small business needs one | Rouages IA",
        desc="Quebec's privacy impact assessment (PIA) explained for small businesses: when Law 25 requires one, what it contains, and a simple 6-step plan.",
        h1="Privacy impact assessments and Law 25: when a small business needs one, and how",
        lead="A new online tool, a CRM hosted in the United States, an automation that reads your emails: before this kind of project, Law 25 often requires a privacy impact assessment. Here is when, and how to do one at small business scale.",
        card="When Law 25 requires a PIA, what it contains, and a simple 6-step plan for a small business.",
        sources=[
            ("Act respecting the protection of personal information in the private sector (CQLR, c. P-39.1)", LOI_EN),
            ("Commission d'accès à l'information: guide to conducting a PIA (French, PDF)", CAI_EFVP),
        ],
        body=f"""
<section class="block prose">
  <p>A privacy impact assessment (PIA, "EFVP" in French) is a process to identify the risks a project poses to personal information before launching it, and plan measures to reduce them. The term sounds heavy, but for a small business, a good PIA often fits in a few pages.</p>

  <h2>When Law 25 requires a PIA</h2>
  <p>The <a href="{LOI_EN}" rel="noopener">Act respecting the protection of personal information in the private sector</a> makes it mandatory in three main situations:</p>
  <ul>
    <li><strong>A new system or an overhaul (s. 3.3).</strong> Any project to acquire, develop or overhaul an information system or electronic service delivery system that collects, uses, communicates, keeps or destroys personal information. A new CRM, a booking tool, a client portal or an automation that processes client files all count.</li>
    <li><strong>Communication outside Quebec (s. 17).</strong> Before communicating personal information outside Quebec, including when it is simply hosted by a provider elsewhere. Many cloud tools fall into this case.</li>
    <li><strong>Communication for research purposes (s. 21).</strong> Rarer in a small business.</li>
  </ul>
  <p>For communication outside Quebec, the assessment considers in particular the sensitivity of the information, the purpose of its use, the protection measures (including contractual ones) and the legal framework where it is going. The communication can proceed if the assessment concludes the information would receive adequate protection, and it must be covered by a written agreement (s. 17).</p>

  <h2>Proportionate: no need for a 50-page report</h2>
  <p>The law specifies that the assessment must be proportionate to the sensitivity of the information, the purpose of its use, its quantity, distribution and medium (s. 3.3). A contact form collecting a name and email does not need the same analysis as a system that processes health records. The person in charge of protecting personal information must be consulted from the start of the project (s. 3.3).</p>

  <h2>What a PIA contains</h2>
  <p>The <a href="{CAI_EFVP}" rel="noopener">Commission d'accès à l'information's guide</a> suggests describing the project, assessing the privacy risks, then planning measures to avoid or reduce them, and recording it all in a report. A report template is provided; it is not mandatory and should be adapted to each context.</p>

  <h2>A simple 6-step plan</h2>
  <ol>
    <li><strong>Describe the project.</strong> What the tool does, why you are adopting it, who will use it.</li>
    <li><strong>List the information.</strong> Which information, about whom (clients, employees, candidates), how much, and which is sensitive.</li>
    <li><strong>Follow the path.</strong> Where the information comes from, where it is stored (country, provider), who has access, how long it stays and how it is destroyed.</li>
    <li><strong>Identify the risks.</strong> Access that is too broad, unnecessary information collected, hosting outside Quebec, keeping it too long, a provider reusing the data, decisions made without a human.</li>
    <li><strong>Plan the measures.</strong> Collect less, limit access, turn on two-factor authentication, sign an agreement with the provider, set a destruction period, keep a human who approves.</li>
    <li><strong>Conclude and keep a record.</strong> The project goes ahead, with which measures, approved by the person in charge, on what date. File the report: you may be asked for it.</li>
  </ol>

  <h2>Example: a form that sends requests to an online spreadsheet</h2>
  <p>A small business wants the quote requests from its website to land in a cloud spreadsheet, with an automatic confirmation email. Information: name, email, phone, project description, nothing sensitive. The provider hosts the data outside Quebec, so section 17 applies. Measures chosen: only the necessary fields, access limited to the owner and one assistant, two-factor authentication, an agreement with the provider (its terms of service and data processing agreement), deletion of unsuccessful requests after a set period. One or two pages are enough to document this.</p>

  <h2>Where we can help</h2>
  <p>When we build an automation for a small business, we document for each tool where the information goes, who has access and how long it stays. That is the raw material for your PIA, and it saves you from piecing it together afterwards. The decision and approval remain yours. See our <a href="/en/pricing">pricing</a>, and for an overview, read <a href="/en/blog/law-25-summary-small-business">the Law 25 summary for small businesses</a>.</p>
</section>
"""),
))
