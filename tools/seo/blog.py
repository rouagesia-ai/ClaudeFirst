"""Articles du blog (FR et EN). Chaque article : clés fr / en avec slug, title, desc, h1, lead, body.

Règles de contenu : aucun chiffre, client ou témoignage inventé. Citer les sources officielles.
Les articles juridiques portent un avis « pas un avis juridique ».
"""

BLOG_UI = {
    "fr": dict(index_title="Blog : automatisation, Loi 25 et IA pour cabinets de recrutement et PME | Rouages IA",
               index_desc="Articles pratiques pour les cabinets de recrutement et les PME du Québec : Loi 25, loi anti-pourriel, IA dans le tri des candidatures, relances et automatisation.",
               crumb="Blog", eyebrow="Blog", h1="Le blog de Rouages IA",
               lead="Des articles concrets pour les cabinets de recrutement et les PME du Québec : ce que la loi demande, ce qu'on peut automatiser, et ce qui doit rester humain.",
               read="Lire l'article →", published="Publié le", updated="Mis à jour le", sources="Sources",
               legal="Cet article vulgarise la loi et les orientations de la Commission d'accès à l'information. Ce n'est pas un avis juridique : pour votre situation précise, consultez un avocat.",
               cta_h="Vous voulez mettre ça en place sans y passer vos soirées?",
               cta_p="Un appel de 20 minutes pour regarder votre processus actuel et voir ce qui peut être automatisé."),
    "en": dict(index_title="Blog: automation, Law 25 and AI for recruitment agencies and small businesses | Rouages IA",
               index_desc="Practical articles for recruitment agencies and small businesses in Quebec: Law 25, anti-spam law, AI in candidate screening, follow-ups and automation.",
               crumb="Blog", eyebrow="Blog", h1="The Rouages IA blog",
               lead="Practical articles for recruitment agencies and small businesses in Quebec: what the law requires, what can be automated, and what should stay human.",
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

CHARTE_FR = "https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-12"
CHARTE_EN = "https://www.legisquebec.gouv.qc.ca/en/document/cs/C-12"

POSTS.append(dict(
    key="post-ia-tri",
    date="2026-12-10",
    fr=dict(
        slug="ia-tri-candidatures-loi-25",
        title="Trier des candidatures avec l'IA : ce que la Loi 25 vous oblige à dire aux candidats | Rouages IA",
        desc="Décision automatisée, évaluation des facteurs relatifs à la vie privée, fournisseurs d'IA hors Québec : ce qu'un cabinet de recrutement doit savoir avant d'utiliser l'IA pour trier des CV.",
        h1="Trier des candidatures avec l'IA : ce que la Loi 25 vous oblige à dire aux candidats",
        lead="Utiliser l'IA pour lire et classer des CV, c'est permis. Mais dès qu'un outil décide seul, ou que les CV partent chez un fournisseur, la loi québécoise vous impose des obligations précises.",
        card="Décision automatisée, évaluation avant d'adopter l'outil, CV envoyés à un fournisseur d'IA : ce qu'il faut savoir avant de trier des CV avec l'IA.",
        sources=[("Commission d'accès à l'information : Recrutement de personnel et respect de la vie privée", CAI_RECRUT),
                 ("Loi sur la protection des renseignements personnels dans le secteur privé (RLRQ, c. P-39.1)", LOI_FR),
                 ("Charte des droits et libertés de la personne (RLRQ, c. C-12)", CHARTE_FR)],
        body=f"""
<section class="block prose">
  <p>Une offre populaire peut faire entrer beaucoup de candidatures d'un coup. Les outils d'IA qui lisent, résument et classent des CV sont donc tentants. La loi ne les interdit pas. Mais la <a href="{LOI_FR}" rel="noopener">Loi sur la protection des renseignements personnels dans le secteur privé</a>, modifiée par la Loi 25, et la <a href="{CAI_RECRUT}" rel="noopener">Commission d'accès à l'information (CAI)</a> encadrent la façon de s'en servir. Voici l'essentiel pour un cabinet de recrutement.</p>

  <h2>1. La ligne qui change tout : « exclusivement automatisée »</h2>
  <p>La loi vise les décisions fondées <strong>exclusivement</strong> sur un traitement automatisé de renseignements personnels (art. 12.1). Deux exemples :</p>
  <ul>
    <li>Un outil donne une note à chaque CV et <strong>rejette automatiquement</strong> ceux sous un seuil, sans qu'une personne les voie : c'est une décision exclusivement automatisée.</li>
    <li>Un outil résume les CV et les classe en piles, puis <strong>un recruteur</strong> les parcourt et décide : la décision n'est pas exclusivement automatisée.</li>
  </ul>
  <p>Attention à la zone grise : si le recruteur se contente d'approuver le classement sans le regarder, la décision ressemble beaucoup à une décision automatisée.</p>

  <h2>2. Ce que vous devez dire si l'outil décide seul</h2>
  <p>Si une décision est fondée exclusivement sur un traitement automatisé, l'article 12.1 vous oblige à en informer la personne au plus tard au moment où vous l'informez de la décision. À sa demande, vous devez aussi lui dire :</p>
  <ul>
    <li>quels renseignements personnels ont servi à la décision;</li>
    <li>les raisons, ainsi que les principaux facteurs et paramètres, qui ont mené à la décision;</li>
    <li>qu'elle a le droit de faire rectifier les renseignements utilisés.</li>
  </ul>
  <p>Elle doit aussi pouvoir présenter ses observations à un membre de votre personnel en mesure de réviser la décision. Autrement dit : si vous ne pouvez pas expliquer pourquoi l'outil a écarté quelqu'un, vous avez un problème.</p>

  <h2>3. La CAI va plus loin que la loi</h2>
  <p>Dans sa page sur le recrutement, la CAI recommande de dire aux candidats <strong>dès le début du processus</strong> que vous utilisez l'IA, et pas seulement au moment de la décision. Elle rappelle aussi qu'avant d'utiliser un système d'IA, l'employeur doit réaliser une évaluation des facteurs relatifs à la vie privée. C'est cohérent avec la loi, qui exige cette évaluation pour tout projet d'acquisition ou de développement d'un système d'information qui traite des renseignements personnels (art. 3.3).</p>
  <p>La CAI juge enfin que, dans la grande majorité des cas, les systèmes qui prétendent reconnaître les émotions en entrevue vidéo sont un usage inapproprié de l'IA.</p>

  <h2>4. Où partent les CV?</h2>
  <p>Coller un CV dans un outil d'IA en ligne, c'est le communiquer à un fournisseur. La loi permet de le faire sans le consentement du candidat si c'est nécessaire au mandat confié au fournisseur, à condition d'avoir un contrat écrit qui prévoit des mesures de confidentialité, limite l'usage au mandat et prévoit la destruction à la fin (art. 18.3).</p>
  <p>Si le fournisseur traite les données hors du Québec, ce qui est fréquent pour les services d'IA, il faut d'abord une évaluation qui démontre une protection adéquate, et une entente écrite (art. 17). Avant d'adopter un outil, vérifiez donc où les données sont traitées, si elles servent à entraîner les modèles du fournisseur, et combien de temps elles sont gardées.</p>

  <h2>5. L'IA et la discrimination</h2>
  <p>La <a href="{CHARTE_FR}" rel="noopener">Charte des droits et libertés de la personne</a> interdit la discrimination à l'embauche fondée notamment sur la race, le sexe, l'âge, la grossesse, le handicap ou l'origine ethnique ou nationale (art. 10 et 16). Un outil qui apprend à partir d'anciennes décisions peut reproduire les biais de ces décisions, et un critère en apparence neutre peut défavoriser un groupe. Utiliser l'IA ne vous dégage pas de cette responsabilité. Définissez vous-même les critères liés aux exigences du poste, et vérifiez de temps en temps qui l'outil écarte.</p>

  <h2>6. Une façon prudente de l'utiliser</h2>
  <ul>
    <li><strong>L'IA prépare, l'humain décide.</strong> Résumer un CV dans une fiche standard, vérifier les critères obligatoires, classer en piles : oui. Rejeter sans regard humain : à éviter.</li>
    <li><strong>Des critères écrits</strong>, liés au poste, que vous pouvez expliquer à un candidat.</li>
    <li><strong>Une trace</strong> de ce que l'outil a proposé et de ce que le recruteur a décidé.</li>
    <li><strong>Un texte d'information</strong> sur le formulaire de candidature. Par exemple : « Nous utilisons un outil d'intelligence artificielle pour résumer les candidatures et vérifier les exigences du poste. Chaque candidature est ensuite examinée par un membre de notre équipe, qui prend la décision. »</li>
    <li><strong>Une évaluation</strong> des facteurs relatifs à la vie privée, faite avant d'adopter l'outil, et un contrat écrit avec le fournisseur.</li>
  </ul>
  <p>C'est l'approche que nous prenons dans nos propres <a href="/cas-usage">concepts de préqualification</a> : aucune candidature n'est rejetée sans qu'une personne l'ait vue.</p>
</section>
"""),
    en=dict(
        slug="ai-candidate-screening-law-25",
        title="Screening applications with AI: what Law 25 requires you to tell candidates | Rouages IA",
        desc="Automated decisions, privacy impact assessments, AI providers outside Quebec: what a recruitment agency should know before using AI to screen resumes.",
        h1="Screening applications with AI: what Law 25 requires you to tell candidates",
        lead="Using AI to read and sort resumes is allowed. But as soon as a tool decides on its own, or resumes are sent to a provider, Quebec law imposes specific obligations.",
        card="Automated decisions, assessment before adopting a tool, resumes sent to an AI provider: what to know before screening resumes with AI.",
        sources=[("Commission d'accès à l'information: Recrutement de personnel et respect de la vie privée (French)", CAI_RECRUT),
                 ("Act respecting the protection of personal information in the private sector (CQLR, c. P-39.1)", LOI_EN),
                 ("Charter of human rights and freedoms (CQLR, c. C-12)", CHARTE_EN)],
        body=f"""
<section class="block prose">
  <p>A popular job posting can bring in a lot of applications at once. AI tools that read, summarize and sort resumes are therefore tempting. The law does not prohibit them. But Quebec's <a href="{LOI_EN}" rel="noopener">Act respecting the protection of personal information in the private sector</a>, as amended by Law 25, and the <a href="{CAI_RECRUT}" rel="noopener">Commission d'accès à l'information (CAI)</a> regulate how you use them. Here are the essentials for a recruitment agency.</p>

  <h2>1. The line that changes everything: "exclusively automated"</h2>
  <p>The Act targets decisions based <strong>exclusively</strong> on automated processing of personal information (s. 12.1). Two examples:</p>
  <ul>
    <li>A tool scores each resume and <strong>automatically rejects</strong> those below a threshold, without anyone seeing them: that is an exclusively automated decision.</li>
    <li>A tool summarizes resumes and sorts them into piles, then <strong>a recruiter</strong> reviews them and decides: the decision is not exclusively automated.</li>
  </ul>
  <p>Watch the grey zone: if the recruiter simply approves the ranking without looking at it, the decision looks a lot like an automated one.</p>

  <h2>2. What you must say if the tool decides on its own</h2>
  <p>If a decision is based exclusively on automated processing, section 12.1 requires you to inform the person no later than when you inform them of the decision. At their request, you must also tell them:</p>
  <ul>
    <li>which personal information was used to make the decision;</li>
    <li>the reasons, and the principal factors and parameters, that led to the decision;</li>
    <li>that they have the right to have the information used corrected.</li>
  </ul>
  <p>They must also be able to submit observations to a member of your staff who is in a position to review the decision. In other words: if you cannot explain why the tool rejected someone, you have a problem.</p>

  <h2>3. The CAI goes further than the Act</h2>
  <p>On its recruitment page, the CAI recommends telling candidates <strong>at the start of the process</strong> that you use AI, not only at the time of the decision. It also states that before using an AI system, the employer must conduct a privacy impact assessment. This is consistent with the Act, which requires such an assessment for any project to acquire or develop an information system that processes personal information (s. 3.3).</p>
  <p>Finally, the CAI considers that, in the vast majority of cases, systems that claim to recognize emotions in video interviews are an inappropriate use of AI.</p>

  <h2>4. Where do the resumes go?</h2>
  <p>Pasting a resume into an online AI tool means communicating it to a provider. The Act allows this without the candidate's consent if it is necessary for the mandate given to the provider, provided there is a written contract that sets confidentiality measures, limits use to the mandate and requires destruction at the end (s. 18.3).</p>
  <p>If the provider processes data outside Quebec, which is common for AI services, you first need an assessment showing adequate protection, and a written agreement (s. 17). Before adopting a tool, check where the data is processed, whether it is used to train the provider's models, and how long it is kept.</p>

  <h2>5. AI and discrimination</h2>
  <p>Quebec's <a href="{CHARTE_EN}" rel="noopener">Charter of human rights and freedoms</a> prohibits discrimination in hiring based on grounds that include race, sex, age, pregnancy, handicap and ethnic or national origin (ss. 10 and 16). A tool that learns from past decisions can reproduce the biases of those decisions, and a criterion that looks neutral can disadvantage a group. Using AI does not relieve you of that responsibility. Set the job-related criteria yourself, and check from time to time who the tool is screening out.</p>

  <h2>6. A careful way to use it</h2>
  <ul>
    <li><strong>AI prepares, a person decides.</strong> Summarizing a resume into a standard profile, checking mandatory requirements, sorting into piles: yes. Rejecting without human review: avoid it.</li>
    <li><strong>Written criteria</strong>, tied to the job, that you can explain to a candidate.</li>
    <li><strong>A record</strong> of what the tool suggested and what the recruiter decided.</li>
    <li><strong>A notice</strong> on the application form. For example: "We use an artificial intelligence tool to summarize applications and check the job requirements. Each application is then reviewed by a member of our team, who makes the decision."</li>
    <li><strong>A privacy impact assessment</strong>, done before adopting the tool, and a written contract with the provider.</li>
  </ul>
  <p>This is the approach we take in our own <a href="/en/use-cases">pre-screening concepts</a>: no application is rejected without a person having seen it.</p>
</section>
"""),
))

POSTS.append(dict(
    key="post-relances",
    date="2026-12-10",
    fr=dict(
        slug="relancer-candidats-automatisation",
        title="Relancer les candidats sans y passer vos journées : quoi automatiser, quoi garder humain | Rouages IA",
        desc="Relances de candidats en recrutement : ce qu'un cabinet peut automatiser sans paraître robotique, ce qui doit rester humain, et les pièges à éviter.",
        h1="Relancer les candidats sans y passer vos journées : quoi automatiser, quoi garder humain",
        lead="Les relances sont essentielles en recrutement, et ce sont souvent les premières tâches qu'on oublie quand la semaine déborde. Voici comment répartir le travail entre l'automatisation et votre équipe.",
        card="Ce qu'on peut automatiser dans les relances sans paraître robotique, ce qui doit rester humain, et les pièges à éviter.",
        body="""
<section class="block prose">
  <p>Un candidat intéressant ne répond plus. Un autre attend des nouvelles depuis son entrevue. Un client veut savoir où en est son mandat. Dans un petit cabinet, chaque recruteur jongle avec des dizaines de conversations, et les relances passent souvent après l'urgence du jour. Le résultat est connu : des candidats perdus, et d'autres qui gardent un mauvais souvenir de votre cabinet.</p>
  <p>Automatiser les relances ne veut pas dire envoyer des courriels robotiques à tout le monde. Il s'agit de confier à un système les rappels et les messages prévisibles, pour que vos recruteurs gardent leur énergie pour les conversations qui comptent.</p>

  <h2>Ce qu'on peut automatiser sans risque</h2>
  <ul>
    <li><strong>Le rappel interne.</strong> Quand un candidat n'a pas répondu après le délai que vous choisissez, le recruteur reçoit une tâche ou une alerte. C'est la base, et c'est souvent ce qui règle le plus d'oublis.</li>
    <li><strong>Une première relance courte.</strong> Un message bref, à partir d'un modèle que vous avez approuvé, qui reprend le poste et la prochaine étape. Une seule relance automatique, pas une série.</li>
    <li><strong>Les confirmations et rappels d'entrevue.</strong> Invitation, rappel la veille, avis au recruteur si le candidat annule.</li>
    <li><strong>La fermeture de la boucle.</strong> Un message poli aux candidats qui ne sont pas retenus à l'étape du tri, au lieu du silence.</li>
    <li><strong>La mise à jour du statut.</strong> Le dossier passe en « relancé », « inactif » ou « à appeler » sans que personne ait à le noter à la main.</li>
  </ul>

  <h2>Ce qui doit rester humain</h2>
  <ul>
    <li><strong>Le deuxième contact.</strong> Si la relance automatique n'a rien donné, c'est au recruteur d'appeler ou d'écrire lui-même, ou de décider de fermer le dossier.</li>
    <li><strong>Les mauvaises nouvelles après une entrevue.</strong> Un candidat qui a pris le temps de rencontrer votre client mérite un message personnel.</li>
    <li><strong>Les offres et les négociations.</strong> Salaire, conditions, contre-offre : aucune automatisation ici.</li>
    <li><strong>Les réponses.</strong> Dès qu'un candidat répond, une personne prend le relais et la séquence s'arrête.</li>
  </ul>

  <h2>Pour que ça ne sonne pas robot</h2>
  <ul>
    <li>Des messages courts, qui parlent du vrai poste et de la vraie prochaine étape.</li>
    <li>Envoyés au nom du recruteur, depuis une adresse que quelqu'un lit.</li>
    <li>À des heures normales, en semaine.</li>
    <li>Un ton que votre équipe a écrit et approuvé, pas un texte générique.</li>
  </ul>

  <h2>Les pièges courants</h2>
  <ul>
    <li><strong>Relancer quelqu'un qui a déjà répondu</strong> par texto, par téléphone ou sur LinkedIn. Si la réponse n'est pas notée dans l'outil, la relance part quand même. Il faut une façon simple de marquer « a répondu ».</li>
    <li><strong>Trop de relances.</strong> Une séquence de cinq messages abîme votre réputation plus qu'elle ne rapporte.</li>
    <li><strong>Des modèles jamais revus.</strong> Relisez-les quand vos postes ou votre façon de travailler changent.</li>
    <li><strong>Oublier la Loi 25.</strong> Les renseignements des candidats servent aux fins pour lesquelles vous les avez recueillis, et les dossiers des candidats non retenus ne se gardent pas indéfiniment. Voir notre article <a href="/blog/loi-25-cv-candidats">Loi 25 et CV</a>.</li>
  </ul>

  <h2>Commencer petit</h2>
  <p>Inutile de tout automatiser d'un coup. Choisissez une seule situation, par exemple le candidat qui ne répond pas après un premier contact. Mettez en place le rappel interne et une relance, puis regardez pendant quelques semaines ce qui se passe avec vos propres données : combien de candidats répondent, combien de dossiers ne tombent plus dans l'oubli. Ensuite seulement, passez à la suivante.</p>
  <p>Vous voulez voir à quoi ça ressemble concrètement? Notre <a href="/cas-usage">cas d'usage sur les candidats silencieux</a> décrit un exemple (démo, pas un client réel), et notre forfait <a href="/forfait-recrutement-pro">Recrutement Pro</a> couvre ce type d'automatisation.</p>
</section>
"""),
    en=dict(
        slug="candidate-follow-up-automation",
        title="Following up with candidates without spending your days on it: what to automate, what to keep human | Rouages IA",
        desc="Candidate follow-ups in recruiting: what an agency can automate without sounding robotic, what should stay human, and the pitfalls to avoid.",
        h1="Following up with candidates without spending your days on it: what to automate, what to keep human",
        lead="Follow-ups are essential in recruiting, and they are often the first tasks to slip when the week gets busy. Here is how to split the work between automation and your team.",
        card="What you can automate in follow-ups without sounding robotic, what should stay human, and the pitfalls to avoid.",
        body="""
<section class="block prose">
  <p>A promising candidate stops replying. Another has been waiting for news since their interview. A client wants to know where their search stands. In a small agency, each recruiter juggles dozens of conversations, and follow-ups often come after the day's emergencies. The result is familiar: lost candidates, and others who leave with a poor impression of your agency.</p>
  <p>Automating follow-ups does not mean sending robotic emails to everyone. It means handing predictable reminders and messages to a system, so your recruiters keep their energy for the conversations that matter.</p>

  <h2>What you can safely automate</h2>
  <ul>
    <li><strong>The internal reminder.</strong> When a candidate has not replied after the delay you choose, the recruiter gets a task or an alert. This is the foundation, and it often fixes the most oversights.</li>
    <li><strong>A short first follow-up.</strong> A brief message, from a template you approved, that mentions the job and the next step. One automatic follow-up, not a sequence.</li>
    <li><strong>Interview confirmations and reminders.</strong> Invitation, reminder the day before, alert to the recruiter if the candidate cancels.</li>
    <li><strong>Closing the loop.</strong> A polite message to candidates who are not retained at the screening stage, instead of silence.</li>
    <li><strong>Status updates.</strong> The file moves to "followed up", "inactive" or "to call" without anyone recording it by hand.</li>
  </ul>

  <h2>What should stay human</h2>
  <ul>
    <li><strong>The second contact.</strong> If the automatic follow-up got no answer, the recruiter calls or writes personally, or decides to close the file.</li>
    <li><strong>Bad news after an interview.</strong> A candidate who took the time to meet your client deserves a personal message.</li>
    <li><strong>Offers and negotiations.</strong> Salary, conditions, counter-offers: no automation here.</li>
    <li><strong>Replies.</strong> As soon as a candidate replies, a person takes over and the sequence stops.</li>
  </ul>

  <h2>So it does not sound robotic</h2>
  <ul>
    <li>Short messages about the real job and the real next step.</li>
    <li>Sent in the recruiter's name, from an address someone reads.</li>
    <li>At normal hours, on weekdays.</li>
    <li>A tone your team wrote and approved, not generic text.</li>
  </ul>

  <h2>Common pitfalls</h2>
  <ul>
    <li><strong>Following up with someone who already replied</strong> by text, phone or LinkedIn. If the reply is not recorded in the tool, the follow-up goes out anyway. You need a simple way to mark "replied".</li>
    <li><strong>Too many follow-ups.</strong> A five-message sequence hurts your reputation more than it helps.</li>
    <li><strong>Templates nobody reviews.</strong> Reread them when your roles or your way of working change.</li>
    <li><strong>Forgetting Law 25.</strong> Candidate information is used for the purposes you collected it for, and files of unsuccessful candidates are not kept indefinitely. See our article <a href="/en/blog/law-25-candidate-resumes">Law 25 and resumes</a>.</li>
  </ul>

  <h2>Start small</h2>
  <p>No need to automate everything at once. Pick one situation, for example the candidate who does not reply after a first contact. Set up the internal reminder and one follow-up, then watch what happens for a few weeks with your own data: how many candidates reply, how many files no longer fall through the cracks. Only then move on to the next one.</p>
  <p>Want to see what this looks like in practice? Our <a href="/en/use-cases">use case on silent candidates</a> describes an example (a demo, not a real client), and our <a href="/en/recruitment-pro-package">Recruitment Pro</a> package covers this kind of automation.</p>
</section>
"""),
))
