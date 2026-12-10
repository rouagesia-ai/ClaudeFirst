"""Articles du blog (FR et EN). Chaque article : clés fr / en avec slug, title, desc, h1, lead, body.

Règles de contenu : aucun chiffre, client ou témoignage inventé. Citer les sources officielles.
Les articles juridiques portent un avis « pas un avis juridique ».
"""

BLOG_UI = {
    "fr": dict(index_title="Blog : automatisation et Loi 25 pour cabinets de recrutement | Rouages IA",
               index_desc="Articles pratiques pour les cabinets de recrutement indépendants du Québec : Loi 25, IA dans le tri des candidatures, relances et automatisation.",
               crumb="Blog", eyebrow="Blog", h1="Le blog de Rouages IA",
               lead="Des articles concrets pour les cabinets de recrutement indépendants du Québec : ce que la loi demande, ce qu'on peut automatiser, et ce qui doit rester humain.",
               read="Lire l'article →", published="Publié le", updated="Mis à jour le", sources="Sources",
               legal="Cet article vulgarise la loi et les orientations de la Commission d'accès à l'information. Ce n'est pas un avis juridique : pour votre situation précise, consultez un avocat.",
               cta_h="Vous voulez mettre ça en place sans y passer vos soirées?",
               cta_p="Un appel de 20 minutes pour regarder votre processus actuel et voir ce qui peut être automatisé."),
    "en": dict(index_title="Blog: automation and Law 25 for recruitment agencies | Rouages IA",
               index_desc="Practical articles for independent recruitment agencies in Quebec: Law 25, AI in candidate screening, follow-ups and automation.",
               crumb="Blog", eyebrow="Blog", h1="The Rouages IA blog",
               lead="Practical articles for independent recruitment agencies in Quebec: what the law requires, what can be automated, and what should stay human.",
               read="Read the article →", published="Published", updated="Updated", sources="Sources",
               legal="This article explains the law and the guidance of Quebec's Commission d'accès à l'information in plain language. It is not legal advice: for your specific situation, consult a lawyer.",
               cta_h="Want to put this in place without spending your evenings on it?",
               cta_p="A 20-minute call to look at your current process and see what can be automated."),
}

CAI_RECRUT = "https://www.cai.gouv.qc.ca/protection-renseignements-personnels/sujets-et-domaines-dinteret/operation-recrutemement-emploi"
LOI_FR = "https://www.legisquebec.gouv.qc.ca/fr/document/lc/P-39.1"
LOI_EN = "https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1"

POSTS = []

POSTS.append(dict(
    key="post-cv",
    date="2026-12-10",
    fr=dict(
        slug="loi-25-cv-candidats",
        title="Loi 25 et CV : quoi faire avec les candidatures que reçoit votre cabinet | Rouages IA",
        desc="Ce que la Loi 25 et la Commission d'accès à l'information demandent aux cabinets de recrutement pour les CV : informer, consentement, transmission au client, banque de candidats, destruction.",
        h1="Loi 25 et CV : quoi faire avec les candidatures que reçoit votre cabinet",
        lead="Un cabinet de recrutement reçoit des CV tous les jours, en garde une partie, en transmet d'autres à ses clients. Voici ce que la loi québécoise demande à chaque étape, en clair.",
        card="Informer, transmettre un CV au client, garder une banque de candidats, détruire : ce que la loi demande à chaque étape.",
        sources=[("Commission d'accès à l'information : Recrutement de personnel et respect de la vie privée", CAI_RECRUT),
                 ("Loi sur la protection des renseignements personnels dans le secteur privé (RLRQ, c. P-39.1)", LOI_FR)],
        body=f"""
<section class="block prose">
  <p>La Loi 25 a modernisé la <a href="{LOI_FR}" rel="noopener">Loi sur la protection des renseignements personnels dans le secteur privé</a>. Pour un cabinet de recrutement, un CV, c'est des renseignements personnels du début à la fin : nom, coordonnées, parcours, parfois des références. La <a href="{CAI_RECRUT}" rel="noopener">Commission d'accès à l'information (CAI)</a> a d'ailleurs publié une page qui vise directement le recrutement, avec un passage sur les agences de placement. Voici les points qui touchent votre quotidien.</p>

  <h2>1. Dire au candidat qui vous êtes et à quoi servira son CV</h2>
  <p>Quand vous recueillez des renseignements, la loi (art. 8) vous oblige à informer la personne des fins de la collecte, des moyens utilisés, de ses droits d'accès et de rectification, et de son droit de retirer son consentement. La CAI ajoute, pour les agences : vous identifier auprès des candidats et leur expliquer comment leurs renseignements seront utilisés.</p>
  <p>En pratique : un court texte clair sur votre formulaire de candidature, dans votre courriel d'accusé de réception et sur votre site. Pas besoin d'un roman.</p>

  <h2>2. Ne demander que ce qui est nécessaire, au bon moment</h2>
  <p>La question de base, c'est la nécessité. Nom, coordonnées et qualifications professionnelles servent à évaluer une candidature. D'autres renseignements, comme le numéro d'assurance sociale ou la date de naissance, n'ont leur place qu'une fois le poste accepté. Selon la CAI :</p>
  <ul>
    <li><strong>Références :</strong> il faut le consentement du candidat avant de les contacter.</li>
    <li><strong>Réseaux sociaux :</strong> la CAI recommande de ne pas consulter les profils des candidats. Si une exception s'applique, privilégier les réseaux strictement professionnels.</li>
  </ul>

  <h2>3. Transmettre un CV à votre client employeur</h2>
  <p>Envoyer un CV à un client, c'est communiquer des renseignements à un tiers. La loi (art. 13) demande le consentement de la personne, sauf exception prévue par la loi. Le réflexe simple : obtenir l'accord du candidat avant de présenter sa candidature à un client précis.</p>
  <p>La CAI demande aussi aux agences d'informer les candidats de l'identité de l'employeur dès que possible. Si le client veut rester anonyme au début, envoyez-lui des candidatures anonymisées : seuls les candidats présélectionnés voient alors leurs renseignements divulgués.</p>

  <h2>4. Garder un CV « pour un autre mandat »</h2>
  <p>C'est l'habitude de bien des cabinets : garder les bons profils pour plus tard. Or un renseignement ne peut servir qu'aux fins pour lesquelles il a été recueilli, à moins que la personne y consente (art. 12). La CAI le dit clairement pour les agences : il faut le consentement des candidats pour conserver leurs renseignements en vue d'une autre utilisation.</p>
  <p>En pratique : une case distincte, non cochée d'avance, du genre « J'accepte que mon CV soit conservé pour d'autres postes », et une date de consentement notée dans votre ATS ou votre fichier de suivi.</p>

  <h2>5. Détruire quand le mandat est terminé</h2>
  <p>Quand les fins sont atteintes, l'entreprise doit détruire les renseignements, ou les anonymiser pour des fins sérieuses et légitimes, sous réserve d'un délai de conservation prévu par une loi (art. 23). La CAI précise que les employeurs et les tiers avec qui ils font affaire ne peuvent pas conserver indéfiniment les renseignements des candidats non retenus. Elle juge aussi qu'il est quasi impossible de garantir qu'un renseignement anonymisé ne sera jamais réidentifié, et elle privilégie la destruction.</p>
  <p>Le vrai défi n'est pas de le savoir, c'est d'y penser. Une règle claire (« à la fermeture d'un mandat, on détruit les dossiers des candidats sans consentement de conservation ») et un rappel automatique règlent la plupart des oublis.</p>

  <h2>6. Votre ATS est hébergé hors du Québec?</h2>
  <p>Beaucoup d'outils de recrutement hébergent leurs données ailleurs au Canada ou aux États-Unis. Avant de communiquer des renseignements personnels à l'extérieur du Québec, la loi exige une évaluation des facteurs relatifs à la vie privée (art. 17). Faites-la pour vos outils principaux (ATS, CRM, courriel) et gardez-en une trace.</p>

  <h2>7. Un responsable, et ses coordonnées sur votre site</h2>
  <p>Dans une entreprise, la personne qui exerce la plus haute autorité est d'office responsable de la protection des renseignements personnels, et peut déléguer cette fonction par écrit (art. 3.1). Son titre et ses coordonnées doivent être publiés sur le site de l'entreprise, et vos politiques et pratiques de gouvernance doivent y être expliquées en termes simples et clairs (art. 3.2).</p>

  <h2>La liste courte</h2>
  <ul>
    <li>Un texte d'information clair sur le formulaire et dans l'accusé de réception.</li>
    <li>Le consentement du candidat avant de transmettre son CV à un client.</li>
    <li>Une case distincte pour garder le CV pour d'autres postes, avec la date notée.</li>
    <li>Le consentement avant d'appeler les références.</li>
    <li>Une règle de destruction à la fin d'un mandat, et un rappel pour l'appliquer.</li>
    <li>Une évaluation pour chaque outil qui héberge des données hors Québec.</li>
    <li>Le titre et les coordonnées du responsable sur votre site.</li>
  </ul>

  <h2>Où l'automatisation aide vraiment</h2>
  <p>La loi ne demande pas d'outil particulier. Mais plusieurs points de la liste sont des tâches répétitives que l'on oublie quand on est occupé : envoyer l'accusé de réception avec le bon texte, noter la date d'un consentement, rappeler qu'un mandat est fermé et que des dossiers doivent être détruits. C'est exactement le genre de mécanique qu'on peut automatiser, en laissant la décision à une personne.</p>
</section>
"""),
    en=dict(
        slug="law-25-candidate-resumes",
        title="Law 25 and resumes: what your recruitment agency must do with applications | Rouages IA",
        desc="What Quebec's Law 25 and the Commission d'accès à l'information require from recruitment agencies for resumes: informing, consent, sharing with clients, talent pools, destruction.",
        h1="Law 25 and resumes: what your recruitment agency must do with applications",
        lead="A recruitment agency receives resumes every day, keeps some of them and sends others to clients. Here is what Quebec law requires at each step, in plain language.",
        card="Informing, sending a resume to a client, keeping a talent pool, destroying files: what the law requires at each step.",
        sources=[("Commission d'accès à l'information: Recrutement de personnel et respect de la vie privée (French)", CAI_RECRUT),
                 ("Act respecting the protection of personal information in the private sector (CQLR, c. P-39.1)", LOI_EN)],
        body=f"""
<section class="block prose">
  <p>Law 25 modernized Quebec's <a href="{LOI_EN}" rel="noopener">Act respecting the protection of personal information in the private sector</a>. For a recruitment agency, a resume is personal information from start to finish: name, contact details, work history, sometimes references. Quebec's privacy regulator, the <a href="{CAI_RECRUT}" rel="noopener">Commission d'accès à l'information (CAI)</a>, has published a page specifically about recruitment, including a section on placement agencies. Here are the points that affect your day-to-day work.</p>

  <h2>1. Tell candidates who you are and what their resume will be used for</h2>
  <p>When you collect personal information, the Act (s. 8) requires you to inform the person of the purposes of the collection, the means used, their rights of access and rectification, and their right to withdraw consent. The CAI adds, for agencies: identify yourself to candidates and explain how their information will be used.</p>
  <p>In practice: a short, clear notice on your application form, in your acknowledgement email and on your website. No need for an essay.</p>

  <h2>2. Ask only for what is necessary, at the right time</h2>
  <p>The basic question is necessity. Name, contact details and professional qualifications are used to assess an application. Other information, such as a social insurance number or date of birth, only belongs once the job has been accepted. According to the CAI:</p>
  <ul>
    <li><strong>References:</strong> you need the candidate's consent before contacting them.</li>
    <li><strong>Social media:</strong> the CAI recommends not looking at candidates' profiles. If an exception applies, favour strictly professional networks.</li>
  </ul>

  <h2>3. Sending a resume to your employer client</h2>
  <p>Sending a resume to a client means communicating personal information to a third party. The Act (s. 13) requires the person's consent, unless the Act provides otherwise. The simple habit: get the candidate's agreement before presenting their application to a specific client.</p>
  <p>The CAI also asks agencies to tell candidates the employer's identity as soon as possible. If the client wants to stay anonymous at first, send anonymized applications: only shortlisted candidates then have their information disclosed.</p>

  <h2>4. Keeping a resume "for another search"</h2>
  <p>Many agencies keep strong profiles for later. But information may only be used for the purposes for which it was collected, unless the person consents (s. 12). The CAI is clear for agencies: you need candidates' consent to keep their information for another use.</p>
  <p>In practice: a separate box, not pre-checked, such as "I agree that my resume may be kept for other positions", and the consent date recorded in your ATS or tracking sheet.</p>

  <h2>5. Destroy files when the search is over</h2>
  <p>Once the purposes are achieved, the business must destroy the information, or anonymize it for serious and legitimate purposes, subject to any retention period set by law (s. 23). The CAI states that employers and the third parties they work with cannot keep the information of unsuccessful candidates indefinitely. It also considers it nearly impossible to guarantee that anonymized information will never be re-identified, and favours destruction.</p>
  <p>The real challenge is not knowing this, it is remembering it. A clear rule ("when a search closes, we destroy the files of candidates who did not consent to retention") and an automatic reminder solve most oversights.</p>

  <h2>6. Is your ATS hosted outside Quebec?</h2>
  <p>Many recruiting tools host their data elsewhere in Canada or in the United States. Before communicating personal information outside Quebec, the Act requires a privacy impact assessment (s. 17). Do one for your main tools (ATS, CRM, email) and keep a record of it.</p>

  <h2>7. A person in charge, with contact details on your website</h2>
  <p>In a business, the person with the highest authority is by default in charge of protecting personal information, and may delegate that role in writing (s. 3.1). Their title and contact details must be published on the business's website, and your governance policies and practices must be explained there in simple and clear language (s. 3.2).</p>

  <h2>The short list</h2>
  <ul>
    <li>A clear notice on the form and in the acknowledgement email.</li>
    <li>The candidate's consent before sending their resume to a client.</li>
    <li>A separate box to keep the resume for other positions, with the date recorded.</li>
    <li>Consent before calling references.</li>
    <li>A destruction rule when a search closes, and a reminder to apply it.</li>
    <li>An assessment for each tool that hosts data outside Quebec.</li>
    <li>The title and contact details of the person in charge on your website.</li>
  </ul>

  <h2>Where automation actually helps</h2>
  <p>The law does not require any specific tool. But several items on the list are repetitive tasks that get forgotten when you are busy: sending the acknowledgement with the right notice, recording a consent date, reminding you that a search is closed and files must be destroyed. That is exactly the kind of mechanics that can be automated, while a person keeps the decision.</p>
</section>
"""),
))
