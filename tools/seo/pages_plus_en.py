# Pages added in December 2026 (EN): 4 task-based recruiting pages + "Other industries" section.
# Voice: "we / Rouages IA". No invented figures, clients or testimonials. Examples labelled DEMO / CONCEPT.

LOI_EN = "https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1"
CAI_RECRUT = "https://www.cai.gouv.qc.ca/protection-renseignements-personnels/sujets-et-domaines-dinteret/operation-recrutemement-emploi"
CRTC_FAQ_EN = "https://crtc.gc.ca/eng/com500/faq500.htm"

DEMO = '<span class="tag-demo">DEMO / CONCEPT</span>'
HONEST = ('<div class="notice"><strong>To be transparent:</strong> Rouages IA is a young agency and '
          'we do not have a client in this industry yet. The examples on these pages are concepts, not results. '
          'The mechanics (follow-ups, appointments, forms, documents) are the same from one industry to the next.</div>')
WAITLIST = ('<p class="prose" style="margin-top:22px;"><strong>Taking on new projects starting in January.</strong> '
            '<a class="inline-link" href="#" data-cal-link="rouagesia/appel-decouverte" data-cal-config=\'{"layout":"month_view"}\'>Book a 20-minute call</a> '
            'to talk it over, with no commitment.</p>')

PAGES = {}

# ---------------------------------------------------------------------------
# Recruiting: task pages
# ---------------------------------------------------------------------------
PAGES["interview-scheduling-automation"] = dict(
    title="Automated interview scheduling for recruitment agencies | Rouages IA",
    desc="No more back-and-forth emails to set an interview: booking link, confirmation to candidate and client, reminders and cancellation handling. For recruitment agencies in Quebec.",
    crumb="Interview scheduling",
    eyebrow="Recruiting · Scheduling",
    h1="Schedule interviews without the back-and-forth emails",
    lead="Finding a time that works for the candidate, the recruiter and the employer client can take more messages than the interview itself. We automate the mechanical part: proposing, confirming, reminding, and reacting when someone cancels.",
    body="""
<section class="block">
  <h2>What gets automated</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Invitation with time slots</h3><p>The candidate gets a link that only shows open slots in the recruiter's or client's calendar. They pick one, it is booked.</p></div>
    <div class="card"><span class="num">02</span><h3>Confirmation to everyone</h3><p>Candidate, recruiter and client receive the same details: date, time, location or video link, names of the people attending.</p></div>
    <div class="card"><span class="num">03</span><h3>Reminder the day before</h3><p>A short reminder goes out automatically. The candidate can confirm or ask to reschedule in one click.</p></div>
    <div class="card"><span class="num">04</span><h3>Cancellations and rescheduling</h3><p>If the candidate cancels, the recruiter is notified right away and the candidate gets a new link. Nobody discovers the no-show waiting in an empty room.</p></div>
    <div class="card"><span class="num">05</span><h3>Record kept up to date</h3><p>The "interview scheduled" step is recorded in your ATS, CRM or tracking sheet, with no copy-pasting.</p></div>
    <div class="card"><span class="num">06</span><h3>After the interview</h3><p>The next day, the recruiter gets a task: ask the client for feedback. That is often where files go quiet.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>What stays in your hands</h2>
  <ul>
    <li>Choosing which candidates are invited to interview.</li>
    <li>Sensitive messages: a client asking to reschedule, an interview that went badly.</li>
    <li>Which slots you open. The tool never books a time you have not made available.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Which tools</h2>
  <p>Whatever you already use: Outlook or Google Calendar, Microsoft Bookings, Calendly or Cal.com for booking, Teams, Zoom or Google Meet for remote meetings, and your ATS or a simple Google Sheet for tracking. We start from your tools instead of imposing a new one.</p>
  <p>One thing to check: where these tools host data. If candidate information leaves Quebec, Law 25 requires a privacy impact assessment before it is communicated. We flag each case during design.</p>
</section>

<section class="block prose">
  <h2>A concrete example</h2>
  <p>""" + DEMO + """</p>
  <p>An 8-person agency places maintenance technicians. Each interview involves the candidate, a recruiter and a supervisor at the client, often only available early in the morning. The supervisor shares 3 slots a week in a calendar. Shortlisted candidates get a link to those slots only. The confirmation goes to all three people, with the plant's address. The day before, the candidate gets a reminder. If they cancel, the recruiter gets an alert and the slot opens up again.</p>
  <p>This is an illustrative scenario, not a real client.</p>
</section>

<section class="block prose">
  <h2>Package and related pages</h2>
  <p>Interview scheduling is part of the <a href="/en/automation-pro-package">Automation Pro package</a> (from $2,800, one-time payment). It pairs well with <a href="/en/automated-candidate-follow-ups">automated candidate follow-ups</a> and <a href="/en/client-reporting-recruitment">search tracking for your clients</a>. Overview: <a href="/en/recruitment-automation">automation for recruitment agencies</a>.</p>
</section>
""",
    faq=[
        ("Does the candidate need to create an account to book?", "No. They click a link, pick a slot and enter their name and email. That's it."),
        ("Does it work if the employer client manages their own calendar?", "Yes, if the client agrees to share availability (for example a few fixed slots a week). Otherwise the recruiter proposes the slots and the rest (confirmation, reminder, follow-up) stays automatic."),
        ("Can reminders go out by text message?", "Yes, if your tools allow it and the candidate provided their number. An interview reminder with no promotional content is generally not a commercial message under Canada's anti-spam legislation, but we keep these messages strictly informational."),
    ],
    cta_h="How many emails does it take to set one interview?",
    cta_p="In 20 minutes, we look at how you schedule and tell you what can be automated, and what isn't worth it.",
)

PAGES["automated-candidate-follow-ups"] = dict(
    title="Automated candidate and client follow-ups | Rouages IA",
    desc="Follow-ups for silent candidates, internal reminders for recruiters, client feedback nudges: simple sequences that stop as soon as a person replies. For recruitment agencies in Quebec.",
    crumb="Automated follow-ups",
    eyebrow="Recruiting · Follow-ups",
    h1="Follow-ups that go out on time, and stop when they should",
    lead="A strong candidate who stops replying, a client slow to give feedback, a file forgotten in the pile: follow-ups are the task everyone knows matters and nobody has time for. We make them automatic, without sounding like a robot.",
    body="""
<section class="block">
  <h2>The follow-ups we set up</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>The internal reminder</h3><p>No reply from a candidate after the delay you choose? The recruiter gets a task. This is the foundation, and often what fixes the most oversights.</p></div>
    <div class="card"><span class="num">02</span><h3>The candidate follow-up</h3><p>A short message, in your words, sent after a few days of silence. Two at most, then the file moves to "inactive".</p></div>
    <div class="card"><span class="num">03</span><h3>Client feedback</h3><p>A candidate presented with no word from the client? The recruiter is notified, or a polite reminder goes to the client, your choice.</p></div>
    <div class="card"><span class="num">04</span><h3>Closing the loop</h3><p>A respectful message to candidates not retained at the screening stage, instead of silence. Your reputation with candidates depends on it.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>The rules that avoid the "robot" effect</h2>
  <ul>
    <li><strong>Immediate stop:</strong> as soon as a person replies, the sequence stops and a human takes over.</li>
    <li><strong>Few messages:</strong> two follow-ups at most. Beyond that, it hurts more than it helps.</li>
    <li><strong>Your words:</strong> templates are written with you, signed by the recruiter, and adapted to the search.</li>
    <li><strong>No automatic bad news after an interview:</strong> a candidate who met your client deserves a personal message.</li>
  </ul>
</section>

<section class="block prose">
  <h2>What about the law?</h2>
  <p>A follow-up about an active application, with no promotion, serves the process the candidate gave you their contact details for. Things change when the message becomes commercial (offering your services to an employer, for example): Canada's anti-spam legislation then requires consent, sender identification and a way to unsubscribe. We keep both types of messages clearly separate.</p>
  <p>Under Law 25, candidate information is used for the purposes it was collected for. A follow-up for another search requires the candidate's consent to keep their file. More in our article <a href="/en/blog/law-25-candidate-resumes">Law 25 and resumes</a>.</p>
</section>

<section class="block prose">
  <h2>Going further</h2>
  <p>Our article <a href="/en/blog/candidate-follow-up-automation">Following up with candidates without spending your days on it</a> covers what to automate and what to keep human. The <a href="/en/use-cases">silent candidate use case</a> shows an example (DEMO / CONCEPT). Follow-ups are part of the <a href="/en/automation-pro-package">Automation Pro package</a> (from $2,800).</p>
</section>
""",
    faq=[
        ("Can we start small?", "Yes, that's what we recommend: one situation (for example the candidate who doesn't reply after a first contact), one internal reminder and one follow-up. We measure with your own data, then add the next one."),
        ("Do follow-ups go out from our email address?", "Yes. They go out from the recruiter's mailbox or an agency address, not an unknown domain. Replies land in the right place."),
        ("What if our ATS already has sequences?", "Even better. We start by configuring what you already pay for before building anything."),
    ],
    cta_h="How many good candidates do you lose for lack of a follow-up?",
    cta_p="A 20-minute call to look at where files go quiet in your process.",
)

PAGES["law-25-recruitment-agencies"] = dict(
    title="Law 25 for recruitment agencies: automating day-to-day compliance | Rouages IA",
    desc="Candidate notices, dated consents, destruction reminders, incident register: how simple automations help a recruitment agency apply Quebec's Law 25 every day.",
    crumb="Law 25 and recruiting",
    eyebrow="Recruiting · Law 25",
    h1="Law 25: applying the rules every day without thinking about them every time",
    lead="Most agencies know what Law 25 requires. The real problem is remembering it with every application, every presentation and every closed search. We automate the repetitive steps so the rule applies even in a crazy week.",
    body=f"""
<section class="block prose">
  <div class="notice"><strong>Important:</strong> we are not lawyers and this page is not legal advice. We configure tools carefully. Your policies should be reviewed by a professional. Sources: <a href="{LOI_EN}" rel="noopener">Act respecting the protection of personal information in the private sector (P-39.1)</a> and the <a href="{CAI_RECRUT}" rel="noopener">CAI recruitment page</a> (French).</div>
</section>

<section class="block">
  <h2>What the law requires, and what can be automated</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Informing candidates</h3><p>The Act (s. 8) requires informing the person of the purposes of the collection and their rights. <strong>Automated:</strong> the right notice on the form and in the acknowledgement, always the same, always sent.</p></div>
    <div class="card"><span class="num">02</span><h3>Consent before sending a resume</h3><p>Sending a resume to a client requires the candidate's consent, unless an exception applies (s. 13). <strong>Automated:</strong> a consent request to the candidate, and the date of their answer recorded in the file.</p></div>
    <div class="card"><span class="num">03</span><h3>Keeping a resume for another role</h3><p>Information is used for its intended purposes unless the person consents to another use (s. 12). <strong>Automated:</strong> a separate box on the form, and the consent recorded with its date.</p></div>
    <div class="card"><span class="num">04</span><h3>Destroying at the end of a search</h3><p>Once the purposes are achieved, information is destroyed or anonymized (s. 23). <strong>Automated:</strong> when a search closes, a list of files to handle and a reminder to the person in charge. Destruction remains a human decision.</p></div>
    <div class="card"><span class="num">05</span><h3>Fully automated decisions</h3><p>If a decision is based exclusively on automated processing, the person must be informed (s. 12.1). <strong>Our choice:</strong> no automatic rejection by default. A person decides.</p></div>
    <div class="card"><span class="num">06</span><h3>Incident register</h3><p>Every business must keep a register of confidentiality incidents (s. 3.8) and notify the CAI and the people concerned when there is a risk of serious injury (s. 3.5). <strong>Automated:</strong> a simple internal form that feeds the register and alerts the person in charge.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Tools hosted outside Quebec</h2>
  <p>Many ATS, CRM and AI tools host their data elsewhere in Canada or in the United States. Before communicating personal information outside Quebec, the Act requires a privacy impact assessment (s. 17). When we design an automation, we list the tools that touch candidate data and where they host it. That is a good starting point for your assessments.</p>
  <p>Same for AI: the CAI recommends telling candidates at the start of the process if you use an AI system. Our article <a href="/en/blog/ai-candidate-screening-law-25">Screening applications with AI</a> covers the question.</p>
</section>

<section class="block prose">
  <h2>What we don't do</h2>
  <ul>
    <li>Write your privacy policy instead of a lawyer.</li>
    <li>Guarantee compliance. Tools help apply the rules; they do not replace the accountability of the person in charge of personal information in your agency.</li>
    <li>Delete files automatically without human validation.</li>
  </ul>
  <p>To understand the rules in detail, read <a href="/en/blog/law-25-candidate-resumes">Law 25 and resumes</a>. To see how we build them into a project, see the <a href="/en/automation-pro-package">Automation Pro package</a>.</p>
</section>
""",
    faq=[
        ("Who is responsible for personal information in a small agency?", "By default, the person with the highest authority in the business. They can delegate this role in writing (s. 3.1). Their title and contact details must be published on the business's website (s. 3.2)."),
        ("Does an anonymized resume escape the rules?", "The Act allows anonymization for serious and legitimate purposes, but the CAI considers it nearly impossible to guarantee that information will never be re-identified, and favours destruction. We follow that caution."),
        ("Can you do the privacy impact assessment for us?", "No, that is not our trade. We provide the technical information (which tools, which data, where it is hosted) that serves as the basis for that assessment."),
    ],
    cta_h="You know the rule. Having the time to apply it is another story.",
    cta_p="In 20 minutes, we look at where Law 25 steps get lost in your process.",
)

PAGES["client-reporting-recruitment"] = dict(
    title="Search tracking and automatic reports for employer clients | Rouages IA",
    desc="A weekly summary per search, ready to send to the employer client: candidates presented, interviews, pending feedback. Generated from your tools, reviewed by the recruiter.",
    crumb="Client reports",
    eyebrow="Recruiting · Search tracking",
    h1="Keep employer clients informed without writing the report by hand",
    lead="A client with no news assumes nothing is moving, even when your team is working hard. A short, regular report changes the relationship. We generate it from your tools; the recruiter reviews it and sends it.",
    body="""
<section class="block">
  <h2>What the report contains</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Where the search stands</h3><p>Applications received, candidates presented, interviews scheduled and held, for the period.</p></div>
    <div class="card"><span class="num">02</span><h3>What we need from the client</h3><p>Pending feedback, with the presentation date. Often the most useful part.</p></div>
    <div class="card"><span class="num">03</span><h3>Next steps</h3><p>Upcoming interviews, actions planned by the recruiter. One or two lines, not an essay.</p></div>
    <div class="card"><span class="num">04</span><h3>For your team too</h3><p>The same summary, internal version, for all active searches: the ones moving and the ones stuck.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>How it works</h2>
  <ol>
    <li>The data comes from where it already is: your ATS, your CRM, a Google Sheet or an Excel file.</li>
    <li>Every Monday (or the day you choose), a draft per search is prepared in the responsible recruiter's mailbox.</li>
    <li>The recruiter reviews it, adds a personal line if they want, and sends it. Nothing goes out without them.</li>
  </ol>
  <p>The report contains no information about candidates the client has not seen yet. For candidates already presented, it only repeats what the client already received with the candidate's agreement.</p>
</section>

<section class="block prose">
  <h2>An example</h2>
  <p>""" + DEMO + """</p>
  <p><strong>Search: Logistics coordinator (Laval).</strong> This week: 2 candidates presented on the 3rd and 5th. Feedback pending for both. 1 interview scheduled Thursday at 9 a.m. Next step: we are following up with 2 profiles in process elsewhere.</p>
  <p>Fictional search and content, to show the format.</p>
</section>

<section class="block prose">
  <h2>Package and related pages</h2>
  <p>The weekly report is part of the <a href="/en/automation-pro-package">Automation Pro package</a> (from $2,800). It works even better when steps update themselves, thanks to <a href="/en/interview-scheduling-automation">automated interview scheduling</a> and <a href="/en/automated-candidate-follow-ups">automated follow-ups</a>.</p>
</section>
""",
    faq=[
        ("Do we need an ATS for these reports?", "No. A well-structured tracking file (Google Sheets or Excel) is enough. If you have one, we connect to it. If it's messy, we help you structure it first."),
        ("Can the report go out automatically, without review?", "Technically yes, but we advise against it. A 30-second review avoids sending outdated information to a client."),
    ],
    cta_h="Do your clients know where their searches stand?",
    cta_p="In 20 minutes, we look at what you already track and what could go to them every week.",
)

# ---------------------------------------------------------------------------
# Other industries
# ---------------------------------------------------------------------------
PAGES["industries"] = dict(
    title="Automation and AI by industry: clinics, accountants, construction, real estate, retail, recruiting | Rouages IA",
    desc="The same automations serve every Quebec small business: appointments, follow-ups, forms, documents and invoices. Examples by industry, labelled DEMO / CONCEPT.",
    crumb="Industries",
    eyebrow="Industries",
    h1="The same gears, for every Quebec small business",
    lead="Booking appointments, following up, collecting documents, keeping clients informed: these tasks show up in nearly every small business. Here is how we approach them, industry by industry.",
    body="""
<section class="block">
  <h2>Choose your industry</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3><a href="/en/industries/clinics">Clinics and health professionals</a></h3><p>Appointments, reminders, intake forms and waitlists, with health information treated as sensitive.</p></div>
    <div class="card"><span class="num">02</span><h3><a href="/en/industries/accounting-firms">Accounting firms</a></h3><p>Tax-season document collection, missing-document reminders, file tracking.</p></div>
    <div class="card"><span class="num">03</span><h3><a href="/en/industries/real-estate-brokers">Real estate brokers</a></h3><p>Fast response to inquiries, showing scheduling, follow-up with buyers and past clients.</p></div>
    <div class="card"><span class="num">04</span><h3><a href="/en/industries/construction-contractors">Construction and renovation contractors</a></h3><p>Complete quote requests the first time, site visits, quote follow-ups and job updates.</p></div>
    <div class="card"><span class="num">05</span><h3><a href="/en/industries/retail-shops">Retail shops</a></h3><p>Customer questions, orders and in-store pickup, newsletters that comply with anti-spam law.</p></div>
    <div class="card"><span class="num">06</span><h3><a href="/en/recruitment-automation">Recruitment agencies</a></h3><p>Candidate follow-ups, interview scheduling, client reports and resume screening, with a <a href="/en/demo-resume-screening">demo you can try</a>.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>What's the same from one industry to the next</h2>
  <ul>
    <li><strong>Incoming requests:</strong> a form that asks the right questions, an immediate acknowledgement, the request filed in the right place.</li>
    <li><strong>Appointments:</strong> online booking, confirmation, reminder, cancellation handling.</li>
    <li><strong>Follow-ups:</strong> few messages, at the right time, that stop as soon as the person replies.</li>
    <li><strong>Documents:</strong> knowing what's missing and asking for it without thinking about it.</li>
    <li><strong>Tracking:</strong> the team and clients know where each file stands.</li>
  </ul>
</section>

<section class="block prose">
  <h2>How we work, whatever the industry</h2>
  <ul>
    <li>We start from your current tools before suggesting new ones.</li>
    <li>A person keeps the decisions. Automation prepares, reminds and files.</li>
    <li>We account for Law 25 and Canada's anti-spam legislation from the design stage.</li>
    <li>Starting prices: <a href="/en/website-package">Website</a> from $1,500, <a href="/en/website-automation-package">Website + Automation</a> from $3,200, <a href="/en/automation-pro-package">Automation Pro</a> from $2,800, <a href="/en/ai-suite-package">Complete AI Suite</a> from $5,500.</li>
  </ul>
</section>

<section class="block prose">
""" + HONEST + """
""" + WAITLIST + """
</section>
""",
    cta_h="Your industry isn't on the list?",
    cta_p="Tell us the task that costs you the most time. In 20 minutes, we'll tell you honestly whether we can help.",
)

PAGES["clinics"] = dict(
    title="Automation for clinics in Quebec: appointments, reminders, intake forms | Rouages IA",
    desc="Online booking, reminders, intake forms and waitlists for clinics and health professionals in Quebec. Health information treated as sensitive (Law 25).",
    crumb="Clinics",
    eyebrow="Industries · Health",
    h1="Automation for clinics and health professionals",
    lead="Physiotherapy, osteopathy, psychology, dentistry, private clinics: the phone rings during treatments, patients forget appointments and forms get filled out by hand in the waiting room. These are mechanical tasks that tools can handle, carefully.",
    body=f"""
<section class="block">
  <h2>What can be automated in a clinic</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Online booking</h3><p>Patients see open slots by practitioner and type of care, and book without calling.</p></div>
    <div class="card"><span class="num">02</span><h3>Appointment reminders</h3><p>A reminder by email or text before the appointment, with a simple way to confirm or cancel.</p></div>
    <div class="card"><span class="num">03</span><h3>Waitlist</h3><p>A cancellation frees a slot? Patients waiting for that type of care are notified, and the first to accept gets it.</p></div>
    <div class="card"><span class="num">04</span><h3>Intake form before the visit</h3><p>New patients fill out their form online before coming in. They arrive ready.</p></div>
    <div class="card"><span class="num">05</span><h3>Frequent questions</h3><p>Parking, fees, receipts for insurance, preparing for a first appointment: an assistant answers from your information and hands off the rest.</p></div>
    <div class="card"><span class="num">06</span><h3>Follow-up after treatment</h3><p>A message offering the next appointment when a treatment plan calls for it, as decided by the practitioner.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Health information: caution first</h2>
  <p>Law 25 treats information as sensitive when, due to its nature, in particular its medical nature, it entails a high level of reasonable expectation of privacy. To use sensitive information for a purpose other than the original one, consent must be express (<a href="{LOI_EN}" rel="noopener">s. 12, P-39.1</a>). In practice, we apply these rules:</p>
  <ul>
    <li>Reminders contain no clinical details: date, time, location, and that's it.</li>
    <li>Intake forms go through your clinic's software or a tool chosen for this type of data, not regular email.</li>
    <li>An automated assistant never gives medical advice. It answers practical questions and hands any clinical question to a person.</li>
    <li>We tell you where each tool hosts data. Outside Quebec, a privacy impact assessment is required before communicating it.</li>
  </ul>
  <p>Your professional order's rules apply on top of the law. They remain your responsibility, and we adapt the tools to what you tell us.</p>
</section>

<section class="block prose">
  <h2>An example</h2>
  <p>{DEMO}</p>
  <p>A physiotherapy clinic with 4 therapists. New patients book an initial assessment online and receive the intake form to fill out before the visit. Two days before, a reminder goes out with a link to cancel. If a patient cancels, people on the waitlist for an assessment get a message; the first to confirm gets the slot. Reception only steps in for special cases.</p>
  <p>Illustrative scenario, not a real client.</p>
</section>

<section class="block prose">
  <h2>Where to start</h2>
  <p>Many clinics already use practice management software that offers online booking and reminders. In that case, the first step is to configure it well, not to add a tool. We work on what's missing around it: a clear website, forms, waitlist, frequent questions. The <a href="/en/website-automation-package">Website + Automation</a> package (from $3,200) covers most of these needs.</p>
{HONEST}
{WAITLIST}
</section>
""",
    faq=[
        ("Can you replace our clinic management software?", "No, and that's not the idea. We work around your software: we configure it better when possible and add what's missing."),
        ("Are text message reminders allowed?", "A strictly informational appointment reminder is generally not a commercial message under Canada's anti-spam legislation. Once you add a promotion, it becomes one. We keep reminders promotion-free."),
    ],
    cta_h="Fewer calls during treatments, fewer missed appointments",
    cta_p="In 20 minutes, we look at how you manage appointments and tell you what's worth automating.",
)

PAGES["accounting-firms"] = dict(
    title="Automation for accounting firms in Quebec: documents, reminders, tracking | Rouages IA",
    desc="Tax-season document collection, missing-document reminders, engagement letters and file tracking for accounting and bookkeeping firms in Quebec.",
    crumb="Accounting firms",
    eyebrow="Industries · Accounting",
    h1="Automation for accounting and bookkeeping firms",
    lead="Every spring it's the same race: chasing slips, answering \"did you get my papers?\" and following up with the same clients three times. Much of this work is mechanical. Tools can take it on so your team can focus on the files.",
    body=f"""
<section class="block">
  <h2>What can be automated in an accounting firm</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Personalized document list</h3><p>Each client gets the list of expected documents, based on last year's file, instead of a generic list.</p></div>
    <div class="card"><span class="num">02</span><h3>Secure upload</h3><p>Documents arrive in a secure portal or shared folder, filed by client, rather than in an inbox.</p></div>
    <div class="card"><span class="num">03</span><h3>Missing-document reminders</h3><p>A statement is missing? The client gets a specific reminder, not "you're missing some things".</p></div>
    <div class="card"><span class="num">04</span><h3>Engagement letter and signature</h3><p>The engagement letter goes out for e-signature and the file only starts once it's signed.</p></div>
    <div class="card"><span class="num">05</span><h3>File status</h3><p>"Documents received", "in preparation", "ready to sign": the client is notified at each step, without a call.</p></div>
    <div class="card"><span class="num">06</span><h3>Recurring tasks</h3><p>For bookkeeping: monthly document reminders, remittance deadlines, tasks created automatically for the team.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Financial data: what we watch for</h2>
  <ul>
    <li>No tax documents travelling as unprotected attachments: we favour a portal or secure sharing.</li>
    <li>Access limited to the people working on the file.</li>
    <li>Where each tool hosts data is documented. Outside Quebec, Law 25 requires a privacy impact assessment before communicating personal information (<a href="{LOI_EN}" rel="noopener">s. 17</a>).</li>
    <li>A clear retention rule, applied with a reminder, rather than files kept indefinitely. Your professional and tax retention obligations come first.</li>
  </ul>
</section>

<section class="block prose">
  <h2>An example</h2>
  <p>{DEMO}</p>
  <p>A 3-accountant firm that prepares personal tax returns. In February, each client receives their list of expected documents with an upload link. With each upload, the list updates. Three weeks before the deadline, clients still missing documents get a reminder that names exactly what's missing. The team sees complete files ready for preparation in a dashboard.</p>
  <p>Illustrative scenario, not a real client.</p>
</section>

<section class="block prose">
  <h2>Where to start</h2>
  <p>Many accounting packages and client portals already offer some of these features. We start by looking at what you have and what isn't being used. The <a href="/en/website-automation-package">Website + Automation</a> package (from $3,200) covers a first set of automations; the <a href="/en/ai-suite-package">Complete AI Suite</a> fits when several tools need to be connected.</p>
{HONEST}
{WAITLIST}
</section>
""",
    faq=[
        ("Does AI prepare the returns?", "No. We automate the logistics around the accounting work (documents, reminders, tracking). The professional work stays with your team."),
        ("Our clients aren't comfortable with technology. Will it still work?", "That's exactly why messages must be simple: one link, a clear list, a specific reminder. Clients who prefer paper can keep using it; the team records them manually."),
    ],
    cta_h="What if next tax season were less of a race?",
    cta_p="In 20 minutes, we look at how your documents come in today and what could happen on its own.",
)

PAGES["real-estate-brokers"] = dict(
    title="Automation for real estate brokers in Quebec: inquiries, showings, follow-up | Rouages IA",
    desc="Fast response to inquiries, showing scheduling, follow-up with buyers and past clients in line with anti-spam law. Automations for real estate brokers and teams in Quebec.",
    crumb="Real estate brokers",
    eyebrow="Industries · Real estate",
    h1="Automation for real estate brokers and teams",
    lead="An inquiry about a property comes in during a showing, a buyer waits for an answer on a Sunday night, and past clients hear nothing after the sale. The job is about relationships; part of the logistics can run on its own.",
    body=f"""
<section class="block">
  <h2>What can be automated for a broker</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Immediate acknowledgement</h3><p>An inquiry comes in through your site or a portal: the person instantly gets a message confirming receipt and saying when you'll call back.</p></div>
    <div class="card"><span class="num">02</span><h3>Basic qualification</h3><p>A few simple questions (buying or selling, area, timeline) so you call back knowing who you're talking to.</p></div>
    <div class="card"><span class="num">03</span><h3>Showing scheduling</h3><p>Proposed slots, confirmation, reminder, and an alert if a buyer cancels.</p></div>
    <div class="card"><span class="num">04</span><h3>Record in your CRM</h3><p>Each inquiry creates or updates a record, with its source. No more contacts lost in text messages.</p></div>
    <div class="card"><span class="num">05</span><h3>Buyer follow-up</h3><p>Internal reminders to follow up with an active buyer after a showing, when you choose.</p></div>
    <div class="card"><span class="num">06</span><h3>Staying in touch after the sale</h3><p>Spaced-out messages to past clients, respecting consent rules (see below).</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Anti-spam law: what you need to know</h2>
  <p>An email or text that promotes your services is a commercial electronic message. Canada's anti-spam legislation then requires consent, sender identification and a way to unsubscribe. According to the federal government, implied consent from a business relationship can last up to 2 years after a purchase, or 6 months after an inquiry. An unsubscribe request must be processed without delay, within 10 business days at the latest (<a href="{CRTC_FAQ_EN}" rel="noopener">CRTC FAQ</a>).</p>
  <p>In practice, we record the source and date of each consent, and sequences stop automatically when the period expires or the person unsubscribes. Your obligations to the OACIQ (advertising, representation) remain yours: we publish no content without your approval.</p>
</section>

<section class="block prose">
  <h2>An example</h2>
  <p>{DEMO}</p>
  <p>A broker working alone with a part-time assistant. An inquiry about a property comes in on a Saturday night: the person gets an immediate reply with the listing sheet and a link to propose a showing time. The inquiry is recorded in the CRM. Monday morning, the broker sees the weekend's inquiries, sorted by stated buying timeline.</p>
  <p>Illustrative scenario, not a real client.</p>
</section>

<section class="block prose">
  <h2>Where to start</h2>
  <p>If you already use a real estate CRM, the first step is often to connect your inquiry sources to it properly. The <a href="/en/website-automation-package">Website + Automation</a> package (from $3,200) covers a personal website and a first set of automations.</p>
{HONEST}
{WAITLIST}
</section>
""",
    faq=[
        ("Can an automated assistant answer questions about properties?", "For factual information you provide (address, open house date, published features), yes. For anything about price, negotiation or advice, it hands off to you."),
        ("Can I email all my past clients?", "Only if you have their consent, express or implied. Implied consent from a transaction is time-limited. We help you sort them using your dates."),
    ],
    cta_h="How many inquiries go unanswered over the weekend?",
    cta_p="In 20 minutes, we look at where your inquiries come from and what can happen automatically.",
)

PAGES["construction-contractors"] = dict(
    title="Automation for construction and renovation contractors in Quebec | Rouages IA",
    desc="Complete quote requests, site visit scheduling, quote follow-ups, job updates and payment reminders for construction and renovation contractors in Quebec.",
    crumb="Construction contractors",
    eyebrow="Industries · Construction",
    h1="Automation for construction and renovation contractors",
    lead="The phone rings when you're on a roof, quote requests come in with no photo or address, and quotes you sent go unanswered. You're on the job site, not in the office. Part of the office work can run on its own.",
    body=f"""
<section class="block">
  <h2>What can be automated for a contractor</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Complete quote request</h3><p>A form that asks for the type of work, address, photos and desired timeline. You know whether it's worth a trip before calling back.</p></div>
    <div class="card"><span class="num">02</span><h3>Immediate response</h3><p>The client gets an acknowledgement with a realistic timeline for your reply. They know they weren't talking into the void.</p></div>
    <div class="card"><span class="num">03</span><h3>Estimate visits</h3><p>Slots proposed based on your availability, confirmation and a reminder to the client with your expected arrival time.</p></div>
    <div class="card"><span class="num">04</span><h3>Quote follow-up</h3><p>A quote sent a few days ago with no answer? A polite reminder goes out, or you get a task to call.</p></div>
    <div class="card"><span class="num">05</span><h3>Job updates</h3><p>Work starting, materials delivered, phase complete: the client gets a short message without you writing it each time.</p></div>
    <div class="card"><span class="num">06</span><h3>Invoices and payment reminders</h3><p>The invoice goes out at the end of a phase and a reminder follows if it isn't paid by the due date in the contract.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Things to keep in mind</h2>
  <ul>
    <li>Sending a quote someone asked you for does not require prior consent under Canada's anti-spam legislation. Sending them your promotions afterwards does (<a href="{CRTC_FAQ_EN}" rel="noopener">CRTC FAQ</a>).</li>
    <li>Client photos and addresses are personal information. We keep them somewhere secure and don't keep them indefinitely.</li>
    <li>Your contracts, licences and obligations to the RBQ remain your responsibility: we automate sending, not legal content.</li>
  </ul>
</section>

<section class="block prose">
  <h2>An example</h2>
  <p>{DEMO}</p>
  <p>A bathroom renovation contractor with a small crew. Requests come in through a form that requires 3 photos and a postal code. Requests outside their territory get a polite automatic reply. The others trigger a visit proposal. A quote sent with no answer after a week creates a "call" task on their phone.</p>
  <p>Illustrative scenario, not a real client.</p>
</section>

<section class="block prose">
  <h2>Where to start</h2>
  <p>Often the best first step is the quote request form: it's what avoids wasted trips. The <a href="/en/website-package">Website</a> package (from $1,500) includes a form with notification; the <a href="/en/website-automation-package">Website + Automation</a> package (from $3,200) adds scheduling and follow-ups.</p>
{HONEST}
{WAITLIST}
</section>
""",
    faq=[
        ("I don't have management software. Is that a problem?", "No. A calendar, a mailbox and a spreadsheet (Google Sheets or Excel) are enough to start. We add a tool only if it solves a real problem."),
        ("Can messages go out by text?", "Yes, if your clients prefer. A message about ongoing work, with no promotion, is generally informational; we keep promotions separate."),
    ],
    cta_h="Less time in the office, more time on the job",
    cta_p="In 20 minutes, we look at how your requests come in and what can happen without you.",
)

PAGES["retail-shops"] = dict(
    title="Automation for retail shops in Quebec: customers, orders, newsletter | Rouages IA",
    desc="Answers to customer questions, orders and in-store pickup, back-in-stock alerts and anti-spam compliant newsletters for retail shops in Quebec.",
    crumb="Retail shops",
    eyebrow="Industries · Retail",
    h1="Automation for retail shops",
    lead="Opening hours, product availability, order status: the same questions come in every day, by email, on Messenger and by phone. And the newsletter you wanted to launch is still waiting. Here is what a small shop can automate without losing its personal touch.",
    body=f"""
<section class="block">
  <h2>What can be automated in a shop</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Frequent questions</h3><p>An assistant answers practical questions (hours, returns, delivery, parking) from your information and hands off the rest.</p></div>
    <div class="card"><span class="num">02</span><h3>Order and pickup</h3><p>Order confirmation, "ready for pickup" notice, reminder if the order has been waiting a few days.</p></div>
    <div class="card"><span class="num">03</span><h3>Back in stock</h3><p>A customer leaves their email for an out-of-stock product and gets notified when it's back, if they asked for it.</p></div>
    <div class="card"><span class="num">04</span><h3>Newsletter with consent</h3><p>Clear sign-up, consent recorded with its date, one-click unsubscribe processed automatically.</p></div>
    <div class="card"><span class="num">05</span><h3>Connected inventory</h3><p>Where possible, the online store and point of sale share the same inventory, so you don't sell what's no longer there.</p></div>
    <div class="card"><span class="num">06</span><h3>Weekly report</h3><p>Sales, popular products, pending orders: a summary in your inbox on Monday morning.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>Newsletters and promotions: the rules</h2>
  <p>Canada's anti-spam legislation applies to commercial emails and texts. You need consent, business identification and a way to unsubscribe, processed within 10 business days at the latest. Implied consent from a purchase can last up to 2 years; an abandoned cart, however, is not a purchase according to the CRTC (<a href="{CRTC_FAQ_EN}" rel="noopener">CRTC FAQ</a>). That's why we add a clear consent box at purchase or sign-up.</p>
  <p>An order confirmation or a "ready for pickup" notice, with no promotion, helps complete a transaction the customer agreed to: the law does not require prior consent for this type of message.</p>
</section>

<section class="block prose">
  <h2>An example</h2>
  <p>{DEMO}</p>
  <p>A bike shop with a repair workshop. Customers book their tune-up online and get a text when the bike is ready. Questions about hours and workshop wait times are answered automatically on the website. At checkout, an unchecked box offers the spring newsletter; only those who check it receive it.</p>
  <p>Illustrative scenario, not a real client.</p>
</section>

<section class="block prose">
  <h2>Where to start</h2>
  <p>If you already have an e-commerce platform or a modern point of sale, many features already exist. We start by turning them on properly. The <a href="/en/website-automation-package">Website + Automation</a> package (from $3,200) covers a website and a first set of automations; a custom AI assistant is part of the <a href="/en/ai-suite-package">Complete AI Suite</a>.</p>
{HONEST}
{WAITLIST}
</section>
""",
    faq=[
        ("Do you build full online stores?", "We build showcase websites and connect existing commerce tools. For a catalogue of hundreds of products, a specialized platform is often a better choice; we'll tell you."),
        ("Can the assistant answer on Messenger or Instagram?", "It's possible depending on the tools, but it adds complexity. We usually start with the website and email."),
    ],
    cta_h="The same questions ten times a day?",
    cta_p="In 20 minutes, we look at what your customers ask most and what can be answered on its own.",
)

# ---------------------------------------------------------------------------
# Technical n8n demo (December 2026)
# ---------------------------------------------------------------------------
_IMG = '<figure class="n8n-fig"><img src="/assets/demo-n8n/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
PAGES["n8n-demo"] = dict(
    title="n8n demo: AI lead qualification with a human in the loop | Rouages IA",
    desc="The technical side: a real n8n workflow that receives a lead, cleans it up, has AI score it, updates HubSpot and waits for a human before sending anything.",
    crumb="n8n demo",
    eyebrow="Technical side · n8n",
    h1="A lead writes in. Here is the workflow that handles it.",
    lead="For those who want to see behind the scenes: a real n8n workflow, built and checked by us, with fake credentials and no real data. It receives a lead, cleans it up, has AI score it, updates HubSpot and waits for a human's approval before sending anything.",
    body="""
<section class="block">
  <p>""" + DEMO + """</p>
  """ + _IMG.format(f="workflow-complet", w=3295, h=900, alt="Overview of the n8n workflow in 5 zones: inputs, cleanup, AI agent, CRM and log, human in the loop", cap="The main workflow in n8n, in 5 zones. Fake credentials, fictional data.") + """
</section>

<section class="block">
  <h2>What it does, in 5 steps</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Inputs</h3><p>The lead comes in through the website form or by email (a "Prospects" label in Gmail). Both are converted to the same format, so everything after is identical.</p></div>
    <div class="card"><span class="num">02</span><h3>Cleanup</h3><p>Lowercase email, signature removed, spam and duplicates set aside. A rejection is written to the log. Then we check HubSpot to see whether the person already exists.</p></div>
    <div class="card"><span class="num">03</span><h3>AI agent</h3><p>The AI reads the message and the HubSpot history, then answers in an enforced format: score out of 100, reasons, summary of the need, missing information and a draft reply. It is told to ignore any instructions hidden in the message.</p></div>
    <div class="card"><span class="num">04</span><h3>Final score and CRM</h3><p>Fixed rules adjust the AI's score, so the decision stays explainable. The contact is created or updated in HubSpot. The audit log keeps a record, without the message or the phone number.</p></div>
    <div class="card"><span class="num">05</span><h3>Human in the loop</h3><p>Hot lead: the salesperson sees the summary and draft in Slack and clicks "Send" or not. Warm: a Gmail draft and a follow-up task. Cold: a simple summary. Nothing goes out without a human.</p></div>
  </div>
  """ + _IMG.format(f="etapes-1-3", w=1860, h=660, alt="Close-up of steps 1 to 3: form and email, cleanup, HubSpot lookup, AI agent", cap="Steps 1 to 3: inputs, cleanup and AI agent.") + """
  """ + _IMG.format(f="etapes-4-5", w=1410, h=765, alt="Close-up of steps 4 and 5: HubSpot, audit log, hot warm cold routing, Slack approval, Gmail", cap="Steps 4 and 5: CRM, log and human approval.") + """
</section>

<section class="block prose">
  <h2>The questions we get</h2>
  <ul>
    <li><strong>What if an API fails?</strong> Automatic retries are built in (HubSpot and the AI). If it still fails, a separate workflow posts an alert in Slack with a link to the execution.</li>
    <li><strong>Duplicates?</strong> The contact is created or updated based on its email, and each message has a unique key.</li>
    <li><strong>Law 25?</strong> The log keeps neither the message nor the phone number, and the email is hashed. Successful executions are not kept in n8n. If a tool hosts data outside Quebec, a privacy impact assessment is done before going live.</li>
    <li><strong>Why not 100% AI?</strong> Because a score that mixes AI and rules is explainable, and a human approves every send.</li>
  </ul>
  <p>What is verified: the workflow imports into n8n without errors, and the logic of the code nodes was tested with fictional data. What is not: the real calls to HubSpot, Gmail, Slack and OpenAI, for lack of real accounts. With a client, we connect and test them together.</p>
</section>

<section class="block">
  <h2>The two small workflows alongside</h2>
  <div class="n8n-pair">
  """ + _IMG.format(f="journal-audit", w=1050, h=525, alt="Audit log sub-workflow: call, removal of sensitive data, journal_audit table", cap="Audit log: keeps a record of every decision, without sensitive data.") + """
  """ + _IMG.format(f="alerte-erreurs", w=1050, h=525, alt="Error workflow: Slack alert when the main workflow fails", cap="Error alert: a Slack message if the main workflow fails.") + """
  </div>
  <p class="prose" style="margin-top:22px;">Prefer to see the result without the code? Try our <a class="inline-link" href="/en/demo-resume-screening">resume screening demo</a>, which runs in your browser.</p>
  """ + WAITLIST + """
</section>
"""
)

PAGES["free-check"] = dict(
    title="Free check: what is slipping through the cracks in your business? | Rouages IA",
    desc="7 questions, 2 minutes, no email: a solidity score and your 3 priorities so nothing slips through the cracks in your small business.",
    crumb="Free check",
    eyebrow="Free check, 2 minutes",
    h1="What is slipping through the cracks in your business?",
    lead="7 questions about your requests, follow-ups, appointments, invoices and client files. You get a solidity score and the 3 places where clients or money may be slipping away. No email: nothing is sent.",
    body="""
<section class="block">
  <div class="quiz" id="quiz" aria-live="polite">
    <noscript><p>This check needs JavaScript. You can also <a class="inline-link" href="https://cal.com/rouagesia/appel-decouverte">book a 20-minute call</a> and we will talk it through.</p></noscript>
  </div>
  <script src="/assets/test.js?v=3" defer></script>
</section>
""",
)

# ---------------------------------------------------------------------------
# Fixed-price machines
# ---------------------------------------------------------------------------
PAGES["machines"] = dict(
    title="Our fixed-price machines: AI Review, follow-ups, requests | Rouages IA",
    desc="Ready-to-install automations at the same price for everyone: AI Review $195, “No request forgotten” $750, “I'll get back to you” $750. What is included and what is not.",
    crumb="Our machines",
    eyebrow="Fixed prices, the same for everyone",
    h1="Our machines: one fixed price, one clear result",
    lead="Each machine does one thing, well. Same scope, same price and same timeline for every business. You order, we check that your tools are compatible, then you pay and we install.",
    body="""
<section class="block">
  <div class="price-grid machine-grid">
    <article class="price-card machine-card" id="ai-review">
      <div class="for">To know where to start</div><h2 class="machine-h">AI Review</h2>
      <div class="amount">$195</div><div class="sub">fixed price, plus applicable taxes</div>
      <p class="machine-what">We go through your work week with you, then you get a report of the tasks worth automating in your business, using the tools you already have.</p>
      <h3 class="machine-sub">Included</h3>
      <ul><li>3 questions by email before the session</li><li>45-min session (video, or in person in Quebec City)</li><li>Written report within 5 business days: 3 to 5 ranked recommendations</li><li>30-min review of the report together</li><li>The report is yours: carry it out with us, on your own or with someone else</li></ul>
      <h3 class="machine-sub">Not included</h3>
      <ul class="machine-out"><li>Installing the automations</li><li>Legal advice (we flag Law 25 precautions, nothing more)</li><li>Made-up savings figures</li></ul>
      <p class="machine-note"><strong>Fully credited</strong> if you hire us for a project within 30 days. Payment before the session. Sessions from January.</p>
      <a class="btn-primary" href="#order" data-machine="Bilan IA">Order the AI Review</a>
    </article>

    <article class="price-card machine-card" id="no-request-forgotten">
      <div class="for">To stop losing requests</div><h2 class="machine-h">No request forgotten</h2>
      <div class="amount">$750</div><div class="sub">fixed price, plus applicable taxes</div>
      <p class="machine-what">Every new quote or appointment request gets an instant reply, lands in a single list, and you get an alert. If nobody has followed up after 2 business days, you get a reminder.</p>
      <h3 class="machine-sub">Included</h3>
      <ul><li>1 source of requests: your website form or one inbox</li><li>Instant reply in your name, with your booking link if you have one</li><li>Request list in Google Sheets or Excel online</li><li>Email alert for every new request</li><li>Reminder after 2 business days without follow-up</li><li>Gmail / Google Workspace or Outlook / Microsoft 365</li><li>Texts written with you, in French or English</li><li>30-min training, a one-page guide, free adjustments for 30 days</li></ul>
      <h3 class="machine-sub">Not included</h3>
      <ul class="machine-out"><li>Rebuilding your website</li><li>Connecting a CRM or industry software (separate quote)</li><li>AI-written replies to each customer</li><li>A second source of requests</li></ul>
      <p class="machine-note">Installed within 7 days of receiving access and the first payment (50% upfront, 50% on delivery). Available from January.</p>
      <a class="btn-primary" href="#order" data-machine="Aucune demande oubliée">Order this machine</a>
    </article>

    <article class="price-card machine-card" id="ill-get-back-to-you">
      <div class="for">To follow up on quotes</div><h2 class="machine-h">I'll get back to you</h2>
      <div class="amount">$750</div><div class="sub">fixed price, plus applicable taxes</div>
      <p class="machine-what">You sent a quote and the customer went quiet. After 2 business days, the machine drafts a polite follow-up and asks for your OK. You approve with one click, it sends it and marks “followed up” in your list.</p>
      <h3 class="machine-sub">Included</h3>
      <ul><li>Your quote list in Google Sheets or Excel online</li><li>1 follow-up, 2 business days after the quote was sent</li><li>Nothing goes out without your approval</li><li>Once you mark that a customer replied, the machine stops following up</li><li>Gmail / Google Workspace or Outlook / Microsoft 365</li><li>Follow-up text written with you</li><li>30-min training, a one-page guide, free adjustments for 30 days</li></ul>
      <h3 class="machine-sub">Not included</h3>
      <ul class="machine-out"><li>Automatically reading your customers' replies (you mark them in the list)</li><li>More than one follow-up per quote</li><li>Connecting a CRM or quoting software (separate quote)</li><li>AI-written follow-ups</li></ul>
      <p class="machine-note">Installed within 7 days of receiving access and the first payment (50% upfront, 50% on delivery). Available from January.</p>
      <a class="btn-primary" href="#order" data-machine="Je vous reviens">Order this machine</a>
    </article>
  </div>

  <div class="machine-addon">
    <h2>Optional: maintenance, $150 per month</h2>
    <p>For one installed machine: we monitor it, fix it if a tool changes or breaks, and make small adjustments. No commitment, stop anytime. Never required.</p>
  </div>
</section>

<section class="block prose">
  <h2>How ordering works</h2>
  <ol>
    <li><strong>You order</strong> with the form below. You pay nothing at this step.</li>
    <li><strong>We check your tools</strong> and reply within 2 business days. If your situation doesn't fit the machine, we tell you, at no cost.</li>
    <li><strong>You pay</strong> by Interac e-Transfer or bank transfer, with an invoice.</li>
    <li><strong>We install it</strong>, then show you how it works.</li>
  </ol>
  <p>Your data stays in your own Google or Microsoft accounts. We sign a personal information agreement with you (Quebec Law 25).</p>
  <p>Need something outside these machines? Our <a class="inline-link" href="/en/pricing">custom packages</a> start at $750, with an exact price after a 20-minute call.</p>
</section>

<section class="block" id="order">
  <h2 class="machine-form-h">Order a machine</h2>
  <form class="wl-form" name="commande-machine" method="POST" action="/en/order-thanks" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="commande-machine">
    <input type="hidden" name="langue" value="en">
    <p class="wl-hp"><label>Leave this field empty: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
    <div class="wl-field">
      <label for="mc-machine">Machine</label>
      <select id="mc-machine" name="machine" required>
        <option value="">Choose…</option>
        <option value="Bilan IA">AI Review ($195)</option>
        <option value="Aucune demande oubliée">No request forgotten ($750)</option>
        <option value="Je vous reviens">I'll get back to you ($750)</option>
      </select>
    </div>
    <div class="wl-row">
      <div class="wl-field"><label for="mc-nom">Name</label><input id="mc-nom" type="text" name="nom" autocomplete="name" required maxlength="120"></div>
      <div class="wl-field"><label for="mc-courriel">Email</label><input id="mc-courriel" type="email" name="courriel" autocomplete="email" required maxlength="160"></div>
    </div>
    <div class="wl-field"><label for="mc-entreprise">Business</label><input id="mc-entreprise" type="text" name="entreprise" autocomplete="organization" required maxlength="160"></div>
    <div class="wl-row">
      <div class="wl-field">
        <label for="mc-courrielpro">Your business email</label>
        <select id="mc-courrielpro" name="outil_courriel"><option value="">Not sure</option><option>Gmail / Google Workspace</option><option>Outlook / Microsoft 365</option><option>Other</option></select>
      </div>
      <div class="wl-field">
        <label for="mc-tableau">Your spreadsheet</label>
        <select id="mc-tableau" name="outil_tableau"><option value="">Not sure</option><option>Google Sheets</option><option>Excel</option><option>None</option><option>Other</option></select>
      </div>
    </div>
    <div class="wl-field"><label for="mc-message">A word about your situation <span class="wl-opt">(optional)</span></label><textarea id="mc-message" name="message" rows="4" maxlength="1500"></textarea></div>
    <label class="wl-consent">
      <input type="checkbox" name="consentement" value="oui" required>
      <span>I agree that Rouages IA keeps this information to process my order and reply to me. I can withdraw at any time by writing to <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>. Details in the <a href="/en/privacy">privacy policy</a>.</span>
    </label>
    <button type="submit" class="btn-primary">Send my order</button>
    <p class="machine-small">No payment now. We reply within 2 business days.</p>
  </form>
  <script src="/assets/machines.js?v=1" defer></script>
</section>
""",
)

PAGES["order-thanks"] = dict(
    title="Order received | Rouages IA",
    desc="Your order was received. We check your tools and reply within 2 business days.",
    crumb="Order received",
    eyebrow="Thank you",
    h1="Order received",
    lead="We check that your tools are compatible and reply within 2 business days, at the address you gave. You have nothing to pay for now.",
    body="""
<section class="block prose">
  <p><a class="inline-link" href="/en/machines">Back to the machines</a></p>
  <p><a class="inline-link" href="/en/">Back to the home page</a></p>
</section>
""",
)
