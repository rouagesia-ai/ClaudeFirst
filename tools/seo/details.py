# Détails des pages de contenu (22 déc. 2026) : symboles, faits clés, journaux, sommaires, « à lire ensuite ».
# Même langage que la grande lettre de l'accueil : des modules carrés, des coins ronds, un point rouge.
# Aucun chiffre, client ou résultat inventé : les journaux sont des scénarios étiquetés DÉMO / CONCEPT.
import html
import re

# Dessin sur une grille de 7 x 7.
#  # plein   . vide   o point rouge   a b c d coin arrondi (haut gauche, haut droit, bas droit, bas gauche)
#  u v p q demi-carré en diagonale (plein en bas à droite, bas à gauche, haut à droite, haut à gauche)
GLYPHS = {
    "clinique": "..a#b.. ..###.. a#####b ###o### d#####c ..###.. ..d#c..",
    "barres": "o....## .....## ...#### ...#### .###### .###### .######",
    "maison": "....... ..u#v.. .u###v. u#####v .##.##. .##o##. .##.##.",
    "grue": "u#####b ##...#. ##...#. ##...o. ##..... ##..... ###b...",
    "sac": "..a#b.. ..#.#.. ####### ####### ###o### ####### d#####c",
    "personne": "..a#b.. ..###.. ..d#c.. ......o .a###b. a#####b #######",
    "rouage": "..#.#.. .a###b. ###.### .#.o.#. ###.### .d###c. ..#.#..",
    "blocs": "a##.##b ###.### ###.### ...o... ###.### ###.### d##.##c",
    "etiquette": "..u###b .u##### u###### ##o#### p###### .p##### ..p###c",
    "question": ".a###b. a##.##b ....### ...a##c ...##.. ....... ...o...",
    "lettre-r": "#####b. ##..##. ##o.##. #####c. ##.##.. ##..##. ##..##.",
    "etapes": "###.... ###.... .#..... .#..### .d#o### ....### .......",
    "page": "####v.. #####v. ####### #...### ####### #...o.# #######",
    "bulle": "a#####b ####### #.#o#.# ####### d#####c .##.... .#.....",
    "calendrier": ".#...#. a#####b ....... ####### ##o#### ####### d#####c",
    "retour": ".u#.... u#####b p###### .p#..## .....## .o...## .####c.",
    "bouclier": "####### ####### ###o### ####### p#####q .p###q. ..p#q..",
    "tarte": ".a##.#b a###.## ####..o ####... ####### d#####c .d###c.",
    "entonnoir": "####### p#####q .p###q. ..###.. ..###.. ..p##.. ...o...",
    "noeuds": "ab...ab dc...dc .#...#. .##o##. .#...#. ab...ab dc...dc",
    "crochet": "o....u# ....u## ...u##q v.u##q. #v##q.. p##q... .pq....",
    "sablier": "####### p#####q .p###q. ...o... .u###v. u#####v #######",
    "fenetre": "a#####b #o##### ....... #..#### #..#### #..#### d#.###c",
    "fenetre-plus": "a#####b #o##### ....... ####... ####.#. ####### d###.#c",
    "eclair": "...u##. ..u##q. .u##q.. u#####b ..u##q. .u#q... oq.....",
    "puce": ".#.#.#. ####### .#...#. ##.o.## .#...#. ####### .#.#.#.",
    "cloche": "...o... ..a#b.. .a###b. .#####. .#####. ####### ..d#c..",
    "enveloppe": "p#####q v.p#q.u #v...u# ##v.u## ###o### ####### d#####c",
    "crayon": "....u#v ...u### ..u###q .u###q. u###q.. ###q... #q...o.",
}


def glyph(name, cls="gl"):
    cells, dots, red = [], [], ""
    for y, row in enumerate(GLYPHS[name].split()):
        assert len(row) == 7, (name, row)
        for x, ch in enumerate(row):
            if ch == "#":
                cells.append(f"M{x} {y}h1v1h-1z")
            elif ch == "a":
                cells.append(f"M{x} {y+1}a1 1 0 0 1 1-1v1z")
            elif ch == "b":
                cells.append(f"M{x} {y}a1 1 0 0 1 1 1h-1z")
            elif ch == "c":
                cells.append(f"M{x+1} {y}a1 1 0 0 1-1 1v-1z")
            elif ch == "d":
                cells.append(f"M{x+1} {y+1}a1 1 0 0 1-1-1h1z")
            elif ch == "u":
                cells.append(f"M{x+1} {y}v1h-1z")
            elif ch == "v":
                cells.append(f"M{x} {y}l1 1h-1z")
            elif ch == "p":
                cells.append(f"M{x} {y}h1v1z")
            elif ch == "q":
                cells.append(f"M{x} {y}h1l-1 1z")
            elif ch == "o":
                red = f'<circle class="gl-o" cx="{x}.5" cy="{y}.5" r=".36"/>'
            else:
                dots.append(f"M{x}.5 {y}.5h0")
    return (f'<svg class="{cls}" viewBox="-.05 -.05 7.1 7.1" aria-hidden="true" focusable="false">'
            f'<path class="gl-d" d="{"".join(dots)}"/><path class="gl-f" d="{"".join(cells)}"/>{red}</svg>')


# Symbole du haut de page
HERO = {
    "services": "rouage", "recruit": "personne", "agent": "bulle", "pricing": "etiquette", "usecases": "etapes",
    "faq": "question", "about": "lettre-r", "demo": "entonnoir", "waitlist": "sablier", "waitlist-ok": "crochet",
    "r-entrevues": "calendrier", "r-relances": "retour", "r-loi25": "bouclier", "r-rapports": "tarte",
    "sectors": "blocs", "s-cliniques": "clinique", "s-comptables": "barres", "s-immobilier": "maison",
    "s-construction": "grue", "s-commerces": "sac", "demo-n8n": "noeuds", "test-gratuit": "crochet", "blog": "page",
    "p-site": "fenetre", "p-siteauto": "fenetre-plus", "p-recruit": "eclair", "p-suite": "puce",
}

# Symboles des cartes, dans l'ordre d'apparition (mêmes en FR et EN)
CARDS = {
    "services": "enveloppe calendrier retour page barres bulle clinique barres grue maison sac personne",
    "recruit": "entonnoir question retour calendrier cloche tarte",
    "agent": "bulle question calendrier enveloppe personne blocs",
    "r-entrevues": "calendrier enveloppe cloche retour page personne",
    "r-relances": "cloche retour enveloppe crochet",
    "r-loi25": "enveloppe crochet sablier page puce bouclier",
    "r-rapports": "barres question etapes personne",
    "sectors": "clinique barres maison grue sac personne",
    "s-cliniques": "calendrier cloche sablier crayon question retour",
    "s-comptables": "page bouclier cloche crayon barres rouage",
    "s-immobilier": "enveloppe question calendrier page personne retour",
    "s-construction": "crayon enveloppe calendrier retour grue etiquette",
    "s-commerces": "question sac cloche enveloppe blocs tarte",
    "demo-n8n": "enveloppe entonnoir puce barres personne",
}

# Faits clés sous le titre : (valeur, explication)
F_CALL = (("20 minutes", "pour en parler, sans engagement"), ("20 minutes", "to talk it over, no commitment"))
F_START = (("Dès 750 $", "pour une première automatisation"), ("From $750", "for a first automation"))
F_WEEK = (("Environ 1 semaine", "pour livrer cette première automatisation"), ("About 1 week", "to deliver that first automation"))
F_HUMAN = (("Vous décidez", "l'outil prépare, rappelle et classe"), ("You decide", "the tool prepares, reminds and sorts"))
F_TOOLS = (("Vos outils actuels", "on part de ce que vous utilisez déjà"), ("Your current tools", "we start from what you already use"))
F_PRO = (("Dès 2 800 $", "avec le forfait Automatisation Pro"), ("From $2,800", "with the Automation Pro plan"))
F_SUITE = (("Dès 5 500 $", "dans la Suite IA Complète"), ("From $5,500", "in the Complete AI Suite"))
F_LANG = (("Français et anglais", "dans la langue du visiteur"), ("French and English", "in the visitor's language"))
FACTS = {
    "services": (F_START, F_WEEK, F_TOOLS, F_CALL),
    "recruit": (F_PRO, F_TOOLS, F_HUMAN, F_CALL),
    "agent": (F_SUITE, F_LANG, F_HUMAN, F_CALL),
    "pricing": ((("Paiement unique", "sauf l'entretien, au mois et optionnel"), ("One-time payment", "except maintenance, monthly and optional")),
                (("Prix par écrit", "fixé avant tout paiement"), ("Price in writing", "set before any payment")),
                (("À vous", "site et automatisations, une fois payés et livrés"), ("Yours", "website and automations, once paid and delivered")), F_CALL),
    "about": ((("Une personne", "du premier appel à la livraison"), ("One person", "from first call to delivery")),
              (("Au Québec", "et à distance partout ailleurs"), ("In Quebec", "and remotely everywhere else")),
              (("Deux langues", "français et anglais"), ("Two languages", "French and English")),
              (("Prix affichés", "publics, sur la page Forfaits"), ("Posted prices", "public, on the Pricing page"))),
    "r-entrevues": (F_PRO, F_TOOLS, F_HUMAN, F_CALL),
    "r-relances": ((("2 relances", "au maximum, puis on arrête"), ("2 follow-ups", "at most, then we stop")), F_PRO, F_HUMAN, F_CALL),
    "r-rapports": (F_PRO, F_TOOLS, F_HUMAN, F_CALL),
    "sectors": (F_START, F_WEEK, F_TOOLS, F_CALL),
}
for _k in ("s-cliniques", "s-comptables", "s-immobilier", "s-construction", "s-commerces"):
    FACTS[_k] = (F_START, F_WEEK, F_HUMAN, F_CALL)

# Journaux : (moment, ce qui se passe, True si c'est une personne qui agit)
JOURNALS = {
    "services": {
        "fr": ("Une demande, du soir au lendemain", "Exemple d'une entreprise de services qui reçoit une demande après la fermeture.", [
            ("Mardi, 21 h 40", "Un client remplit le formulaire de votre site, avec ses photos et son échéance.", "c"),
            ("21 h 41", "Il reçoit un accusé de réception qui lui dit quand vous allez répondre.", 0),
            ("21 h 41", "La demande est résumée et ajoutée à votre tableau, avec un avis pour vous.", 0),
            ("Mercredi, 8 h 15", "Vous lisez le résumé, vous décidez du prix et vous répondez.", 1),
            ("Lundi suivant", "Pas de réponse à votre prix? Une relance polie part à votre nom.", 0)]),
        "en": ("One request, from evening to next day", "Example of a service business that receives a request after closing.", [
            ("Tuesday, 9:40 pm", "A customer fills out the form on your website, with photos and a deadline.", "c"),
            ("9:41 pm", "They get a confirmation that says when you will reply.", 0),
            ("9:41 pm", "The request is summarized and added to your tracking sheet, with a notice to you.", 0),
            ("Wednesday, 8:15 am", "You read the summary, decide on the price and reply.", 1),
            ("Next Monday", "No answer to your price? A polite follow-up goes out in your name.", 0)])},
    "recruit": {
        "fr": ("Une candidature, étape par étape", "Exemple d'un cabinet qui reçoit un CV pour un mandat ouvert.", [
            ("Lundi, 9 h 05", "Un CV arrive par courriel. La fiche du candidat est créée sous le bon mandat.", 0),
            ("9 h 10", "Le candidat reçoit vos questions : disponibilité, permis, attentes salariales.", 0),
            ("11 h 30", "Le recruteur lit le résumé et décide de le rencontrer ou non.", 1),
            ("Mercredi", "Le candidat choisit une plage. Confirmation, puis rappel la veille.", 0),
            ("Après l'entrevue", "Le recruteur appelle le client pour avoir sa rétroaction.", 1)]),
        "en": ("One application, step by step", "Example of an agency that receives a resume for an open mandate.", [
            ("Monday, 9:05 am", "A resume arrives by email. The candidate's file is created under the right mandate.", 0),
            ("9:10 am", "The candidate gets your questions: availability, licences, salary expectations.", 0),
            ("11:30 am", "The recruiter reads the summary and decides whether to meet them.", 1),
            ("Wednesday", "The candidate picks a time slot. Confirmation, then a reminder the day before.", 0),
            ("After the interview", "The recruiter calls the client for their feedback.", 1)])},
    "agent": {
        "fr": ("Une conversation un dimanche soir", "Exemple d'un candidat qui écrit sur le site d'un cabinet.", [
            ("Dimanche, 20 h 12", "« Le poste à Laval est-il encore ouvert? » L'agent se présente comme un assistant IA et répond à partir de vos postes.", 0),
            ("20 h 14", "Il pose les questions que vous avez choisies : horaire, permis, disponibilité.", 0),
            ("20 h 17", "On lui demande le salaire exact. Ce n'est pas dans vos informations : il le dit et transmet la question.", 0),
            ("20 h 18", "Il propose trois plages libres et réserve un appel lundi.", 0),
            ("Lundi, 8 h 30", "Le recruteur lit le résumé et répond à la question du salaire.", 1)]),
        "en": ("A conversation on a Sunday evening", "Example of a candidate writing on an agency's website.", [
            ("Sunday, 8:12 pm", "“Is the job in Laval still open?” The agent says it is an AI assistant and answers from your job postings.", 0),
            ("8:14 pm", "It asks the questions you chose: schedule, licences, availability.", 0),
            ("8:17 pm", "The candidate asks for the exact salary. It is not in your information: the agent says so and passes the question on.", 0),
            ("8:18 pm", "It offers three open slots and books a call on Monday.", 0),
            ("Monday, 8:30 am", "The recruiter reads the summary and answers the salary question.", 1)])},
    "r-entrevues": {
        "fr": ("Une entrevue, du lien au rappel", "Exemple d'un candidat, d'un recruteur et d'un contremaître à réunir.", [
            ("Lundi", "Le contremaître ouvre trois plages dans son calendrier.", 1),
            ("Lundi, 13 h", "Le candidat reçoit le lien et choisit jeudi, 7 h 30.", "k"),
            ("13 h 01", "Les trois personnes reçoivent l'heure, l'adresse et les noms.", 0),
            ("Mercredi, 16 h", "Un rappel part au candidat. Il confirme en un clic.", 0),
            ("Vendredi", "Le recruteur voit la tâche « demander la rétroaction » et appelle le client.", 1)]),
        "en": ("One interview, from link to reminder", "Example with a candidate, a recruiter and a foreman to bring together.", [
            ("Monday", "The foreman opens three slots in their calendar.", 1),
            ("Monday, 1 pm", "The candidate gets the link and picks Thursday, 7:30 am.", "k"),
            ("1:01 pm", "All three people get the time, the address and the names.", 0),
            ("Wednesday, 4 pm", "A reminder goes to the candidate. They confirm in one click.", 0),
            ("Friday", "The recruiter sees the “ask for feedback” task and calls the client.", 1)])},
    "r-relances": {
        "fr": ("Un candidat silencieux, sur huit jours", "Exemple d'une séquence courte, avec un arrêt dès qu'il répond.", [
            ("Jour 0", "Le recruteur écrit au candidat pour lui présenter le poste.", 1),
            ("Jour 3", "Pas de réponse. Une première relance courte part, avec vos mots.", 0),
            ("Jour 7", "Toujours rien. Une deuxième et dernière relance part.", 0),
            ("Jour 8", "Le candidat répond. La séquence s'arrête tout de suite.", "k"),
            ("Jour 8", "Le recruteur reçoit l'avis et reprend la conversation.", 1)]),
        "en": ("A silent candidate, over eight days", "Example of a short sequence that stops as soon as they reply.", [
            ("Day 0", "The recruiter writes to the candidate about the job.", 1),
            ("Day 3", "No reply. A first short follow-up goes out, in your words.", 0),
            ("Day 7", "Still nothing. A second and last follow-up goes out.", 0),
            ("Day 8", "The candidate replies. The sequence stops right away.", "k"),
            ("Day 8", "The recruiter is notified and picks up the conversation.", 1)])},
    "s-cliniques": {
        "fr": ("Une plage annulée, puis reprise", "Exemple d'une clinique de physiothérapie avec une liste d'attente.", [
            ("Lundi, 10 h", "Un nouveau patient réserve en ligne et reçoit le formulaire d'accueil.", "p"),
            ("Mercredi, 9 h", "Le rappel part : date, heure et lieu, aucun détail clinique.", 0),
            ("9 h 20", "Le patient annule avec le lien. La plage se libère.", "p"),
            ("9 h 21", "Les personnes en attente sont avisées. La première qui confirme l'obtient.", 0),
            ("Vendredi", "Le physiothérapeute accueille le patient et décide de la suite.", 1)]),
        "en": ("A cancelled slot, then filled", "Example of a physiotherapy clinic with a waiting list.", [
            ("Monday, 10 am", "A new patient books online and gets the intake form.", "p"),
            ("Wednesday, 9 am", "The reminder goes out: date, time and place, no clinical details.", 0),
            ("9:20 am", "The patient cancels with the link. The slot opens up.", "p"),
            ("9:21 am", "People on the waiting list are notified. The first to confirm gets it.", 0),
            ("Friday", "The physiotherapist sees the patient and decides what comes next.", 1)])},
    "s-comptables": {
        "fr": ("Un dossier d'impôts, de février à avril", "Exemple d'un cabinet de trois comptables.", [
            ("Février", "Chaque client reçoit sa liste de documents et un lien de dépôt.", 0),
            ("Mi-mars", "Un client dépose quatre pièces sur six. Sa liste se met à jour.", "c"),
            ("Trois semaines avant", "Il reçoit un rappel qui nomme les deux pièces manquantes.", 0),
            ("Le lendemain", "Le dossier complet passe dans la colonne « prêt à préparer ».", 0),
            ("Avril", "Le comptable vérifie les pièces et prépare la déclaration.", 1)]),
        "en": ("One tax file, from February to April", "Example of a firm with three accountants.", [
            ("February", "Each client gets their document list and an upload link.", 0),
            ("Mid-March", "A client uploads four documents out of six. Their list updates.", "c"),
            ("Three weeks before", "They get a reminder that names the two missing documents.", 0),
            ("The next day", "The complete file moves to the “ready to prepare” column.", 0),
            ("April", "The accountant checks the documents and prepares the return.", 1)])},
    "s-immobilier": {
        "fr": ("Une demande un samedi soir", "Exemple d'une courtière avec une adjointe à temps partiel.", [
            ("Samedi, 20 h 30", "Une personne écrit au sujet d'une propriété.", "c"),
            ("20 h 31", "Elle reçoit la fiche et un lien pour proposer une visite.", 0),
            ("20 h 45", "Elle indique son délai d'achat et choisit dimanche, 14 h.", "c"),
            ("20 h 46", "La demande s'inscrit dans le CRM, avec ses réponses.", 0),
            ("Dimanche, 9 h", "La courtière confirme la visite et prépare ses questions.", 1)]),
        "en": ("A request on a Saturday evening", "Example of a broker with a part-time assistant.", [
            ("Saturday, 8:30 pm", "Someone writes about a property.", "c"),
            ("8:31 pm", "They get the listing and a link to suggest a visit.", 0),
            ("8:45 pm", "They share their buying timeline and pick Sunday, 2 pm.", "c"),
            ("8:46 pm", "The request is logged in the CRM, with their answers.", 0),
            ("Sunday, 9 am", "The broker confirms the visit and prepares their questions.", 1)])},
    "s-construction": {
        "fr": ("Une soumission, de la photo à l'appel", "Exemple d'un entrepreneur en rénovation de salles de bain.", [
            ("Jeudi, 12 h 10", "Une demande arrive avec trois photos et un code postal.", "c"),
            ("12 h 11", "Le secteur est bon : le client reçoit des plages de visite.", 0),
            ("Samedi, 10 h", "L'entrepreneur visite, mesure et fixe son prix.", 1),
            ("Lundi", "La soumission part. Le suivi démarre.", 0),
            ("Une semaine plus tard", "Sans réponse, une tâche « appeler » apparaît dans son téléphone.", 0)]),
        "en": ("One quote, from photo to phone call", "Example of a bathroom renovation contractor.", [
            ("Thursday, 12:10 pm", "A request comes in with three photos and a postal code.", "c"),
            ("12:11 pm", "The area is right: the customer gets time slots for a visit.", 0),
            ("Saturday, 10 am", "The contractor visits, measures and sets the price.", 1),
            ("Monday", "The quote goes out. Tracking starts.", 0),
            ("One week later", "No reply: a “call” task shows up on their phone.", 0)])},
    "s-commerces": {
        "fr": ("Une mise au point de vélo", "Exemple d'une boutique avec un atelier.", [
            ("Lundi, 22 h", "Un client demande le délai de l'atelier. Il a sa réponse tout de suite, tirée de vos informations.", "c"),
            ("22 h 03", "Il réserve sa mise au point pour jeudi.", "c"),
            ("Jeudi, 15 h", "Le mécanicien termine et coche « prêt ».", 1),
            ("15 h 01", "Le client reçoit un texto : son vélo l'attend.", 0),
            ("À la caisse", "L'infolettre est proposée, case non cochée. Il choisit.", 0)]),
        "en": ("One bike tune-up", "Example of a shop with a repair area.", [
            ("Monday, 10 pm", "A customer asks about repair wait times. They get an answer right away, taken from your information.", "c"),
            ("10:03 pm", "They book their tune-up for Thursday.", "c"),
            ("Thursday, 3 pm", "The mechanic finishes and checks “ready”.", 1),
            ("3:01 pm", "The customer gets a text: the bike is waiting.", 0),
            ("At checkout", "The newsletter is offered, box unchecked. They choose.", 0)])},
}
# Les forfaits reprennent un journal existant ou le leur
JOURNALS["p-recruit"] = JOURNALS["services"]
JOURNALS["p-suite"] = JOURNALS["agent"]
JOURNALS["p-site"] = {
    "fr": ("De l'appel à la mise en ligne", "Exemple d'un site vitrine de cinq pages, livré en 5 à 10 jours ouvrables.", [
        ("L'appel", "Vous expliquez votre entreprise, vos clients et ce que le site doit faire.", "v"),
        ("La proposition", "Vous recevez les pages prévues, le délai et le prix exact, par écrit.", "n"),
        ("La première version", "Vous voyez le site sur un lien privé, sur téléphone et sur ordinateur.", "n"),
        ("Vos commentaires", "Vous dites ce qui doit changer. On ajuste.", "v"),
        ("La mise en ligne", "Le site est publié. Les ajustements mineurs sont inclus pendant 30 jours.", "n")]),
    "en": ("From first call to launch", "Example of a five-page website, delivered in 5 to 10 business days.", [
        ("The call", "You explain your business, your customers and what the website should do.", "v"),
        ("The proposal", "You get the planned pages, the timeline and the exact price, in writing.", "n"),
        ("The first version", "You see the website on a private link, on phone and computer.", "n"),
        ("Your comments", "You say what needs to change. We adjust.", "v"),
        ("The launch", "The website goes live. Minor adjustments are included for 30 days.", "n")])}
JOURNALS["p-siteauto"] = {
    "fr": ("Une réservation, sans appel manqué", "Exemple d'un site relié à votre calendrier et à votre courriel.", [
        ("Mercredi, 19 h 20", "Un visiteur lit votre page de services et choisit une plage libre.", "c"),
        ("19 h 21", "Il reçoit la confirmation. Votre calendrier se met à jour.", 0),
        ("La veille", "Un rappel part, avec un lien pour déplacer ou annuler.", 0),
        ("Le jour même", "Vous rencontrez le client.", 1),
        ("Après", "Un message de suivi part, avec le texte que vous avez approuvé.", 0)]),
    "en": ("One booking, no missed call", "Example of a website linked to your calendar and email.", [
        ("Wednesday, 7:20 pm", "A visitor reads your services page and picks an open slot.", "c"),
        ("7:21 pm", "They get the confirmation. Your calendar updates.", 0),
        ("The day before", "A reminder goes out, with a link to move or cancel.", 0),
        ("The day itself", "You meet the customer.", 1),
        ("Afterwards", "A follow-up message goes out, with the text you approved.", 0)])}

WHO = {"fr": {0: "Automatique", 1: "Votre équipe", "c": "Le client", "k": "Le candidat", "p": "Le patient", "v": "Vous", "n": "Rouages IA"},
       "en": {0: "Automatic", 1: "Your team", "c": "The customer", "k": "The candidate", "p": "The patient", "v": "You", "n": "Rouages IA"}}
T = {
    "fr": dict(demo="DÉMO / CONCEPT", note="Scénario illustratif, pas un client réel.",
               next="Pour continuer", toc="Dans cet article", min="min de lecture", faqs=("Travailler ensemble", "Technique et données", "Prix et délais")),
    "en": dict(demo="DEMO / CONCEPT", note="Illustrative scenario, not a real client.",
               next="Keep reading", toc="In this article", min="min read", faqs=("Working together", "Tech and data", "Prices and timelines")),
}

# « Pour continuer » : trois pages liées
NEXT = {
    "services": ("usecases", "sectors", "pricing"), "recruit": ("r-relances", "r-entrevues", "demo"),
    "agent": ("recruit", "p-suite", "demo"), "pricing": ("machines", "test-gratuit", "faq"),
    "usecases": ("demo", "sectors", "test-gratuit"), "faq": ("pricing", "about", "test-gratuit"),
    "about": ("services", "usecases", "blog"), "demo": ("recruit", "demo-n8n", "usecases"),
    "demo-n8n": ("services", "demo", "usecases"), "sectors": ("usecases", "test-gratuit", "pricing"),
    "r-entrevues": ("r-relances", "r-rapports", "p-recruit"), "r-relances": ("r-entrevues", "r-loi25", "p-recruit"),
    "r-loi25": ("r-relances", "r-rapports", "blog"), "r-rapports": ("r-entrevues", "r-relances", "p-recruit"),
    "s-cliniques": ("s-comptables", "usecases", "p-siteauto"), "s-comptables": ("s-cliniques", "usecases", "p-recruit"),
    "s-immobilier": ("s-construction", "usecases", "p-siteauto"), "s-construction": ("s-immobilier", "usecases", "p-recruit"),
    "s-commerces": ("s-cliniques", "usecases", "p-siteauto"), "waitlist": ("test-gratuit", "machines", "pricing"),
    "test-gratuit": ("machines", "usecases", "pricing"),
}
LINK = {
    "services": ("Services", "Ce qu'on automatise dans une PME", "Services", "What we automate in a small business"),
    "sectors": ("Secteurs", "Cliniques, comptables, construction et plus", "Industries", "Clinics, accountants, construction and more"),
    "pricing": ("Forfaits et prix", "Les prix de départ et ce qui est inclus", "Plans and pricing", "Starting prices and what is included"),
    "usecases": ("Cas d'usage", "Sept concepts expliqués étape par étape", "Use cases", "Seven concepts explained step by step"),
    "faq": ("Questions fréquentes", "Délais, propriété, données, paiement", "FAQ", "Timelines, ownership, data, payment"),
    "about": ("À propos", "Qui est derrière et comment on travaille", "About", "Who is behind it and how we work"),
    "blog": ("Blog", "Loi 25, relances, IA : des guides concrets", "Blog", "Law 25, follow-ups, AI: practical guides"),
    "demo": ("Démo de tri de CV", "Réglez les critères et essayez vous-même", "Resume screening demo", "Set the criteria and try it yourself"),
    "demo-n8n": ("Démo n8n", "Un flux complet, vu de l'intérieur", "n8n demo", "A complete workflow, seen from the inside"),
    "test-gratuit": ("Test gratuit", "Sept questions, deux minutes, rien n'est envoyé", "Free check", "Seven questions, two minutes, nothing is sent"),
    "machines": ("Machines à prix fixe", "Quatre automatisations, prix affichés d'avance", "Fixed-price machines", "Four automations, prices posted up front"),
    "recruit": ("Cabinets de recrutement", "Vue d'ensemble des automatisations", "Recruitment agencies", "Overview of the automations"),
    "r-entrevues": ("Planification d'entrevues", "Du lien de réservation au rappel", "Interview scheduling", "From booking link to reminder"),
    "r-relances": ("Relances de candidats", "Deux messages au plus, puis on arrête", "Candidate follow-ups", "Two messages at most, then we stop"),
    "r-loi25": ("Loi 25 au quotidien", "Les gestes répétitifs, automatisés", "Law 25 day to day", "The repetitive steps, automated"),
    "r-rapports": ("Rapports aux clients", "Où en est chaque mandat, chaque semaine", "Client reports", "Where each mandate stands, every week"),
    "s-cliniques": ("Cliniques", "Rendez-vous, rappels et liste d'attente", "Clinics", "Appointments, reminders and waiting list"),
    "s-comptables": ("Cabinets comptables", "Documents manquants et suivi des dossiers", "Accounting firms", "Missing documents and file tracking"),
    "s-immobilier": ("Courtiers immobiliers", "Demandes, visites et suivi des acheteurs", "Real estate brokers", "Requests, visits and buyer follow-up"),
    "s-construction": ("Construction et rénovation", "Soumissions, visites et relances", "Construction and renovation", "Quotes, visits and follow-ups"),
    "p-siteauto": ("Forfait Site + Automatisation", "Un site relié à votre calendrier, dès 3 200 $", "Website + Automation plan", "A website linked to your calendar, from $3,200"),
    "p-recruit": ("Forfait Automatisation Pro", "Suivi, relances et tri des demandes, dès 2 800 $", "Automation Pro plan", "Tracking, follow-ups and sorting, from $2,800"),
    "p-suite": ("Suite IA Complète", "Plusieurs automatisations et un agent, dès 5 500 $", "Complete AI Suite", "Several automations and an agent, from $5,500"),
}
LINK_GLYPH = dict(HERO, machines="blocs")

# Symboles des articles, selon le sujet de l'adresse
POST_GLYPH = (("efvp", "bouclier"), ("loi-25-site", "fenetre"), ("loi-25-cv", "personne"), ("ia-tri", "entonnoir"), ("resume", "bouclier"),
              ("pourriel", "enveloppe"), ("relancer", "retour"), ("quoi-automatiser", "rouage"), ("integrer-ia", "puce"))

e = lambda t: html.escape(t, quote=False)


def post_glyph(slug):
    return next((g for k, g in POST_GLYPH if k in slug), "page")


def hero(name):
    """Le symbole en personnage de craie (série « Le quotidIAn »), rendu d'avance en 3D."""
    return f'\n  <div class="ph-art"><img src="/assets/theme/quotidian/g-{name}.webp?v=1" alt="" width="640" height="640"></div>'


def facts(key, lang):
    if key not in FACTS:
        return ""
    i = 0 if lang == "fr" else 1
    return ('\n<ul class="facts">' + "".join(f"<li><strong>{e(f[i][0])}</strong><span>{e(f[i][1])}</span></li>" for f in FACTS[key]) + "</ul>")


def journal(key, lang):
    if key not in JOURNALS:
        return ""
    t, (h, intro, rows) = T[lang], JOURNALS[key][lang]
    li = "".join(f'<li{" class=\"is-you\"" if w in (1, "v") else ""}><span class="jr-t">{e(a)}</span><p>{e(b)}</p>'
                 f'<span class="jr-w">{WHO[lang][w]}</span></li>' for a, b, w in rows)
    return (f'\n<section class="block journal">\n  <div class="jr-head"><h2>{e(h)}</h2><p>{e(intro)}</p>'
            f'<span class="tag-demo">{t["demo"]}</span></div>\n  <ol class="jr">{li}</ol>\n  <p class="jr-note">{e(t["note"])}</p>\n</section>')


def journal_bilingual(key):
    """Pour les forfaits : le texte FR avec sa traduction dans data-en (build.py en tire la page EN)."""
    a = lambda s: html.escape(s, quote=True)
    d = lambda tag, cls, fr, en: f'<{tag}{f" class=\"{cls}\"" if cls else ""} data-fr="{a(fr)}" data-en="{a(en)}">{e(fr)}</{tag}>'
    f, n = JOURNALS[key]["fr"], JOURNALS[key]["en"]
    li = "".join(f'<li{" class=\"is-you\"" if r[2] in (1, "v") else ""}>' + d("span", "jr-t", r[0], q[0]) + d("p", "", r[1], q[1])
                 + d("span", "jr-w", *(WHO[l][r[2]] for l in ("fr", "en"))) + "</li>" for r, q in zip(f[2], n[2]))
    return ('<section class="journal">\n  <div class="jr-head">' + d("h2", "", f[0], n[0]) + d("p", "", f[1], n[1])
            + d("span", "tag-demo", T["fr"]["demo"], T["en"]["demo"]) + f'</div>\n  <ol class="jr">{li}</ol>\n  '
            + d("p", "jr-note", T["fr"]["note"], T["en"]["note"]) + "\n</section>")


def cards(key, body):
    names = iter(CARDS.get(key, "").split())

    def sub(m):
        g = next(names, None)
        return f'<div class="card">{glyph(g)}' if g else m.group(0)
    return re.sub(r'<div class="card">(?:<span class="num">\d+</span>)?', sub, body)


def related(items):
    """items : (adresse, titre, description, symbole)"""
    return "".join(f'<li><a href="{h}">{glyph(g)}<strong>{e(t)}</strong><span>{e(d)}</span></a></li>' for h, t, d, g in items)


def next_block(key, lang, r):
    if key not in NEXT:
        return ""
    o = 0 if lang == "fr" else 2
    items = [(r(k, lang), LINK[k][o], LINK[k][o + 1], LINK_GLYPH[k]) for k in NEXT[key]]
    return f'\n<section class="block next"><h2>{T[lang]["next"]}</h2><ul class="next-list">{related(items)}</ul></section>'


def insert_journal(key, body, lang):
    """Le journal suit la première section de la page."""
    j = journal(key, lang)
    if not j:
        return body
    i = body.index("</section>") + len("</section>")
    return body[:i] + j + body[i:]


FAQ_GROUPS = ((0, 1, 10, 12), (2, 3, 6, 11), (4, 5, 7, 8, 9))


def faq_grouped(items, lang):
    assert sorted(sum(FAQ_GROUPS, ())) == list(range(len(items)))
    out = []
    for h, g in zip(T[lang]["faqs"], FAQ_GROUPS):
        q = "".join(f"<details><summary>{e(items[i][0])}</summary><p>{e(items[i][1])}</p></details>\n" for i in g)
        out.append(f'<section class="block faq">\n<h2>{h}</h2>{q}</section>')
    return "\n".join(out)


def minutes(body):
    return max(1, round(len(re.sub(r"<[^>]+>", " ", body).split()) / 200))


def toc(body, lang):
    """Ajoute un repère à chaque titre et rend le sommaire."""
    found = []

    def sub(m):
        found.append(re.sub(r"<[^>]+>", "", m.group(2)))
        return f'<h2 id="s{len(found)}"{m.group(1)}>{m.group(2)}</h2>'
    body = re.sub(r"<h2(?![^>]*\bid=)([^>]*)>(.*?)</h2>", sub, body, flags=re.S)
    li = "".join(f'<li><a href="#s{i}">{t}</a></li>' for i, t in enumerate(found, 1))
    nav = f'<nav class="toc" aria-label="{T[lang]["toc"]}"><p>{T[lang]["toc"]}</p><ol>{li}</ol></nav>' if len(found) > 1 else ""
    return body, nav
