"""Chapeaux « réponse d'abord » (audit AEO du 13 décembre 2026).

Les 2 premières phrases sous le H1 répondent directement à la question de la
page, à partir de ce que le corps de la page dit déjà (aucun fait nouveau).
Clé : clé de route -> {"fr": ..., "en": ...}. UPDATED donne la date réelle de
la dernière modification, affichée sur la page et reprise dans le sitemap.
"""

UPDATED = "2026-12-13"

LEADS = {
    # Articles de blog
    "post-cv": {
        "fr": "Pour chaque CV, la Loi 25 demande à votre cabinet d'informer le candidat de l'usage prévu, de ne recueillir que le nécessaire, d'obtenir son consentement avant de transmettre le CV à un client ou de le garder pour un autre mandat, puis de le détruire une fois le mandat terminé. Voici chaque étape, en clair, avec les articles de loi.",
        "en": "For every resume, Law 25 requires your agency to tell the candidate how it will be used, collect only what is necessary, get consent before sending it to a client or keeping it for another search, and destroy it once the search is over. Here is each step in plain language, with the sections of the law.",
    },
    "post-relances": {
        "fr": "On peut automatiser sans risque le rappel interne au recruteur et une première relance courte, écrite à partir d'un modèle que vous avez approuvé. Le deuxième contact, les mauvaises nouvelles après une entrevue et les offres doivent rester humains.",
        "en": "You can safely automate the internal reminder to the recruiter and one short first follow-up, written from a template you approved. The second contact, bad news after an interview and offers should stay human.",
    },
    "post-site-loi25": {
        "fr": "Dès que votre site recueille des renseignements personnels (formulaire, Google Analytics, réservation), la Loi 25 vous demande d'y afficher le titre et les coordonnées du responsable, vos politiques en termes simples et une politique de confidentialité, d'informer au moment de la collecte et de laisser les témoins de suivi désactivés tant que la personne ne les active pas. Voici ces points un par un, sans jargon.",
        "en": "As soon as your website collects personal information (a form, Google Analytics, booking), Law 25 requires you to show the title and contact details of the person in charge, your policies in plain language and a privacy policy, to inform people at collection, and to keep tracking cookies off until the person turns them on. Here they are one by one, without the jargon.",
    },
    "post-lcap": {
        "fr": "Les rappels de rendez-vous, les confirmations et les soumissions demandées peuvent être automatisés sans consentement préalable, tant qu'ils restent informatifs. Dès qu'un message fait la promotion d'une offre, la Loi canadienne anti-pourriel exige un consentement, l'identification de l'expéditeur et un désabonnement traité en 10 jours ouvrables au plus.",
        "en": "Appointment reminders, confirmations and requested quotes can be automated without prior consent, as long as they stay informational. As soon as a message promotes an offer, Canada's anti-spam legislation requires consent, sender identification and an unsubscribe handled within 10 business days at most.",
    },
    "post-loi25-resume": {
        "fr": "La Loi 25 demande à toute PME du Québec de nommer un responsable des renseignements personnels, d'adopter des politiques claires, d'informer les gens au moment de la collecte, d'obtenir un consentement valide, de garder les témoins de suivi désactivés par défaut, de tenir un registre des incidents et de faire une EFVP avant certains projets. Voici ces points un par un, les sanctions, et un exemple de texte de consentement à adapter.",
        "en": "Law 25 requires every Quebec business to name a person in charge of personal information, adopt clear policies, inform people at collection, obtain valid consent, keep tracking cookies off by default, keep an incident register and do a privacy impact assessment before certain projects. Here are those points one by one, the penalties, and a sample consent text to adapt.",
    },
    "post-efvp": {
        "fr": "Une PME doit faire une évaluation des facteurs relatifs à la vie privée (EFVP) avant d'acquérir, de développer ou de refondre un système qui traite des renseignements personnels, et avant de communiquer des renseignements hors du Québec, y compris chez un fournisseur infonuagique. L'EFVP est proportionnée : pour un petit projet, quelques pages suffisent. Voici quand elle est exigée, ce qu'elle contient et un plan en 6 étapes.",
        "en": "A small business must do a privacy impact assessment (PIA) before acquiring, developing or overhauling a system that processes personal information, and before communicating information outside Quebec, including to a cloud provider. The PIA is proportionate: for a small project, a few pages are enough. Here is when it is required, what it contains and a 6-step plan.",
    },
    "post-ia-pme": {
        "fr": "Pour intégrer l'IA dans une PME, commencez par une seule tâche de texte répétitive (rédiger, résumer, classer, extraire), gardez un humain qui approuve avant l'envoi, et faites une évaluation des facteurs relatifs à la vie privée si l'outil traite des renseignements personnels ou les héberge hors Québec. Voici ce que l'IA fait bien, ce qu'elle fait mal et un premier projet en 5 étapes.",
        "en": "To bring AI into a small business, start with one repetitive text task (drafting, summarizing, sorting, extracting), keep a human who approves before anything goes out, and do a privacy impact assessment if the tool processes personal information or hosts it outside Quebec. Here is what AI does well, what it does badly, and a first project in 5 steps.",
    },
    "post-quoi-automatiser": {
        "fr": "Automatisez en premier la tâche qui revient souvent, suit toujours les mêmes étapes, coûte cher quand on l'oublie, part de données déjà rangées quelque part et fait peu de dégâts si l'outil se trompe. Voici ces 5 questions, une grille à remplir avec votre équipe et les pièges à éviter.",
        "en": "Automate first the task that comes up often, always follows the same steps, costs a lot when forgotten, starts from data already stored somewhere, and does little harm if the tool gets it wrong. Here are those 5 questions, a grid to fill in with your team, and the pitfalls to avoid.",
    },
    # Pages secteurs
    "s-cliniques": {
        "fr": "Dans une clinique, on peut automatiser la prise de rendez-vous en ligne, les rappels, la liste d'attente, le formulaire d'accueil avant la visite, les questions fréquentes et le suivi après traitement. Les renseignements de santé sont traités comme sensibles (Loi 25), et les décisions de soins restent aux professionnels.",
        "en": "In a clinic, you can automate online booking, reminders, the waitlist, the intake form before the visit, frequent questions and follow-up after treatment. Health information is treated as sensitive (Law 25), and care decisions stay with the professionals.",
    },
    "s-comptables": {
        "fr": "Dans un cabinet comptable, on peut automatiser la liste de documents propre à chaque client, le dépôt sécurisé, les rappels de pièces manquantes, la lettre de mission avec signature, le statut du dossier et les tâches récurrentes. Votre équipe passe moins de temps à courir après les feuillets et plus de temps sur les dossiers.",
        "en": "In an accounting firm, you can automate each client's document list, secure upload, missing-document reminders, the engagement letter with signature, file status and recurring tasks. Your team spends less time chasing slips and more time on the files.",
    },
    "s-immobilier": {
        "fr": "Pour un courtier immobilier, on peut automatiser l'accusé de réception immédiat des demandes, une qualification de base, la planification des visites, la fiche dans votre CRM, le suivi des acheteurs et le contact avec les anciens clients après la vente. La relation reste à vous; la logistique se fait toute seule.",
        "en": "For a real estate broker, you can automate an immediate acknowledgement of inquiries, basic qualification, showing scheduling, the record in your CRM, buyer follow-up and staying in touch with past clients after the sale. The relationship stays yours; the logistics run on their own.",
    },
    "s-construction": {
        "fr": "Pour un entrepreneur en construction ou en rénovation, on peut automatiser la demande de soumission complète (photos, adresse, délai), la réponse immédiate au client, les visites d'estimation, la relance des soumissions, les nouvelles de chantier et les rappels de paiement. Vous restez sur le chantier pendant que le bureau suit.",
        "en": "For a construction or renovation contractor, you can automate complete quote requests (photos, address, timeline), an immediate reply to the client, estimate visits, quote follow-ups, job updates and payment reminders. You stay on the job site while the office keeps up.",
    },
    "s-commerces": {
        "fr": "Dans un commerce, on peut automatiser les réponses aux questions fréquentes, la confirmation des commandes et du ramassage, les alertes de retour en stock, l'infolettre avec consentement, le lien avec l'inventaire et un rapport de la semaine. Les mêmes questions ne vous prennent plus la journée, et la touche personnelle reste la vôtre.",
        "en": "In a retail shop, you can automate answers to frequent questions, order and pickup confirmations, back-in-stock alerts, a newsletter with consent, the link to your inventory and a weekly report. The same questions no longer eat your day, and the personal touch stays yours.",
    },
}
