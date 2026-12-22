"""Machines à prix fixe : boutique (/machines/) et une page par machine.

Dessins 2D d'Echo : assets/machines/2d/, préparés par machines_images.py. Tant qu'un
dessin manque, sa place reste en couleur avec la mention « Dessin en cours » :
ne pas publier dans cet état.
L'Usine (haut de la boutique) : assets/machines/usine/ + usine_zones.json, affichée
seulement quand USINE est à True (en attente de sa version 2D).
"""
import html
import json
import os
import re

SITE = os.path.join(os.path.dirname(__file__), "..", "..", "rouages-ia-deploy-netlify 4")
CAL = "https://cal.com/rouagesia/appel-decouverte"
IMG_V = "1"
USINE = False

M = {
    "bilan": dict(
        key="m-bilan", who={"fr": "L'Inspecteur", "en": "The Inspector"}, num=1, hook={"fr": "Il regarde tout. Il vous dit par où commencer.", "en": "He looks at everything. He tells you where to start."}, order="Bilan IA", price={"fr": "195 $", "en": "$195"},
        name={"fr": "Bilan IA", "en": "AI Review"},
        url={"fr": "/machines/bilan-ia", "en": "/en/machines/ai-review"},
        tag={"fr": "Savoir quoi automatiser en premier", "en": "Know what to automate first"},
        title={"fr": "Bilan IA, 195 $ : savoir quoi automatiser en premier | Rouages IA",
               "en": "AI Review, $195: know what to automate first | Rouages IA"},
        desc={"fr": "Séance de 45 min, rapport écrit en 5 jours ouvrables et revue de 30 min. 195 $ prix fixe, crédité si vous nous confiez un mandat dans les 30 jours.",
              "en": "45-min session, written report within 5 business days and a 30-min review. $195 fixed price, credited if you hire us within 30 days."},
        lead={"fr": "On passe votre semaine de travail en revue avec vous. Vous recevez ensuite un rapport des tâches qui valent la peine d'être automatisées, avec les outils que vous avez déjà.",
              "en": "We go through your work week with you. Then you get a report of the tasks worth automating in your business, using the tools you already have."},
        steps={"fr": [("Avant", "3 questions par courriel : ce qui vous fait perdre du temps, vos logiciels, ce qui vous fâche."),
                      ("La séance", "45 minutes ensemble sur votre semaine, tâche par tâche, en visio ou en personne à Québec."),
                      ("Le rapport", "En 5 jours ouvrables : 3 à 5 recommandations classées, puis une revue de 30 min ensemble.")],
               "en": [("Before", "3 questions by email: what wastes your time, your software, what annoys you most."),
                      ("The session", "45 minutes together on your week, task by task, by video or in person in Quebec City."),
                      ("The report", "Within 5 business days: 3 to 5 ranked recommendations, then a 30-min review together.")]},
        incl={"fr": ["3 questions par courriel avant la séance", "Séance de 45 min (visio, ou en personne à Québec)", "Rapport écrit en 5 jours ouvrables : 3 à 5 recommandations classées", "Revue du rapport ensemble, 30 min", "Le rapport est à vous : réalisez-le avec nous, seul ou avec quelqu'un d'autre"],
              "en": ["3 questions by email before the session", "45-min session (video, or in person in Quebec City)", "Written report within 5 business days: 3 to 5 ranked recommendations", "30-min review of the report together", "The report is yours: carry it out with us, on your own or with someone else"]},
        excl={"fr": ["L'installation des automatisations", "Un avis juridique (on indique les précautions Loi 25, sans plus)", "Des chiffres d'économie inventés : les temps viennent de vous"],
              "en": ["Installing the automations", "Legal advice (we flag Law 25 precautions, nothing more)", "Made-up savings figures: the times come from you"]},
        note={"fr": "<strong>Crédité au complet</strong> si vous nous confiez un mandat dans les 30 jours. Paiement avant la séance. Séances à partir de janvier.",
              "en": "<strong>Fully credited</strong> if you hire us for a project within 30 days. Payment before the session. Sessions from January."},
        demo_h={"fr": "Un extrait de rapport", "en": "A report excerpt"},
        demo_p={"fr": "Voici à quoi ressemble un Bilan IA, pour une entreprise fictive.", "en": "Here is what an AI Review looks like, for a fictional business."},
    ),
    "demandes": dict(
        key="m-demandes", who={"fr": "Le Standardiste", "en": "The Switchboard Operator"}, num=3, hook={"fr": "Tout arrive au même endroit. Rien ne tombe à côté.", "en": "Everything lands in one place. Nothing falls through."}, order="Aucune demande oubliée", price={"fr": "750 $", "en": "$750"},
        name={"fr": "Aucune demande oubliée", "en": "No request forgotten"},
        url={"fr": "/machines/aucune-demande-oubliee", "en": "/en/machines/no-request-forgotten"},
        tag={"fr": "Répond à chaque demande tout de suite", "en": "Replies to every request right away"},
        title={"fr": "Aucune demande oubliée, 750 $ : réponse immédiate aux demandes | Rouages IA",
               "en": "No request forgotten, $750: instant reply to every request | Rouages IA"},
        desc={"fr": "Réponse immédiate à chaque demande, une seule liste, une alerte et un rappel après 2 jours ouvrables. 750 $ prix fixe, installée en 7 jours.",
              "en": "Instant reply to every request, one list, an alert and a reminder after 2 business days. $750 fixed price, installed in 7 days."},
        lead={"fr": "Un client vous écrit pendant que vous êtes sur un chantier ou avec quelqu'un. La machine lui répond tout de suite, note sa demande dans une seule liste et vous avertit. Si personne n'a fait de suivi après 2 jours ouvrables, vous recevez un rappel.",
              "en": "A customer writes while you're on a job or with someone. The machine replies right away, logs the request in a single list and alerts you. If nobody has followed up after 2 business days, you get a reminder."},
        steps={"fr": [("La demande arrive", "Par le formulaire de votre site ou dans votre boîte courriel."),
                      ("Réponse et liste", "Le client reçoit dans la minute un courriel à votre nom. La demande s'inscrit dans votre liste."),
                      ("Vous êtes averti", "Une alerte à chaque demande, et un rappel si personne n'a fait de suivi après 2 jours ouvrables.")],
               "en": [("A request comes in", "Through your website form or in your inbox."),
                      ("Reply and list", "The customer gets an email in your name within a minute. The request goes into your list."),
                      ("You get alerted", "An alert for every request, and a reminder if nobody followed up after 2 business days.")]},
        incl={"fr": ["1 source de demandes : le formulaire de votre site ou une boîte courriel", "Réponse immédiate à votre nom, avec votre lien de rendez-vous si vous en avez un", "Liste des demandes dans Google Sheets ou Excel en ligne", "Alerte par courriel à chaque nouvelle demande", "Rappel après 2 jours ouvrables sans suivi", "Gmail / Google Workspace ou Outlook / Microsoft 365", "Textes rédigés avec vous, en français", "30 min de formation, un guide d'une page, ajustements gratuits pendant 30 jours"],
              "en": ["1 source of requests: your website form or one inbox", "Instant reply in your name, with your booking link if you have one", "Request list in Google Sheets or Excel online", "Email alert for every new request", "Reminder after 2 business days without follow-up", "Gmail / Google Workspace or Outlook / Microsoft 365", "Texts written with you, in French or English", "30-min training, a one-page guide, free adjustments for 30 days"]},
        excl={"fr": ["Refaire votre site web", "Brancher un CRM ou un logiciel métier (devis séparé)", "Des réponses rédigées par l'IA à chaque client", "Une 2e source de demandes"],
              "en": ["Rebuilding your website", "Connecting a CRM or industry software (separate quote)", "AI-written replies to each customer", "A second source of requests"]},
        note={"fr": "Installée en 7 jours après la réception des accès et du 1er versement (50 % au départ, 50 % à la livraison). Disponible dès janvier.",
              "en": "Installed within 7 days of receiving access and the first payment (50% upfront, 50% on delivery). Available from January."},
        demo_h={"fr": "Essayez-la", "en": "Try it"},
        demo_p={"fr": "Envoyez une fausse demande et regardez ce qui se passe.", "en": "Send a fake request and watch what happens."},
    ),
    "relances": dict(
        key="m-relances", who={"fr": "Le Revenant", "en": "The Revenant"}, num=2, hook={"fr": "Votre client a dit qu'il revenait. Lui, il y retourne.", "en": "Your customer said he'd get back to you. He goes back."}, order="Je vous reviens", price={"fr": "750 $", "en": "$750"},
        name={"fr": "Je vous reviens", "en": "I'll get back to you"},
        url={"fr": "/machines/je-vous-reviens", "en": "/en/machines/ill-get-back-to-you"},
        tag={"fr": "Relance vos soumissions sans réponse", "en": "Follows up on your unanswered quotes"},
        title={"fr": "Je vous reviens, 750 $ : relancer les soumissions sans réponse | Rouages IA",
               "en": "I'll get back to you, $750: follow up on unanswered quotes | Rouages IA"},
        desc={"fr": "Après 2 jours ouvrables sans réponse, la machine prépare une relance polie et attend votre approbation. 750 $ prix fixe, installée en 7 jours.",
              "en": "After 2 business days without a reply, the machine drafts a polite follow-up and waits for your approval. $750 fixed price, installed in 7 days."},
        lead={"fr": "Vous avez envoyé une soumission et le client ne répond pas. Après 2 jours ouvrables, la machine prépare une relance polie et vous demande votre accord. Vous approuvez d'un clic, elle l'envoie et note « relancé » dans votre liste.",
              "en": "You sent a quote and the customer went quiet. After 2 business days, the machine drafts a polite follow-up and asks for your OK. You approve with one click, it sends it and marks “followed up” in your list."},
        steps={"fr": [("Vous envoyez la soumission", "Elle est notée dans votre liste, avec la date d'envoi."),
                      ("2 jours ouvrables plus tard", "Pas de réponse notée? La machine prépare la relance et vous l'envoie pour approbation."),
                      ("Vous approuvez", "Un clic, la relance part. Quand vous notez que le client a répondu, elle arrête.")],
               "en": [("You send the quote", "It goes into your list with the date it was sent."),
                      ("2 business days later", "No reply marked? The machine drafts the follow-up and sends it to you for approval."),
                      ("You approve", "One click and it goes out. Once you mark that the customer replied, it stops.")]},
        incl={"fr": ["Votre liste de soumissions dans Google Sheets ou Excel en ligne", "1 relance, 2 jours ouvrables après l'envoi de la soumission", "Rien ne part sans votre approbation", "Quand vous notez qu'un client a répondu, la machine arrête de le relancer", "Gmail / Google Workspace ou Outlook / Microsoft 365", "Texte de relance rédigé avec vous, en français", "30 min de formation, un guide d'une page, ajustements gratuits pendant 30 jours"],
              "en": ["Your quote list in Google Sheets or Excel online", "1 follow-up, 2 business days after the quote was sent", "Nothing goes out without your approval", "Once you mark that a customer replied, the machine stops following up", "Gmail / Google Workspace or Outlook / Microsoft 365", "Follow-up text written with you", "30-min training, a one-page guide, free adjustments for 30 days"]},
        excl={"fr": ["La lecture automatique des réponses de vos clients (vous la notez dans la liste)", "Plus d'une relance par soumission", "Brancher un CRM ou un logiciel de soumission (devis séparé)", "Des relances rédigées par l'IA"],
              "en": ["Automatically reading your customers' replies (you mark them in the list)", "More than one follow-up per quote", "Connecting a CRM or quoting software (separate quote)", "AI-written follow-ups"]},
        note={"fr": "Installée en 7 jours après la réception des accès et du 1er versement (50 % au départ, 50 % à la livraison). Disponible dès janvier.",
              "en": "Installed within 7 days of receiving access and the first payment (50% upfront, 50% on delivery). Available from January."},
        demo_h={"fr": "Essayez-la", "en": "Try it"},
        demo_p={"fr": "Faites avancer le temps, puis approuvez la relance.", "en": "Move time forward, then approve the follow-up."},
    ),
    "entretien": dict(
        key="m-entretien", order="Entretien mensuel", price={"fr": "150 $/mois", "en": "$150/mo"},
        name={"fr": "Entretien mensuel", "en": "Monthly maintenance"},
        who={"fr": "Le Soudeur", "en": "The Welder"}, num=4,
        hook={"fr": "Il passe avant que ça grince.", "en": "He drops by before it squeaks."},
        url={"fr": "/machines/entretien-mensuel", "en": "/en/machines/monthly-maintenance"},
        tag={"fr": "Garde votre machine en marche", "en": "Keeps your machine running"},
        title={"fr": "Entretien mensuel, 150 $/mois : votre machine surveillée | Rouages IA",
               "en": "Monthly maintenance, $150/mo: your machine monitored | Rouages IA"},
        desc={"fr": "Pour une machine installée par Rouages IA : surveillance, réparation si un outil change ou bloque, petits ajustements. 150 $ par mois, sans engagement.",
              "en": "For a machine installed by Rouages IA: monitoring, fixes if a tool changes or breaks, small adjustments. $150 a month, no commitment."},
        lead={"fr": "Les outils changent : Google modifie un réglage, un mot de passe expire, un formulaire bouge. Chaque mois, on vérifie que votre machine tourne, on la répare si quelque chose bloque et on fait les petits ajustements.",
              "en": "Tools change: Google tweaks a setting, a password expires, a form moves. Every month we check that your machine runs, fix it if something breaks and make small adjustments."},
        steps={"fr": [("On surveille", "On vérifie chaque mois que votre machine tourne et que rien n'est resté coincé."),
                      ("On répare", "Si un outil change ou bloque, on corrige, sans vous facturer en plus."),
                      ("On ajuste", "Un texte à changer, une adresse à ajouter : les petits ajustements sont compris.")],
               "en": [("We monitor", "Every month we check that your machine runs and that nothing got stuck."),
                      ("We fix", "If a tool changes or breaks, we fix it at no extra charge."),
                      ("We adjust", "A text to change, an address to add: small adjustments are included.")]},
        incl={"fr": ["Pour une machine installée par Rouages IA", "Vérification chaque mois", "Réparation si un outil change ou bloque", "Petits ajustements (un texte, une adresse, un délai)", "Sans engagement : vous arrêtez quand vous voulez"],
              "en": ["For one machine installed by Rouages IA", "Monthly check", "Fixes if a tool changes or breaks", "Small adjustments (a text, an address, a delay)", "No commitment: stop anytime"]},
        excl={"fr": ["Une nouvelle machine ou une nouvelle fonction (devis séparé)", "Les automatisations installées par quelqu'un d'autre", "Les frais de vos propres outils (Google, Microsoft, etc.)"],
              "en": ["A new machine or a new feature (separate quote)", "Automations installed by someone else", "The cost of your own tools (Google, Microsoft, etc.)"]},
        note={"fr": "Facturé au mois, jamais obligatoire. Il commence quand votre machine est livrée.",
              "en": "Billed monthly, never required. It starts once your machine is delivered."},
        demo_h={"fr": "La tournée du mois", "en": "The monthly round"},
        demo_p={"fr": "Lancez la tournée et regardez le Soudeur vérifier une machine.", "en": "Start the round and watch the Welder check a machine."},
    ),
}
STORY = {
    "bilan": dict(
        fr=("Il est descendu le premier, avec un phare sur la tête pour voir le fond. Il a trouvé une montagne de tâches et l'a coupée en deux pour regarder dedans. Elle était pleine de rouages. Il les a tous examinés, puis il en a marqué un seul : celui par lequel il faut commencer.",
            "Je vous dis aussi ce qui ne vaut pas la peine.", "Curieux, patient, franc", "Il pose encore une question quand vous pensiez avoir fini",
            "C'est nous, en personne, qui passons 45 minutes sur votre semaine avec vous."),
        en=("He went down first, with a headlamp to see the bottom. He found a mountain of tasks and cut it in half to look inside. It was full of gears. He examined every one of them, then marked just one: the one to start with.",
            "I'll also tell you what isn't worth it.", "Curious, patient, frank", "He asks one more question when you thought you were done",
            "It's us, in person, spending 45 minutes on your week with you.")),
    "relances": dict(
        fr=("En bas, il a trouvé une route qui tournait en rond. Dessus roulaient toutes les soumissions envoyées, vues, puis laissées là. « Vu, vu » s'est gravé dans sa visière. Il a appris la route par cœur, et il sait maintenant ramener une soumission jusqu'à la porte du client.",
            "J'y retourne une seule fois, et seulement si vous dites oui.", "Poli, tenace, discret", "Il compte les jours, et il ne sait compter que jusqu'à deux",
            "2 jours ouvrables après une soumission sans réponse, la machine prépare une relance. Vous approuvez, elle part."),
        en=("Down there, he found a road that went in circles. On it rolled every quote that was sent, seen, then left behind. “Seen, seen” got etched into his visor. He learned the road by heart, and now he knows how to bring a quote back to the customer's door.",
            "I go back once, and only if you say yes.", "Polite, persistent, discreet", "He counts the days, and he can only count to two",
            "2 business days after an unanswered quote, the machine drafts a follow-up. You approve it, and it goes out.")),
    "demandes": dict(
        fr=("Il est tombé dans une ville où toutes les tours parlaient en même temps, sans que personne ne réponde. Il a creusé un bassin au centre pour que chaque message y coule. À la première voix, il a dit deux mots : « Bien reçu. »",
            "Je réponds avec vos mots, jamais avec les miens.", "Rapide, calme, bien organisé", "Il vous avertit même quand vous êtes à table",
            "Chaque demande reçoit tout de suite une réponse au texte approuvé par vous, puis s'inscrit dans votre liste."),
        en=("He landed in a city where every tower was talking at once and nobody answered. He dug a basin in the middle so every message would flow into it. To the first voice, he said two words: “Got it.”",
            "I reply in your words, never in mine.", "Quick, calm, well organized", "He alerts you even when you're having dinner",
            "Every request gets an immediate reply with the text you approved, then goes into your list.")),
    "entretien": dict(
        fr=("Il est descendu le dernier, parce que les trois autres ne remontaient plus. Au fond, il a trouvé un village posé sur des engrenages, où tout le monde dormait bien et où personne ne savait pourquoi. Il l'a su en voyant la goutte d'huile. Il a réparé les trois autres, et il est resté celui qui passe.",
            "Si je fais bien mon travail, vous oubliez que j'existe.", "Bourru, fidèle, ponctuel", "Il entend grincer des choses que personne n'entend",
            "C'est nous qui vérifions votre machine chaque mois, et qui la réparons si quelque chose bloque."),
        en=("He went down last, because the other three weren't coming back up. At the bottom, he found a village resting on gears, where everyone slept well and nobody knew why. He understood when he saw the drop of oil. He repaired the other three, and he became the one who drops by.",
            "If I do my job well, you forget I exist.", "Gruff, loyal, punctual", "He hears squeaks nobody else can hear",
            "It's us checking your machine every month, and fixing it if something breaks.")),
}
ORDER = ("demandes", "relances", "bilan", "entretien")
ARROW = '<svg class="arr" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5"/></svg>'


def e(s):
    return html.escape(s, quote=False)


FILE = {"bilan": "bilan-ia", "demandes": "aucune-demande-oubliee", "relances": "je-vous-reviens", "entretien": "entretien-mensuel"}


def has_art(mid):
    return os.path.exists(os.path.join(SITE, "assets", "machines", "2d", f"{FILE[mid]}-960.webp"))


def img(mid, lang, eager=False):
    """Portrait 3:4, ou sa place en couleur tant que le dessin n'est pas arrivé."""
    if not has_art(mid):
        txt = "Dessin en cours" if lang == "fr" else "Drawing in progress"
        return f'<span class="mart-wait"><b>{M[mid]["num"]}</b><small>{txt}</small></span>'
    u = f"/assets/machines/2d/{FILE[mid]}"
    sizes = "(max-width:860px) 92vw, 560px" if eager else "(max-width:640px) 46vw, (max-width:1100px) 360px, 310px"
    return (f'<img src="{u}-480.webp?v={IMG_V}" srcset="{u}-480.webp?v={IMG_V} 480w, {u}-960.webp?v={IMG_V} 960w" sizes="{sizes}" '
            f'alt="" width="960" height="1280" loading="{"eager" if eager else "lazy"}" decoding="async">')


def hub_url(lang):
    return "/machines/" if lang == "fr" else "/en/machines/"


def order_href(mid, lang):
    from urllib.parse import quote
    return f'{hub_url(lang)}?machine={quote(M[mid]["order"])}#commander'


def card(mid, lang):
    m = M[mid]
    fr = lang == "fr"
    return f'''    <a class="mcard mc-{mid}" href="{m["url"][lang]}">
      <span class="mcard-art">{img(mid, lang)}</span>
      <span class="mcard-body">
        <span class="mcard-who">{e(m["who"][lang])}</span>
        <span class="mcard-tag">{e(m["tag"][lang])}</span>
        <span class="mcard-foot"><span class="mcard-name">{e(m["name"][lang])}</span><span class="mcard-price">{m["price"][lang]}</span></span>
      </span>
    </a>'''


CHAISES = '''<svg class="chaises" viewBox="0 -150 900 770" role="img" aria-label="{alt}">
  <defs>
    <pattern id="ch-dots" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(28)"><circle cx="6" cy="6" r="2.4" fill="#0B0B0C" opacity=".28"/></pattern>
    <g id="ch"><path d="M0 0 22-6 30 176 8 180ZM112-14 134-8 128 168 106 172Z" fill="var(--c)"/><path d="M10 14 120 2 122 62 13 70ZM14 92 122 82 123 106 15 114Z" fill="var(--c)"/><path d="M-6 178 124 164 156 204 18 222Z" fill="var(--c)"/><path d="M18 222 156 204V222L18 242Z" fill="var(--d)"/><path d="M22 240 42 238 36 372 20 374ZM132 224 152 222 158 352 142 354ZM8 202 18 222 12 336-2 332Z" fill="var(--d)"/><path d="M42 288 138 276V290L41 302Z" fill="var(--d)"/></g>
  </defs>
  <path d="M0 402 352 390 392 420 410 520 384 620H0ZM900 402 566 390 520 424 500 516 524 620H900Z" fill="#232326"/>
  <path d="M0 402 352 390 392 420 0 434ZM900 402 566 390 520 424 900 436Z" fill="#F3F1EC"/>
  <path d="M0 402 352 390 392 420 410 520 384 620H0ZM900 402 566 390 520 424 500 516 524 620H900Z" fill="url(#ch-dots)"/>
  <g transform="translate(96 -22) scale(1.15)" stroke="#0B0B0C" stroke-width="6" stroke-linejoin="round" style="--c:#E4E1DA;--d:#8F98A3"><use href="#ch"/></g>
  <g transform="translate(812 -22) scale(-1.15 1.15)" stroke="#0B0B0C" stroke-width="6" stroke-linejoin="round" style="--c:#E4E1DA;--d:#8F98A3"><use href="#ch"/></g>
  <g class="chute" stroke="#0B0B0C" stroke-width="5" stroke-linejoin="round">
    <g transform="translate(426 250) rotate(-14)"><path d="M0 0H78V52H0Z" fill="#F3F1EC"/><path d="M0 0 39 30 78 0" fill="none"/></g>
    <g transform="translate(446 404) rotate(18)"><path d="M0 0H66V44H0Z" fill="#E4E1DA"/><path d="M0 0 33 26 66 0" fill="none"/></g>
    <g transform="translate(418 536) rotate(-26)"><path d="M0 0H58V40H0Z" fill="#8F98A3"/><path d="M0 0 29 23 58 0" fill="none"/></g>
  </g>
  <g class="chaise3" transform="translate(352 -128) scale(1.45)" stroke="#0B0B0C" stroke-width="6" stroke-linejoin="round" style="--c:#C6F432;--d:#8FB51C"><use href="#ch"/></g>
</svg>'''


def story_hub(lang):
    fr = lang == "fr"
    L = (lambda a, b: a if fr else b)
    alt = L("Deux chaises au bord d'un trou où tombent des lettres, et une troisième chaise lime posée au milieu.", "Two chairs beside a hole where letters are falling, and a third, lime chair placed in the middle.")
    return f'''
<section class="block histoire" id="histoire">
  <div class="histoire-art">{CHAISES.replace("{alt}", html.escape(alt))}</div>
  <div class="histoire-txt">
    <h2>{L("La Troisième Chaise", "The Third Chair")}</h2>
    <p>{L("Entre deux chaises, il y a un trou. C'est là que tombent la soumission restée sans réponse, le courriel lu trop vite, le client qui a dit « je vous reviens ». On appelle cet endroit l'Entre-deux.", "Between two chairs, there is a gap. That's where the unanswered quote goes, the email read too fast, the customer who said “I'll get back to you”. We call that place the In-Between.")}</p>
    <p>{L("Un soir, à l'Usine, le contremaître y a fait descendre quatre machines. L'une a tout compté. L'une a retrouvé le chemin des clients. L'une a répondu à toutes les voix. La dernière a réparé les trois autres pour qu'elles puissent remonter.", "One night, at the Factory, the foreman sent four machines down. One counted everything. One found the way back to the customers. One answered every voice. The last one repaired the other three so they could climb back up.")}</p>
    <p class="histoire-fin">{L("Puis il a posé une troisième chaise au milieu.", "Then he placed a third chair in the middle.")}</p>
    <a class="btn-primary" href="{L("/test-gratuit", "/en/free-check")}">{L("Voir ce qui tombe chez vous", "See what falls through at your place")}</a>
  </div>
</section>
'''


def story_machine(mid, lang):
    m = M[mid]
    fr = lang == "fr"
    L = (lambda a, b: a if fr else b)
    recit, serment, car, defaut, vrai = STORY[mid][lang]
    q = ("« ", " »") if fr else ("“", "”")
    return f'''
<section class="mrecit mc-{mid}">
  <blockquote>{q[0]}{e(serment)}{q[1]}</blockquote>
  <div class="mrecit-txt">
    <h2>{L("Son histoire", "His story")}</h2>
    <p>{e(recit)}</p>
    <dl>
      <div><dt>{L("Caractère", "Character")}</dt><dd>{e(car)}</dd></div>
      <div><dt>{L("Défaut", "Flaw")}</dt><dd>{e(defaut)}</dd></div>
      <div><dt>{L("Dans la vraie vie", "In real life")}</dt><dd>{e(vrai)}</dd></div>
    </dl>
    <a class="inline-link" href="{hub_url(lang)}#histoire">{L("Lire « La Troisième Chaise »", "Read “The Third Chair”")}</a>
  </div>
</section>
'''


def order_form(lang):
    fr = lang == "fr"
    opts = "".join(f'<option value="{html.escape(M[k]["order"])}">{e(M[k]["name"][lang])} ({M[k]["price"][lang]})</option>' for k in ("bilan", "demandes", "relances", "entretien"))
    L = (lambda a, b: a if fr else b)
    return f'''<section class="block" id="commander">
  <h2 class="machine-form-h">{L("Commander une machine", "Order a machine")}</h2>
  <form class="wl-form" name="commande-machine" method="POST" action="{L("/commande-merci", "/en/order-thanks")}" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="commande-machine">
    <input type="hidden" name="langue" value="{lang}">
    <p class="wl-hp"><label>{L("Ne pas remplir ce champ :", "Leave this field empty:")} <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
    <div class="wl-field">
      <label for="mc-machine">Machine</label>
      <select id="mc-machine" name="machine" required><option value="">{L("Choisir…", "Choose…")}</option>{opts}</select>
    </div>
    <div class="wl-row">
      <div class="wl-field"><label for="mc-nom">{L("Nom", "Name")}</label><input id="mc-nom" type="text" name="nom" autocomplete="name" required maxlength="120"></div>
      <div class="wl-field"><label for="mc-courriel">{L("Courriel", "Email")}</label><input id="mc-courriel" type="email" name="courriel" autocomplete="email" required maxlength="160"></div>
    </div>
    <div class="wl-field"><label for="mc-entreprise">{L("Entreprise", "Business")}</label><input id="mc-entreprise" type="text" name="entreprise" autocomplete="organization" required maxlength="160"></div>
    <div class="wl-row">
      <div class="wl-field">
        <label for="mc-courrielpro">{L("Votre courriel d'entreprise", "Your business email")}</label>
        <select id="mc-courrielpro" name="outil_courriel"><option value="">{L("Je ne sais pas", "Not sure")}</option><option>Gmail / Google Workspace</option><option>Outlook / Microsoft 365</option><option>{L("Autre", "Other")}</option></select>
      </div>
      <div class="wl-field">
        <label for="mc-tableau">{L("Votre tableur", "Your spreadsheet")}</label>
        <select id="mc-tableau" name="outil_tableau"><option value="">{L("Je ne sais pas", "Not sure")}</option><option>Google Sheets</option><option>Excel</option><option>{L("Aucun", "None")}</option><option>{L("Autre", "Other")}</option></select>
      </div>
    </div>
    <div class="wl-field"><label for="mc-message">{L("Un mot sur votre situation", "A word about your situation")} <span class="wl-opt">({L("facultatif", "optional")})</span></label><textarea id="mc-message" name="message" rows="4" maxlength="1500"></textarea></div>
    <label class="wl-consent">
      <input type="checkbox" name="consentement" value="oui" required>
      <span>{L("J'accepte que Rouages IA conserve ces renseignements pour traiter ma commande et me répondre. Je peux me retirer en tout temps en écrivant à", "I agree that Rouages IA keeps this information to process my order and reply to me. I can withdraw at any time by writing to")} <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>. {L("Détails dans la", "Details in the")} <a href="{L("/confidentialite", "/en/privacy")}">{L("politique de confidentialité", "privacy policy")}</a>.</span>
    </label>
    <button type="submit" class="btn-primary">{L("Envoyer ma commande", "Send my order")}</button>
    <p class="machine-small">{L("Aucun paiement maintenant. On vous répond en 2 jours ouvrables.", "No payment now. We reply within 2 business days.")}</p>
  </form>
  <script src="/assets/machines.js?v=2" defer></script>
</section>'''


USINE_ZONES = os.path.join(os.path.dirname(__file__), "usine_zones.json")


def usine(lang):
    """L'Usine : image cliquable en haut de la boutique, une zone par atelier."""
    fr = lang == "fr"
    zones = json.load(open(USINE_ZONES, encoding="utf-8"))
    ids = {f: mid for mid, f in FILE.items()}
    test = ("/test-gratuit", "Ce qui tombe entre deux chaises : faire le test gratuit", "Le test gratuit") if fr else (
        "/en/free-check", "What falls through the cracks: take the free check", "The free check")

    def info(z):
        if z == "entre-deux":
            return "test", test[0], test[1], test[2], ""
        m = M[ids[z]]
        return ids[z], m["url"][lang], f'{m["who"][lang]}, {m["name"][lang]}, {m["price"][lang]}', m["name"][lang], m["price"][lang]

    def layer(fmt):
        out = ""
        for z, d in zones[fmt].items():
            mid, url, label, _, _ = info(z)
            pts = re.sub(r"polygon\(|\)|%", "", d["polygon"])
            out += f'<a class="uz mc-{mid}" href="{url}" aria-label="{html.escape(label)}"><polygon points="{pts}"/></a>'
        return f'<svg class="usine-z usine-z-{fmt}" viewBox="0 0 100 100" preserveAspectRatio="none">{out}</svg>'

    tags = ""
    for z, d in zones["large"].items():
        mid, _, _, name, price = info(z)
        pts = [tuple(map(float, c.split())) for c in re.sub(r"polygon\(|\)|%", "", d["polygon"]).split(",")]
        x, y = min(a for a, _ in pts), max(b for _, b in pts)
        tags += f'<span class="utag mc-{mid}" style="left:{x}%;top:{y}%">{e(name)}{f" <b>{price}</b>" if price else ""}</span>'
    u = "/assets/machines/usine/usine-"
    alt = ("L'Usine Rouages IA en coupe : quatre ateliers, un par machine, au-dessus d'un trou rempli de lettres oubliées." if fr else
           "Cutaway of the Rouages IA factory: four workshops, one per machine, above a pit full of forgotten letters.")
    return f'''
  <div class="usine">
    <picture>
      <source media="(min-width:1000px)" srcset="{u}large-1440x810.webp?v=2 1440w, {u}large-2400x1350.webp?v=2 2400w" sizes="min(100vw,1296px)">
      <img src="{u}mobile-720x960.webp?v=2" srcset="{u}mobile-720x960.webp?v=2 720w, {u}mobile-1080x1440.webp?v=2 1080w" sizes="min(92vw,560px)" alt="{html.escape(alt)}" width="1080" height="1440" fetchpriority="high">
    </picture>
    {layer("large")}{layer("mobile")}
    <div class="utags" aria-hidden="true">{tags}</div>
  </div>'''


def hub(lang):
    fr = lang == "fr"
    L = (lambda a, b: a if fr else b)
    cards = "\n".join(card(k, lang) for k in ORDER)
    note = f'''
  <p class="usine-note">{L("Chaque machine fait une seule chose, bien. Même contenu, même prix et même délai pour toutes les entreprises. Vous commandez, on vérifie que vos outils sont compatibles, puis vous payez et on installe.", "Each machine does one thing, well. Same scope, same price and same timeline for every business. You order, we check that your tools are compatible, then you pay and we install.")}</p>'''
    body = f'''
<section class="block mhub">
  <div class="mcard-grid">
{cards}
  </div>{note}
</section>
{story_hub(lang)}
<section class="block prose">
  <h2>{L("Comment on commande", "How ordering works")}</h2>
  <ol>
    <li><strong>{L("Vous commandez", "You order")}</strong> {L("avec le formulaire plus bas. Vous ne payez rien à cette étape.", "with the form below. You pay nothing at this step.")}</li>
    <li><strong>{L("On vérifie vos outils", "We check your tools")}</strong> {L("et on vous répond en 2 jours ouvrables. Si votre situation ne tient pas dans la machine, on vous le dit, sans frais.", "and reply within 2 business days. If your situation doesn't fit the machine, we tell you, at no cost.")}</li>
    <li><strong>{L("Vous payez", "You pay")}</strong> {L("par virement Interac ou bancaire, avec une facture.", "by Interac e-Transfer or bank transfer, with an invoice.")}</li>
    <li><strong>{L("On installe", "We install it")}</strong>{L(", puis on vous montre comment ça marche.", ", then show you how it works.")}</li>
  </ol>
  <p>{L("Vos données restent dans vos comptes Google ou Microsoft. On signe avec vous une entente sur les renseignements personnels (Loi 25).", "Your data stays in your own Google or Microsoft accounts. We sign a personal information agreement with you (Quebec Law 25).")}</p>
  <p>{L("Votre besoin sort du cadre? Les", "Need something outside these machines? Our")} <a class="inline-link" href="{L("/forfaits", "/en/pricing")}">{L("forfaits sur mesure", "custom packages")}</a> {L("partent de 750 $, avec un prix exact après un appel de 20 minutes.", "start at $750, with an exact price after a 20-minute call.")}</p>
</section>

{order_form(lang)}
'''
    return dict(
        title=L("Nos machines à prix fixe : Bilan IA, demandes, relances | Rouages IA", "Our fixed-price machines: AI Review, requests, follow-ups | Rouages IA"),
        desc=L("Des automatisations prêtes à installer, au même prix pour tout le monde : Bilan IA 195 $, « Aucune demande oubliée » 750 $, « Je vous reviens » 750 $.", "Ready-to-install automations at the same price for everyone: AI Review $195, “No request forgotten” $750, “I'll get back to you” $750."),
        crumb=L("Nos machines", "Our machines"),
        eyebrow=L("Nos machines à prix fixe", "Our fixed-price machines"),
        h1=L("Bienvenue à L'Usine", "Welcome to The Factory"),
        lead=L("Elle est construite au-dessus de l'endroit où tombe tout ce qu'une entreprise oublie. Quatre machines y travaillent, chacune à prix fixe.", "It is built above the place where everything a business forgets ends up. Four machines work here, each at a fixed price."),
        hero_class="uhero" if USINE else "mhub-hero", hero_extra=usine(lang) if USINE else "",
        body=body)


def machine(mid, lang):
    m = M[mid]
    fr = lang == "fr"
    L = (lambda a, b: a if fr else b)
    steps = "".join(f'<li><span class="mp-n">{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(m["steps"][lang], 1))
    incl = "".join(f"<li>{e(x)}</li>" for x in m["incl"][lang])
    excl = "".join(f"<li>{e(x)}</li>" for x in m["excl"][lang])
    others = "".join(card(k, lang) for k in ORDER if k != mid)
    cmd = L("Commander l'entretien", "Order maintenance") if mid == "entretien" else L("Commander cette machine", "Order this machine")
    hero_extra = f'''
  <div class="mhero-art">{img(mid, lang, True)}</div>
  <div class="mhero-actions"><a class="btn-ink" href="{order_href(mid, lang)}">{e(cmd)}{ARROW}</a><a class="mhero-demo" href="#demo">{L("Voir la démo", "See the demo")}</a></div>
  <p class="mhero-price">{m["price"][lang]}<small>{L("prix fixe", "fixed price")}</small></p>'''
    body = f'''
<section class="block mp-steps-wrap">
  <h2>{L("Comment elle marche", "How it works")}</h2>
  <ol class="mp-steps mc-{mid}">{steps}</ol>
</section>

<section class="block mp-demo-wrap" id="demo">
  <div class="mp-demo-head"><h2>{e(m["demo_h"][lang])}</h2><span class="stamp-demo">{L("DÉMO / CONCEPT", "DEMO / CONCEPT")}</span></div>
  <p class="mp-demo-p">{e(m["demo_p"][lang])} {L("Les noms et les données sont fictifs.", "Names and data are fictional.")}</p>
  <div class="mdemo mc-{mid}" data-demo="{mid}" data-lang="{lang}" aria-live="polite"><noscript><p>{L("La démo fonctionne avec JavaScript.", "The demo needs JavaScript.")}</p></noscript></div>
  <script src="/assets/machines-demo.js?v=6" defer></script>
</section>

{story_machine(mid, lang)}
<section class="block mp-scope">
  <div><h2>{L("Inclus", "Included")}</h2><ul class="mp-in">{incl}</ul></div>
  <div><h2>{L("Pas inclus", "Not included")}</h2><ul class="mp-out">{excl}</ul></div>
</section>

<section class="block mp-buy mc-{mid}">
  <div class="mp-buy-price">{m["price"][lang]}<small>{L("prix fixe, taxes en sus si applicables", "fixed price, plus applicable taxes")}</small></div>
  <p>{m["note"][lang]}</p>
  <div class="mp-buy-actions"><a class="btn-ink" href="{order_href(mid, lang)}">{e(cmd)}{ARROW}</a>
  <a class="mp-buy-cal" href="#" data-cal-link="rouagesia/appel-decouverte" data-cal-config='{{"layout":"month_view"}}'>{L("Une question? Appel de 20 min", "A question? 20-min call")}</a></div>
  <p class="machine-small">{L("Aucun paiement à la commande. On vérifie d'abord que vos outils sont compatibles.", "No payment when you order. We first check that your tools are compatible.")}</p>
</section>

<section class="block">
  <h2>{L("Les autres machines", "The other machines")}</h2>
  <div class="mcard-grid mcard-grid-3">{others}</div>
</section>
'''
    L = (lambda a, b: a if fr else b)
    return dict(title=m["title"][lang], desc=m["desc"][lang], crumb=m["name"][lang],
                eyebrow=m["who"][lang] + (", machine « " if fr else ", the “") + m["name"][lang] + (" »" if fr else "” machine"), h1=m["tag"][lang],
                lead=m["lead"][lang], body=body, hero_class=f"mhero mc-{mid}" + (" has-art" if has_art(mid) else ""), hero_extra=hero_extra)


def pages(lang):
    fr = lang == "fr"
    out = {"machines": hub(lang)}
    for mid in ORDER:
        out[M[mid]["key"]] = machine(mid, lang)
    if fr:
        out["commande-merci"] = dict(
            title="Commande reçue | Rouages IA", desc="Votre commande est bien reçue. On vérifie vos outils et on vous répond en 2 jours ouvrables.",
            crumb="Commande reçue", eyebrow="Merci", h1="Commande reçue",
            lead="On vérifie que vos outils sont compatibles et on vous répond en 2 jours ouvrables, à l'adresse que vous avez donnée. Vous n'avez rien à payer pour l'instant.",
            body='\n<section class="block prose">\n  <p><a class="inline-link" href="/machines/">Retour aux machines</a></p>\n  <p><a class="inline-link" href="/">Retour à l\'accueil</a></p>\n</section>\n')
    else:
        out["order-thanks"] = dict(
            title="Order received | Rouages IA", desc="Your order was received. We check your tools and reply within 2 business days.",
            crumb="Order received", eyebrow="Thank you", h1="Order received",
            lead="We check that your tools are compatible and reply within 2 business days, at the address you gave. You have nothing to pay for now.",
            body='\n<section class="block prose">\n  <p><a class="inline-link" href="/en/machines/">Back to the machines</a></p>\n  <p><a class="inline-link" href="/en/">Back to the home page</a></p>\n</section>\n')
    return out
