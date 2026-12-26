"""Page « Agents IA » (/agents-ia, /en/ai-agents) : cinq agents, séparés des quatre machines.

Une scène 3D par agent (assets/agents/), dans le style du quotidIAn : logo et nom en bas
de l'image pour ne pas cacher le personnage. Styles et script : assets/agents.css et assets/agents.js.
PRIX ET NOMS PROVISOIRES (23 décembre 2026; réceptionniste vocale : 25 décembre 2026).
La réceptionniste a un plafond de minutes : la voix et le téléphone se paient à l'usage.
Les agents ne sont pas encore bâtis : pas de paiement, pas de date promise.
"""
import html
import re

CSS_V = "20261226b"
MONTHLY = {"fr": "150 $", "en": "$150"}

AGENTS = [
    dict(id="receptionniste", price={"fr": "750 $", "en": "$750"}, order="Agent Réceptionniste vocale",
         name={"fr": "Réceptionniste vocale", "en": "Voice receptionist"},
         line={"fr": "Elle répond au téléphone quand vous ne pouvez pas et prend la demande au complet.",
               "en": "It answers the phone when you can't and takes down the whole request."},
         limit={"fr": "jusqu'à 300 minutes d'appels", "en": "up to 300 minutes of calls"},
         t_alone={"fr": "Elle s'occupe de l'appel", "en": "It handles the call"},
         alone={"fr": "Elle dit tout de suite qu'elle est une IA. Elle note le besoin, la ville, le moment, le nom et le numéro, puis répète le tout pour confirmer.",
                "en": "It says right away that it is an AI. It notes the need, the city, the timing, the name and the number, then reads it all back to confirm."},
         t_you={"fr": "Elle vous laisse le reste", "en": "It leaves the rest to you"},
         you={"fr": "Les prix, les dates et les promesses. Elle ne donne jamais de montant et ne fixe rien à votre place.",
              "en": "Prices, dates and promises. It never quotes an amount or commits to anything for you."},
         setup={"fr": "Vos services, vos villes, vos heures et vos urgences, le transfert de votre numéro actuel, et des appels de test avec vous.",
                "en": "Your services, cities, hours and emergencies, forwarding from your current number, and test calls with you."},
         monthly={"fr": "La ligne, la voix, l'IA, la surveillance et les réparations, jusqu'à 300 minutes d'appels.",
                  "en": "The phone line, the voice, the AI, monitoring and repairs, up to 300 minutes of calls."},
         ask={"fr": "Un client a appelé. Vous le rappelez?", "en": "A customer called. Will you call back?"},
         buttons={"fr": ("Je rappelle", "Plus tard"), "en": ("I'll call back", "Later")},
         msg={"fr": "Bonjour! Je suis l'assistante virtuelle de Rénovations Exemple, une intelligence artificielle. C'est pour quel genre de travaux?",
              "en": "Hello! I'm the virtual assistant for Example Renovations, an artificial intelligence. What kind of work is it for?"},
         rows={"fr": [("Besoin", "Refaire la salle de bain"), ("Ville", "Beauport"), ("Moment", "En mars"), ("Nom", "Mme Exemple"), ("Téléphone", "418 555-0142")],
               "en": [("Need", "Bathroom renovation"), ("City", "Beauport"), ("Timing", "In March"), ("Name", "Ms. Example"), ("Phone", "418 555-0142")]},
         why={"fr": "Elle a demandé un prix. J'ai répondu que ça viendrait de vous.", "en": "She asked for a price. I said that would come from you."},
         yes={"fr": "C'est noté. Le prix et la date, c'est vous qui les donnez.", "en": "Noted. The price and the date come from you."},
         no={"fr": "La fiche reste là. Aucune heure de rappel n'a été promise.", "en": "The request stays there. No callback time was promised."}),
    dict(id="factures", price={"fr": "1 200 $", "en": "$1,200"}, order="Agent Factures fournisseurs",
         name={"fr": "Factures fournisseurs", "en": "Supplier invoices"},
         line={"fr": "Il lit vos factures reçues par courriel et prépare la saisie comptable.",
               "en": "It reads the invoices you get by email and prepares the bookkeeping entry."},
         alone={"fr": "Il repère les factures, lit le montant, les taxes et l'échéance, les classe et signale les doublons.",
                "en": "It spots invoices, reads the amount, taxes and due date, files them and flags duplicates."},
         you={"fr": "Chaque saisie dans votre comptabilité. Il ne paie jamais rien.",
              "en": "Every entry in your books. It never pays anything."},
         ask={"fr": "Je saisis cette facture?", "en": "Should I enter this invoice?"},
         rows={"fr": [("Fournisseur", "Quincaillerie Exemple"), ("Sous-total", "412,00 $"), ("TPS et TVQ", "61,70 $"), ("Total", "473,70 $"), ("Échéance", "13 janvier")],
               "en": [("Supplier", "Example Hardware"), ("Subtotal", "$412.00"), ("GST and QST", "$61.70"), ("Total", "$473.70"), ("Due", "January 13")]},
         why={"fr": "Montant habituel pour ce fournisseur. Aucun doublon trouvé.", "en": "Usual amount for this supplier. No duplicate found."},
         yes={"fr": "Facture saisie. Rien n'est payé : ça reste votre geste.", "en": "Invoice entered. Nothing is paid: that stays with you."},
         no={"fr": "Rien n'est saisi. L'agent vous demande quoi corriger.", "en": "Nothing is entered. The agent asks what to fix."}),
    dict(id="comptes", price={"fr": "950 $", "en": "$950"}, order="Agent Comptes à recevoir",
         name={"fr": "Comptes à recevoir", "en": "Accounts receivable"},
         line={"fr": "Il surveille vos factures impayées et écrit la bonne relance au bon moment.",
               "en": "It watches your unpaid invoices and writes the right reminder at the right time."},
         alone={"fr": "Il voit qui est en retard, vérifie si le paiement est entré et choisit le ton selon l'historique du client.",
                "en": "It sees who is late, checks whether the payment came in and picks the tone from the customer's history."},
         you={"fr": "Chaque relance avant l'envoi, et toute entente de paiement.",
              "en": "Every reminder before it goes out, and any payment arrangement."},
         ask={"fr": "J'envoie cette relance?", "en": "Should I send this reminder?"},
         msg={"fr": "Bonjour Mme Exemple, petit rappel pour la facture 2031 de 1 840 $, échue depuis 12 jours. Avez-vous une question à son sujet?",
              "en": "Hello Ms. Example, a quick reminder about invoice 2031 for $1,840, now 12 days past due. Do you have any questions about it?"},
         why={"fr": "Premier retard de cette cliente. J'ai choisi un ton amical.", "en": "First time this customer is late. I chose a friendly tone."},
         yes={"fr": "Relance envoyée à votre nom. L'agent surveille le paiement.", "en": "Reminder sent in your name. The agent watches for the payment."},
         no={"fr": "Rien n'est envoyé. L'agent garde la facture à l'œil.", "en": "Nothing is sent. The agent keeps an eye on the invoice."}),
    dict(id="avis", price={"fr": "750 $", "en": "$750"}, order="Agent Avis Google",
         name={"fr": "Avis Google", "en": "Google reviews"},
         line={"fr": "Il demande un avis après chaque travail et prépare une réponse à chacun.",
               "en": "It asks for a review after every job and drafts a reply to each one."},
         alone={"fr": "Il choisit le moment de la demande, la même pour tous vos clients, et rédige une réponse personnelle.",
                "en": "It picks when to ask, the same way for every customer, and writes a personal reply."},
         you={"fr": "Chaque réponse publiée. Un avis difficile vous est montré tout de suite.",
              "en": "Every published reply. A tough review is shown to you right away."},
         ask={"fr": "Je publie cette réponse?", "en": "Should I publish this reply?"},
         quote={"fr": ("2 étoiles sur 5", "Beau travail, mais arrivé en retard sans appeler."), "en": ("2 stars out of 5", "Nice work, but showed up late without calling.")},
         msg={"fr": "Merci de nous l'avoir dit. On aurait dû vous appeler. Je vous téléphone aujourd'hui pour en parler.",
              "en": "Thank you for telling us. We should have called. I'll phone you today to talk about it."},
         why={"fr": "Avis de 3 étoiles ou moins : je vous le montre avant tout.", "en": "3 stars or fewer: I show it to you first."},
         yes={"fr": "Réponse publiée. L'agent note que vous devez appeler ce client.", "en": "Reply published. The agent notes that you need to call this customer."},
         no={"fr": "Rien n'est publié. Vous pouvez l'écrire autrement.", "en": "Nothing is published. You can word it differently."}),
    dict(id="rendez-vous", price={"fr": "1 200 $", "en": "$1,200"}, order="Agent Rendez-vous",
         name={"fr": "Rendez-vous", "en": "Appointments"},
         line={"fr": "Il propose des plages libres, confirme et replace les annulations.",
               "en": "It offers open slots, confirms and rebooks cancellations."},
         alone={"fr": "Dans vos heures et vos règles : proposer deux ou trois plages, confirmer, envoyer le rappel la veille.",
                "en": "Within your hours and rules: offer two or three slots, confirm, send the reminder the day before."},
         you={"fr": "Les exceptions : urgence, soir, fin de semaine, client hors zone. Et toute question de prix.",
              "en": "Exceptions: emergencies, evenings, weekends, customers outside your area. And any question about price."},
         ask={"fr": "J'offre lundi à la place?", "en": "Should I offer Monday instead?"},
         rows={"fr": [("Demande", "Samedi, 9 h"), ("Vos heures", "Lundi au vendredi"), ("Je propose", "Lundi 8 h ou mardi 13 h 30")],
               "en": [("Request", "Saturday, 9 am"), ("Your hours", "Monday to Friday"), ("I suggest", "Monday 8 am or Tuesday 1:30 pm")]},
         why={"fr": "Le samedi est hors de vos règles. Je ne décide pas ça sans vous.", "en": "Saturday is outside your rules. I don't decide that without you."},
         yes={"fr": "Les deux plages sont envoyées au client.", "en": "Both slots are sent to the customer."},
         no={"fr": "Rien n'est envoyé. Vous pouvez accepter le samedi vous-même.", "en": "Nothing is sent. You can accept Saturday yourself."}),
]


def e(s):
    # Espaces insécables dans les montants et les heures
    return re.sub(r"(?<=\d) (?=\d{3}|\$|h\b)|(?<=\dh) |(?<=\d h) (?=\d)", "\u00a0", html.escape(s, quote=False))


def demo(a, lang):
    fr = lang == "fr"
    body = ""
    if "quote" in a:
        stars, text = a["quote"][lang]
        body += f'<p class="ag-q"><b>{e(stars)}</b> {e(text)}</p>'
    if a["id"] == "receptionniste":  # l'appel d'abord, la fiche ensuite
        body += f'<p class="ag-msg">{e(a["msg"][lang])}</p>'
    if "rows" in a:
        body += "<dl>" + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in a["rows"][lang]) + "</dl>"
    if "msg" in a and a["id"] != "receptionniste":
        body += f'<p class="ag-msg">{e(a["msg"][lang])}</p>'
    yes, no = a["buttons"][lang] if "buttons" in a else (("Approuver", "Refuser") if fr else ("Approve", "Refuse"))
    return f"""<div class="ag-demo" data-demo data-yes="{html.escape(a['yes'][lang])}" data-no="{html.escape(a['no'][lang])}">
      <p class="ag-tag">DÉMO / CONCEPT</p>
      <h3>{e(a['ask'][lang])}</h3>
      {body}
      <p class="ag-why">{e(a['why'][lang])}</p>
      <div class="ag-act"><button type="button" data-v="yes">{e(yes)}</button><button type="button" data-v="no">{e(no)}</button></div>
      <p class="ag-res" role="status"></p>
    </div>"""


def poster(a, lang, tag, attrs="", lazy=False):
    """L'image de l'agent telle que livrée : photo, logo Rouages au centre, nom dessous."""
    return (f'<span class="ag-p"><img src="/assets/agents/{a["id"]}-p.webp?v=2" width="1080" height="1350" alt="" draggable="false"{" loading=\"lazy\"" if lazy else ""} decoding="async">'
            f'<span class="ag-lock"><img src="/assets/logo-rouages-ia-craie.svg?v=1" width="1600" height="356" alt="" draggable="false"><{tag}{attrs}>{e(a["name"][lang])}</{tag}></span></span>')


def card(a, lang):
    more = "Voir les détails" if lang == "fr" else "See the details"
    return (f'<li data-a="{a["id"]}"><a href="#{a["id"]}" data-open draggable="false">{poster(a, lang, "strong")}'
            f'<span class="ag-more"><b>{e(a["price"][lang])} + {e(MONTHLY[lang])}{"/mois" if lang == "fr" else "/month"}</b> <u>{more}</u></span></a></li>')


def close_btn(lang):
    return f'<button type="button" class="ag-x" data-close>{"Fermer" if lang == "fr" else "Close"}</button>'


def detail(k, lang, machines_url):
    """Fiche d'un agent : plein écran, ouverte au clic sur sa photo."""
    a, nxt = AGENTS[k], AGENTS[(k + 1) % len(AGENTS)]
    fr = lang == "fr"
    L = lambda f, n: f if fr else n
    return f"""<dialog class="ag-d" id="{a['id']}" data-a="{a['id']}" aria-labelledby="t-{a['id']}">
  {close_btn(lang)}
  <div class="ag-photo">{poster(a, lang, "h2", f' id="t-{a["id"]}" tabindex="-1"', True)}</div>
  <div class="ag-body">
    <p class="ag-line">{e(a['line'][lang])}</p>
    <div class="ag-buy"><p class="ag-price">{e(a['price'][lang])} <small>{L('installation', 'setup')}</small></p><p class="ag-month">{L('puis', 'then')} {e(MONTHLY[lang])} {L('par mois', 'per month')}{", " + e(a["limit"][lang]) if "limit" in a else ""}{L(', taxes en sus si applicables', ', plus applicable taxes')}</p>
      <a class="btn-primary" href="#reserver" data-open data-agent="{html.escape(a['order'])}">{L('Réserver ma place', 'Save my spot')}</a><p class="ag-soon">{L('En construction. Aucun paiement maintenant.', 'Being built. No payment now.')}</p></div>
    {demo(a, lang)}
    <div class="ag-facts">
      <div><h3>{e(a["t_alone"][lang]) if "t_alone" in a else L('Il décide seul', 'It decides alone')}</h3><p>{e(a['alone'][lang])}</p></div>
      <div><h3>{e(a["t_you"][lang]) if "t_you" in a else L('Il attend votre OK', 'It waits for your OK')}</h3><p>{e(a['you'][lang])}</p></div>
      <div><h3>{L("L'installation comprend", "Setup includes")}</h3><p>{e(a["setup"][lang]) if "setup" in a else L("Le branchement à vos outils, vos règles, et les tests avec vous sur de vrais cas.", "Connecting your tools, your rules, and testing with you on real cases.")}</p></div>
      <div><h3>{L("Le prix par mois comprend", "The monthly price includes")}</h3><p>{e(a["monthly"][lang]) if "monthly" in a else L("Le serveur, l'IA, la surveillance et les réparations.", "The server, the AI, monitoring and repairs.")}</p></div>
    </div>
    <p class="ag-tax">{L("L'IA utilisée peut traiter des données hors du Québec. On vous dit lesquelles et on règle l'entente Loi 25 avant de commencer.", "The AI may process data outside Quebec. We tell you which data and settle the Law 25 agreement before we start.")} {L("Une tâche toujours pareille? Une", "Always the same task? A")} <a href="{machines_url}">{L("machine à prix fixe", "fixed-price machine")}</a> {L("coûte souvent moins cher.", "often costs less.")}</p>
    <a class="ag-next" href="#{nxt['id']}" data-open><span>{L('Agent suivant', 'Next agent')}</span> {e(nxt['name'][lang])}</a>
  </div>
</dialog>"""


def form(lang):
    fr = lang == "fr"
    L = lambda f, n: f if fr else n
    opts = "".join(f'<option value="{html.escape(a["order"])}">{e(a["name"][lang])} ({a["price"][lang]})</option>' for a in AGENTS)
    # Même formulaire Netlify que la liste d'attente : mêmes champs, même avis par courriel.
    return f"""<dialog class="ag-d ag-form" id="reserver" aria-labelledby="t-reserver">
  {close_btn(lang)}
  <div><h2 id="t-reserver" tabindex="-1">{L("Réserver ma place", "Save my spot")}</h2>
    <p>{L("Les cinq agents sont en construction. Laissez vos coordonnées : on vous écrit quand le vôtre est prêt à installer. Aucun paiement, aucun engagement.",
          "All five agents are being built. Leave your details and we'll write when yours is ready to install. No payment, no commitment.")}</p>
    <p>{L("Vous préférez en parler?", "Rather talk about it?")} <a href="https://cal.com/rouagesia/appel-decouverte" target="_blank" rel="noopener">{L("Réserver un appel de 20 min", "Book a 20-min call")}</a></p></div>
  <form class="wl-form" name="liste-attente" method="POST" action="{L("/liste-attente-merci", "/en/waitlist-thanks")}" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="liste-attente">
    <input type="hidden" name="langue" value="{lang}">
    <p class="wl-hp"><label>{L("Ne pas remplir ce champ :", "Leave this field empty:")} <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
    <div class="wl-field"><label for="ag-choix">{L("Agent", "Agent")}</label><select id="ag-choix" name="forfait">{opts}</select></div>
    <div class="wl-row">
      <div class="wl-field"><label for="ag-nom">{L("Nom", "Name")}</label><input id="ag-nom" type="text" name="nom" autocomplete="name" required maxlength="120"></div>
      <div class="wl-field"><label for="ag-courriel">{L("Courriel", "Email")}</label><input id="ag-courriel" type="email" name="courriel" autocomplete="email" required maxlength="160"></div>
    </div>
    <div class="wl-field"><label for="ag-ent">{L("Entreprise", "Business")}</label><input id="ag-ent" type="text" name="cabinet" autocomplete="organization" required maxlength="160"></div>
    <label class="wl-consent"><input type="checkbox" name="consentement" value="oui" required>
      <span>{L("J'accepte que Rouages IA conserve ces renseignements pour me contacter au sujet de la liste d'attente. Je peux me retirer en tout temps.", "I agree that Rouages IA keeps this information to contact me about the waitlist. I can opt out at any time.")} <a href="{L("/confidentialite", "/en/privacy")}">{L("Politique de confidentialité", "Privacy policy")}</a></span></label>
    <button type="submit" class="btn-primary">{L("Réserver ma place", "Save my spot")}</button>
  </form>
</dialog>"""


META = {
    "fr": ("Agents IA pour PME : réceptionniste vocale, factures, avis | Rouages IA",
           "Cinq agents IA pour les PME du Québec : réceptionniste vocale, factures, comptes à recevoir, avis Google et rendez-vous. Prix fixe, et vous gardez le dernier mot."),
    "en": ("Fixed-Price AI Agents for Small Businesses in Quebec | Rouages IA",
           "Five AI agents for Quebec small businesses: voice receptionist, invoices, accounts receivable, Google reviews and appointments. Fixed price, and you keep the final say."),
}


def main_html(lang, machines_url):
    fr = lang == "fr"
    L = lambda f, n: f if fr else n
    return f"""<main id="contenu" class="ag-page">
<div class="ag-top">
  <h1>{L("Cinq agents. Vous gardez le dernier mot.", "Five agents. You keep the final say.")}</h1>
  <div class="ag-nav"><button type="button" data-dir="-1" aria-label="{L("Agent précédent", "Previous agent")}"><i></i></button><button type="button" data-dir="1" aria-label="{L("Agent suivant", "Next agent")}"><i></i></button></div>
</div>
<ul class="ag-rail" tabindex="0" aria-label="{L("Les cinq agents, à faire glisser", "The five agents, swipe to browse")}">{"".join(card(a, lang) for a in AGENTS)}</ul>
{"".join(detail(k, lang, machines_url) for k in range(len(AGENTS)))}
{form(lang)}
</main>
<script src="/assets/agents.js?v=3" defer></script>"""
