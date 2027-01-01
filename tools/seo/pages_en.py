# English page content. Voice: "we / Rouages IA". No invented numbers, clients or testimonials.

PAGES = {}

PAGES["recruitment-automation"] = dict(
    title="Recruitment Agency Automation in Quebec | Rouages IA",
    desc="Automated candidate follow-ups, pre-screening, interview reminders and job order tracking for independent recruitment and staffing agencies in Quebec and Canada. Automation Pro: from $2,800.",
    crumb="Recruitment automation",
    eyebrow="Industries · Recruitment",
    h1="Automation for recruitment agencies",
    lead="You run an agency of 5 to 50 people. Your recruiters spend a good part of every week following up, sorting, copy-pasting and scheduling. We build the automations that take care of that repetitive work, connected to the tools you already use.",
    body="""
<section class="block">
  <h2>What we automate in an agency</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Receiving and sorting applications</h3><p>A résumé arrives by email or through a form: the candidate record is created, key details are extracted, and the application is filed under the right job order.</p></div>
    <div class="card"><span class="num">02</span><h3>Pre-screening</h3><p>Candidates answer a few questions you define (availability, licences, salary expectations). The recruiter gets a clear summary. The decision stays theirs.</p></div>
    <div class="card"><span class="num">03</span><h3>Automatic follow-ups</h3><p>A candidate hasn't replied in a few days? A client hasn't given feedback on a submittal? A polite follow-up goes out on its own, at the right time.</p></div>
    <div class="card"><span class="num">04</span><h3>Interview scheduling</h3><p>Booking link, confirmation to the candidate and the client, reminder the day before. No more email back-and-forth to find a time slot.</p></div>
    <div class="card"><span class="num">05</span><h3>Job order tracking</h3><p>When a stage changes (submittal, interview, offer), the team is notified in Slack, Teams or by email, with no manual update.</p></div>
    <div class="card"><span class="num">06</span><h3>Weekly report</h3><p>Every Monday, a pipeline summary per job order is ready to send to your employer clients or your team.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>With the tools you already have</h2>
  <p>We don't ask you to switch systems. We start from your ATS or CRM, Outlook or Gmail, Google Sheets or Excel, your calendar and your team chat.</p>
  <p>If a tool has an API or integrations (Zapier, Make, n8n), we can usually connect to it. If we can't, we tell you during the discovery call, before you pay anything.</p>
</section>

<section class="block prose">
  <h2>People keep the decisions</h2>
  <p>Our automations prepare the work; they don't replace your recruiters' judgment. By default, no candidate is rejected automatically: the system sorts, summarizes and follows up, then a person decides.</p>
  <p>That's an ethical choice, and a prudent one. In Quebec, an organization that makes a decision based exclusively on automated processing must inform the person concerned.</p>
</section>

<section class="block prose">
  <h2>Candidate data and Quebec's Law 25</h2>
  <p>A recruitment agency handles a lot of personal information. When we build an automation, we take that into account:</p>
  <ul>
    <li>we collect only what the process needs;</li>
    <li>we limit access to the people who need it;</li>
    <li>we tell you where the data is hosted. If it leaves Quebec (for example in a US-based tool), Law 25 requires a privacy impact assessment before it is communicated;</li>
    <li>we document what each automation does, so you can answer a candidate's questions.</li>
  </ul>
  <div class="notice"><strong>Please note:</strong> we are not lawyers. We configure tools carefully, but your privacy policy should be reviewed by a professional.</div>
</section>

<section class="block prose">
  <h2>How it works</h2>
  <ol>
    <li><strong>Discovery (20 minutes):</strong> you show us where your team loses time. We identify what is worth automating and what isn't.</li>
    <li><strong>Design:</strong> a written plan with the chosen tools and what each automation will do.</li>
    <li><strong>Build:</strong> usually 2 to 3 weeks, depending on integrations.</li>
    <li><strong>Launch:</strong> testing with real cases, a short training session, then adjustments based on actual use.</li>
  </ol>
</section>

<section class="block">
  <h2>Pricing</h2>
  <div class="price-grid">
    <div class="price-card">
      <div class="for">Recruitment agencies</div>
      <h3>Automation Pro</h3>
      <div class="from">From</div><div class="amount">$2,800</div><div class="sub">one-time payment, plus taxes</div>
      <ul><li>Automated candidate tracking</li><li>Follow-ups after X days without a reply</li><li>Qualification of incoming requests</li><li>Real-time team notifications</li><li>Integration with your current tracking tools</li><li>Optional monthly maintenance: from $150/month</li></ul>
      <a class="btn-ghost" href="/en/automation-pro-package">See the package</a>
    </div>
    <div class="price-card">
      <div class="for">Broader needs</div>
      <h3>Complete AI Suite</h3>
      <div class="from">From</div><div class="amount">$5,500</div><div class="sub">depending on project scope</div>
      <ul><li>Several connected automations</li><li>Full CRM integration</li><li>Custom AI agent / chatbot</li><li>Team training</li><li>6 months of priority support</li></ul>
      <a class="btn-ghost" href="/en/ai-suite-package">See the package</a>
    </div>
  </div>
  <p class="prose" style="margin-top:22px;color:var(--muted);">Want to see what it looks like? Try our <a class="inline-link" href="/en/demo-resume-screening">interactive resume screening demo</a>, browse our <a class="inline-link" href="/en/use-cases">recruitment use cases</a> (DEMO / CONCEPT) or the <a class="inline-link" href="/en/ai-agent-recruiting">AI agent for recruiters</a> page.</p>
  <p class="prose" style="color:var(--muted);">Details by task: <a class="inline-link" href="/en/interview-scheduling-automation">interview scheduling</a>, <a class="inline-link" href="/en/automated-candidate-follow-ups">automated follow-ups</a>, <a class="inline-link" href="/en/client-reporting-recruitment">reports to employer clients</a> and <a class="inline-link" href="/en/law-25-recruitment-agencies">Law 25 day to day</a>.</p>
</section>
<section class="block prose">
  <p>Thinking about AI for resume screening? Our article <a href="/en/blog/ai-candidate-screening-law-25">AI candidate screening and Law 25</a> explains the rules to follow in Quebec.</p>
</section>
""",
    cta_h="How many hours do your recruiters spend on follow-ups?",
    cta_p="In 20 minutes, we look at your process and tell you honestly what is worth automating.",
)

PAGES["ai-agent-recruiting"] = dict(
    title="AI Agent and Chatbot for Recruitment Agencies | Rouages IA",
    desc="A bilingual AI agent that answers candidates and clients 24/7, pre-screens, books meetings and hands off to your team. Built in Quebec for recruitment and staffing agencies.",
    crumb="AI agent for recruiting",
    eyebrow="AI agents",
    h1="An AI agent for your recruitment agency",
    lead="A classic chatbot follows a script. An AI agent understands the question, looks for the answer in your own information and can take action: book a meeting, create a record or notify a recruiter. We build it to measure, in English and French.",
    body="""
<section class="block">
  <h2>What an AI agent can do for you</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Answer candidates, evenings included</h3><p>Questions about a role, the hiring steps or the documents to provide: the agent answers from your information, not from the internet.</p></div>
    <div class="card"><span class="num">02</span><h3>Pre-screen</h3><p>It asks the questions you chose and sends a summary to the recruiter in charge of the job order.</p></div>
    <div class="card"><span class="num">03</span><h3>Book meetings</h3><p>It offers slots from your calendar and sends the confirmation.</p></div>
    <div class="card"><span class="num">04</span><h3>Welcome employers</h3><p>A company looking for staff gets an immediate first answer, and your team receives its contact details and needs.</p></div>
    <div class="card"><span class="num">05</span><h3>Hand off</h3><p>As soon as a question falls outside its role, the agent notifies someone on your team instead of improvising.</p></div>
    <div class="card"><span class="num">06</span><h3>Bilingual</h3><p>It replies in the visitor's language, English or French.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>What it doesn't do</h2>
  <ul>
    <li>It doesn't make hiring decisions or reject candidates.</li>
    <li>It doesn't promise anything you haven't written yourself (salary, timelines, guarantees).</li>
    <li>It doesn't pretend to be human: visitors know they're talking to an AI assistant.</li>
  </ul>
</section>

<section class="block prose">
  <h2>How we build it</h2>
  <ol>
    <li><strong>Knowledge base:</strong> your open roles, your process, your policies and your answers to common questions.</li>
    <li><strong>Rules:</strong> what it can do on its own, what it must hand off and to whom.</li>
    <li><strong>Tone:</strong> the way you speak, in English and French.</li>
    <li><strong>Integrations:</strong> calendar, CRM or ATS, and notifications to your team.</li>
    <li><strong>Testing:</strong> we try dozens of real, difficult questions before launch.</li>
  </ol>
</section>

<section class="block prose">
  <h2>What it costs</h2>
  <p>A custom AI agent is part of the <a href="/en/ai-suite-package">Complete AI Suite</a> (from $5,500, depending on scope). AI model usage fees are extra and depend on conversation volume. We estimate them with you during discovery, so there are no surprises.</p>
  <p>If you'd rather start by automating follow-ups and tracking, without a conversational agent, the <a href="/en/automation-pro-package">Automation Pro package</a> (from $2,800) is a better starting point.</p>
</section>
<section class="block prose">
  <p>Before using AI to screen candidates in Quebec, read our article <a href="/en/blog/ai-candidate-screening-law-25">AI candidate screening and Law 25</a>: what to tell candidates, and why a person keeps the final decision.</p>
</section>
""",
    cta_h="See whether an AI agent makes sense for your agency",
    cta_p="Sometimes the answer is no, and a simple automation is enough. We'll tell you.",
)

PAGES["pricing"] = dict(
    title="Pricing: Websites, Automations and AI Agents | Rouages IA",
    desc="Starting prices, one-time payment: Website from $1,500, Website + Automation from $3,200, Automation Pro from $2,800, Complete AI Suite from $5,500.",
    crumb="Pricing",
    eyebrow="Packages and pricing",
    h1="Our pricing",
    lead="Four packages, each a one-time payment, plus an entry point from $750, for small businesses in any industry. Posted prices are starting prices: the exact price is set after a 20-minute call and written in the proposal, before any payment. For now, we don't take online payments: we start with a call. Prices are in Canadian dollars, plus applicable taxes.",
    body="""
<section class="block">
  <h2>The four packages</h2>
  <div class="price-grid">
    <div class="price-card">
      <div class="for">Online presence</div><h3>Website</h3>
      <div class="from">From</div><div class="amount">$1,500</div><div class="sub">one-time payment</div>
      <ul><li>Custom showcase site, up to 5 pages</li><li>Contact form with notification</li><li>Mobile, tablet and desktop</li><li>Launch included</li><li>Delivered in 5 to 10 business days</li><li>30 days of minor adjustments</li></ul>
      <a class="btn-ghost" href="/en/website-package">Details</a>
    </div>
    <div class="price-card">
      <div class="for">Website and first automations</div><h3>Website + Automation</h3>
      <div class="from">From</div><div class="amount">$3,200</div><div class="sub">one-time payment</div>
      <ul><li>Everything in Website</li><li>Automated online booking</li><li>Up to 3 automations</li><li>Calendar and email integration</li><li>1 month of priority support</li><li>Delivered in 2 to 3 weeks</li></ul>
      <a class="btn-ghost" href="/en/website-automation-package">Details</a>
    </div>
    <div class="price-card">
      <div class="for">You already have a website</div><h3>Automation Pro</h3>
      <div class="from">From</div><div class="amount">$2,800</div><div class="sub">one-time payment</div>
      <ul><li>Automated tracking of your clients or files</li><li>Follow-ups after X days without a reply</li><li>Qualification of incoming requests</li><li>Team notifications</li><li>Connected to your current tools</li><li>Optional monthly maintenance: from $150/month</li></ul>
      <a class="btn-ghost" href="/en/automation-pro-package">Details</a>
    </div>
    <div class="price-card">
      <div class="for">Custom projects</div><h3>Complete AI Suite</h3>
      <div class="from">From</div><div class="amount">$5,500</div><div class="sub">depending on scope</div>
      <ul><li>Several connected automations</li><li>Full CRM integration</li><li>Custom AI agent / chatbot</li><li>Team training</li><li>6 months of priority support</li></ul>
      <a class="btn-ghost" href="/en/ai-suite-package">Details</a>
    </div>
  </div>
  <p class="price-note">Exact price after a 20-minute call. Plus applicable taxes.</p>
</section>

<section class="block">
  <h2>To start small, or after delivery</h2>
  <p class="machine-link">Prefer a fixed price, no call needed? Our <a class="inline-link" href="/en/machines/">fixed-price machines</a> cost the same for everyone: AI Review $195, “No request forgotten” and “I'll get back to you” $750 each.</p>
  <div class="price-grid price-grid-2">
    <div class="price-card">
      <div class="for">Entry point</div><h3>First Automation</h3>
      <div class="from">From</div><div class="amount">$750</div><div class="sub">one-time payment</div>
      <ul><li>One repetitive task automated</li><li>Chosen with you during the call</li><li>Connected to your current tools</li><li>Delivered in about one week</li><li>A good way to test before a bigger project</li></ul>
      <a class="btn-ghost" href="#" data-cal-link="rouagesia/appel-decouverte" data-cal-config='{"layout":"month_view"}'>Book a call</a>
    </div>
    <div class="price-card">
      <div class="for">Add-on to any package</div><h3>Monthly Maintenance</h3>
      <div class="from">From</div><div class="amount">$150</div><div class="sub">per month, optional</div>
      <ul><li>Monitoring of your automations</li><li>Fixes if a tool changes or breaks</li><li>Small adjustments as needed</li><li>No long-term commitment</li></ul>
      <a class="btn-ghost" href="#" data-cal-link="rouagesia/appel-decouverte" data-cal-config='{"layout":"month_view"}'>Book a call</a>
    </div>
  </div>
</section>

<section class="block">
  <h2>Compare at a glance</h2>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Package comparison"><table>
    <tr><th><span class="sr-only">Included</span></th><th>Website</th><th>Website + Auto</th><th>Automation Pro</th><th>AI Suite</th></tr>
    <tr><td>Website</td><td>Yes</td><td>Yes</td><td>No</td><td>Depends on scope</td></tr>
    <tr><td>Automations</td><td>Form notification</td><td>Up to 3</td><td>Tracking, follow-ups, qualification</td><td>Several, connected</td></tr>
    <tr><td>AI agent</td><td>No</td><td>No</td><td>No</td><td>Yes</td></tr>
    <tr><td>Included support</td><td>30 days of adjustments</td><td>1 month</td><td>Optional maintenance</td><td>6 months</td></tr>
    <tr><td>Typical timeline</td><td>5 to 10 business days</td><td>2 to 3 weeks</td><td>Set during discovery</td><td>Set during discovery</td></tr>
  </table></div>
</section>

<section class="block prose">
  <h2>After delivery</h2>
  <p>You own your website and automations once the project is paid in full and delivered. If you'd like us to stay involved (adjustments, new automations, priority support), monthly maintenance is available from $150/month, depending on your needs.</p>
  <p>Add-on service: optimizing your website to be cited by AI tools (ChatGPT, Perplexity, Google AI Overviews). Let's discuss it on the call.</p>
  <p>Some third-party tools (CRM hosting, a Zapier or Make subscription, AI model usage fees) have their own costs. We list them with you before we start.</p>
  <p>Questions about payment, timelines or ownership? See the <a href="/en/faq">FAQ</a> and our <a href="/en/terms">terms</a>.</p>
</section>
""",
    cta_h="Not sure which package fits?",
    cta_p="Describe your situation in 20 minutes. We'll recommend the smallest package that solves your problem.",
)

PAGES["use-cases"] = dict(
    title="Small Business Automation Use Cases (DEMO / CONCEPT) | Rouages IA",
    desc="Seven automation concepts for Quebec small businesses: quote requests, appointments, missing documents, plus four recruiting examples. Demonstrations, not tied to a real client.",
    crumb="Use cases",
    eyebrow="Demos · Concepts",
    h1="Use cases",
    lead="Here is how we would approach common pain points in a small business, first in any industry, then in a recruitment agency. Each example describes the problem, how the automation works and what stays in your team's hands.",
    body="""
<div class="notice"><strong>DEMO / CONCEPT.</strong> These examples are demonstration concepts. They do not describe a real client and contain no measured results.</div>
<a class="demo-card" href="/en/demo-resume-screening"><span class="tag-demo">Interactive demo · Try it</span><span class="demo-card-h">Screen 4 fictional resumes yourself</span><span class="demo-card-p">Set your criteria, run the screening and see each application's score, summary and interview questions. Nothing is sent.</span><span class="btn-primary">Try the demo ›</span></a>

<section class="block prose">
  <span class="tag-demo">Demo · Concept</span>
  <h2>1. Answering quote requests quickly</h2>
  <p><strong>The problem:</strong> a request comes in through your website while you're on a job site or with a client. It waits, incomplete, and the customer calls someone else.</p>
  <p><strong>How it works:</strong></p>
  <ol>
    <li>The form asks for what you need up front: address, photos, deadline, rough budget.</li>
    <li>The customer gets an instant acknowledgment explaining next steps.</li>
    <li>The request is summarized and added to your spreadsheet, and you get a notification. If your quote goes unanswered for a few days, a polite follow-up goes out on its own.</li>
  </ol>
  <p><strong>What stays human:</strong> the price, the site visit and the decision to take the job.</p>
</section>

<section class="block prose">
  <span class="tag-demo">Demo · Concept</span>
  <h2>2. Fewer missed appointments</h2>
  <p><strong>The problem:</strong> in a clinic or service business, a missed appointment is a lost slot, and calling every client by hand takes time.</p>
  <p><strong>How it works:</strong></p>
  <ol>
    <li>Clients book online in the slots you open.</li>
    <li>They get a confirmation, then a reminder the day before with a link to reschedule or cancel.</li>
    <li>If someone cancels, the slot opens up and the first person on the waitlist is notified.</li>
  </ol>
  <p><strong>What stays human:</strong> special cases and welcoming the client.</p>
</section>

<section class="block prose">
  <span class="tag-demo">Demo · Concept</span>
  <h2>3. Collecting missing documents</h2>
  <p><strong>The problem:</strong> at tax time or when a file opens, a document is always missing, and asking three times wears everyone out.</p>
  <p><strong>How it works:</strong></p>
  <ol>
    <li>A list of expected documents is created for each client.</li>
    <li>Files received by email or through an upload link are filed and checked off.</li>
    <li>Whatever is missing triggers an automatic, spaced-out reminder that stops once everything is in.</li>
  </ol>
  <p><strong>What stays human:</strong> checking the documents and the actual work on the file.</p>
</section>

<section class="block prose">
  <h2>Recruiting examples</h2>
  <p>Recruitment agencies are a good example of a small business where follow-ups and scheduling take up a lot of room. You can even <a href="/en/demo-resume-screening">try our resume screening demo</a>.</p>
</section>

<section class="block prose">
  <span class="tag-demo">Demo · Concept</span>
  <h2>4. Following up with silent candidates</h2>
  <p><strong>The problem:</strong> a promising candidate stops replying. The recruiter forgets to follow up, or does it too late.</p>
  <p><strong>How it works:</strong></p>
  <ol>
    <li>Every message sent to a candidate is logged in the ATS or a tracking sheet.</li>
    <li>With no reply after a delay you choose, a short, personalized first follow-up goes out automatically.</li>
    <li>Still nothing? The recruiter gets an alert to call, or the file moves to "inactive".</li>
  </ol>
  <p><strong>What stays human:</strong> the tone of the messages, which you approve in advance, and the decision to close a file.</p>
</section>

<section class="block prose">
  <span class="tag-demo">Demo · Concept</span>
  <h2>5. Pre-screening a wave of applications</h2>
  <p><strong>The problem:</strong> a popular posting gets many résumés, several of which don't meet the basic requirements.</p>
  <p><strong>How it works:</strong></p>
  <ol>
    <li>Each candidate receives a short questionnaire: required licence, availability, region, expectations.</li>
    <li>The answers and résumé are summarized in a standard profile.</li>
    <li>Profiles are sorted into three piles: "call", "review" and "missing a mandatory requirement".</li>
  </ol>
  <p><strong>What stays human:</strong> a recruiter goes through each pile. No application is rejected without a person having seen it.</p>
</section>

<section class="block prose">
  <span class="tag-demo">Demo · Concept</span>
  <h2>6. Confirming interviews and reducing no-shows</h2>
  <p><strong>The problem:</strong> finding a common slot between the candidate and the client takes several emails, and a missed interview wastes everyone's time.</p>
  <p><strong>How it works:</strong></p>
  <ol>
    <li>The candidate picks a slot from those the client has opened.</li>
    <li>An invitation goes to both parties, with the details and the video call link.</li>
    <li>A reminder is sent the day before. If the candidate cancels, the recruiter is notified right away.</li>
  </ol>
  <p><strong>What stays human:</strong> preparing the candidate and debriefing after the interview.</p>
</section>

<section class="block prose">
  <span class="tag-demo">Demo · Concept</span>
  <h2>7. Weekly job order report</h2>
  <p><strong>The problem:</strong> employer clients want to know where their search stands, and preparing these updates takes time every week.</p>
  <p><strong>How it works:</strong></p>
  <ol>
    <li>Every Monday, pipeline data is pulled per job order: candidates submitted, interviews scheduled, next steps.</li>
    <li>A draft email is prepared for each client.</li>
    <li>The recruiter reviews it, adds a personal note and sends it.</li>
  </ol>
  <p><strong>What stays human:</strong> sending. The system prepares the draft; it doesn't write to your clients on your behalf.</p>
</section>

<section class="block prose">
  <h2>What about your business?</h2>
  <p>For more examples by industry (clinics, accountants, construction, real estate, retail), see the <a href="/en/industries/">Industries</a> page. These concepts mostly match our <a href="/en/automation-pro-package">Automation Pro package</a>. For the recruiting examples, see also the <a href="/en/ai-agent-recruiting">AI agent for recruiters</a> page. The overview is on the <a href="/en/recruitment-automation">recruitment agency automation</a> page.</p>
</section>
""",
    cta_h="Which of these pain points costs you the most?",
    cta_p="Let's start there. A 20-minute call, no commitment.",
)

FAQ_EN = [
    ("Do you work with my industry?",
     "Probably. We serve small businesses in every industry: clinics, accounting firms, construction and renovation, real estate, retail, recruitment agencies and more. What we automate (follow-ups, appointments, incoming requests, documents, reports) shows up almost everywhere. If your case isn't a good fit, we'll tell you."),
    ("Will automation replace my employees?",
     "No. It removes repetitive tasks: follow-ups, sorting, scheduling, reporting. Your team keeps the human contact and the decisions, which is what your customers expect from them."),
    ("Does it work with my software (CRM, management software, ATS)?",
     "Often, yes. If your tool has an API or integrates with n8n, Zapier or Make, we can connect to it. If not, we tell you during discovery, before you pay anything."),
    ("How do you handle your customers' personal information (Quebec Law 25)?",
     "We collect only what the process needs, limit access, and tell you where the data is hosted. If it leaves Quebec, Law 25 requires a privacy impact assessment. We are not lawyers: have your policy reviewed by a professional."),
    ("How long does a project take?",
     "A simple showcase website takes 5 to 10 business days. With automations, allow 2 to 3 weeks depending on how complex the integrations are. Timing also depends on how quickly you send us content and feedback."),
    ("What's included in the Website + Automation package?",
     "The full website, an integrated booking system, up to 3 automations (follow-ups, notifications, qualification), calendar and email integration, and one month of priority support after launch."),
    ("Do I own what you build?",
     "Yes. Once the project is paid in full and delivered, the website and automations are yours, with full access. We can also show you the basics so you can make small changes yourself."),
    ("Why “starting at” prices?",
     "Every small business has its own tools and needs. The posted price is where the package starts. The exact price is set after a 20-minute call and written in the proposal, before any payment. To start small, the First Automation (from $750) automates a single task, delivered in about one week."),
    ("Are there recurring fees?",
     "Our packages are one-time payments. Some third-party tools have their own subscriptions (CRM, Zapier or Make, AI model usage fees). We list them with you before we start. Monthly maintenance is optional, from $150/month."),
    ("Which payment methods do you accept?",
     "For now, we don't take online payments. Everything starts with a call, and payment terms are set out in the written proposal."),
    ("Do you work in English and outside Quebec?",
     "Yes. We work remotely, in English and French, and our AI agents can reply in both languages."),
    ("What exactly is an AI agent?",
     "A program that carries out tasks on its own on your behalf: answering a customer, sorting emails, filling in a record, following up with someone. It follows rules you set and hands off to a person when needed."),
    ("Do you have clients I can contact?",
     "We are a young agency. We don't publish fake testimonials, and our examples are clearly labelled as demos. We'd rather show you how we work during a call and let you judge."),
]

PAGES["faq"] = dict(
    title="FAQ: Automation and AI for Quebec Small Businesses | Rouages IA",
    desc="Straight answers about small business automation: industries, software compatibility, Quebec Law 25, timelines, pricing, ownership, recurring fees and AI agents.",
    crumb="FAQ",
    eyebrow="Frequently asked questions",
    h1="Frequently asked questions",
    lead="The questions we hear most often, with direct answers. Don't see yours? Email us at contact@rouagesia.com.",
    faq=FAQ_EN,
    body="",
    cta_h="Another question?",
    cta_p="Ask it directly during a 20-minute call.",
)

PAGES["about"] = dict(
    title="About Rouages IA, an AI Automation Agency in Quebec",
    desc="Rouages IA is an AI automation agency based in Quebec, serving small businesses in every industry. Our approach, our tools and our commitments.",
    crumb="About",
    eyebrow="About",
    h1="About Rouages IA",
    lead="Rouages IA is a small automation agency based in Quebec. We build automations, AI agents and websites for Quebec small businesses, whatever their industry.",
    body="""
<section class="block founder">
  <img src="/yassine-marouazi.jpg" alt="Yassine Marouazi, founder of Rouages IA" width="200" height="200" loading="lazy">
  <div class="prose">
    <h2>Who's behind it</h2>
    <p>I'm Yassine Marouazi, and I founded Rouages IA. I build every website and every automation myself, so you deal with me from the first call to delivery.</p>
    <!-- BACKGROUND: 1-2 true sentences to be added by Yassine -->
    <p>If you'd like to ask a question before booking a call, email me at <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>. I'm the one who answers.</p>
  </div>
</section>

<section class="block prose">
  <h2>Why small businesses</h2>
  <p>A clinic, an accounting firm, a contractor, a shop or a recruitment agency all run on human relationships. Yet much of the day goes into tasks that aren't: following up, copying, scheduling, updating a spreadsheet. Those are exactly the tasks that can be automated reliably.</p>
  <p>Large companies have IT teams for this. Small businesses rarely do. That's where we want to be useful. Our <a href="/en/demo-resume-screening">resume screening demo</a> shows a concrete example, in recruiting.</p>
</section>

<section class="block prose">
  <h2>Our commitments</h2>
  <ul>
    <li><strong>Published prices.</strong> Our <a href="/en/pricing">packages</a> are public, as one-time payments.</li>
    <li><strong>No invented numbers.</strong> We won't promise you a percentage gain before we've seen your process.</li>
    <li><strong>Demos labelled as demos.</strong> Our <a href="/en/use-cases">use cases</a> are concepts, and they say so.</li>
    <li><strong>You own it.</strong> What we deliver belongs to you, with full access.</li>
    <li><strong>People decide.</strong> Our automations prepare the work; they don't replace your team's judgment.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Our method</h2>
  <ol>
    <li><strong>Discovery:</strong> identify the tasks that cost you time and the concrete automation opportunities.</li>
    <li><strong>Design:</strong> a plan, the choice of tools and priorities based on your budget.</li>
    <li><strong>Build:</strong> fast development, supported by AI tools like Claude Code.</li>
    <li><strong>Launch:</strong> deployment, a short training session and adjustments based on actual use.</li>
  </ol>
</section>

<section class="block prose">
  <h2>Our tools</h2>
  <p>We pick the tool for your situation, not the other way around. We work with Netlify for hosting, Stripe for payments, Cal.com for bookings, Zapier, Make or n8n to connect applications, and AI models like Claude for agents.</p>
</section>
""",
    cta_h="Let's get acquainted",
    cta_p="A 20-minute call to understand your business and see whether we're the right partner.",
)

PAGES["terms"] = dict(
    title="Terms and Conditions | Rouages IA",
    desc="Rouages IA terms and conditions: services, ordering and payment, delivery timelines, revisions, cancellation, ownership and governing law.",
    crumb="Terms",
    eyebrow="Legal",
    h1="Terms and conditions",
    lead="Last updated: August 2026. This is an English translation of our French terms; in case of discrepancy, the French version prevails.",
    body="""
<div class="notice">This document is a basic template to be reviewed by a legal professional before official use, particularly the liability and refund clauses.</div>
<section class="block prose">
  <h2>1. Services</h2>
  <p>Rouages IA designs websites and sets up custom automations and AI agents for its clients, according to the packages described on this site or agreed upon in a separate agreement.</p>
  <h2>2. Ordering and payment</h2>
  <p>Payment for the chosen package confirms your order and starts the project.</p>
  <p>Payments are processed securely by Stripe. No banking information is stored by Rouages IA.</p>
  <p>Displayed prices are in Canadian dollars and do not include applicable taxes, unless otherwise stated.</p>
  <h2>3. Delivery timelines</h2>
  <p>The stated timelines (5 to 10 days for a simple website, 2 to 3 weeks with automations) are estimates that depend on how quickly the client provides the content and feedback needed to move the project forward.</p>
  <h2>4. Revisions and changes</h2>
  <p>Each package includes a reasonable number of revisions during development. Major change requests after delivery, or outside the initial project scope, may be subject to additional fees agreed upon in advance.</p>
  <h2>5. Cancellation and refunds</h2>
  <p>Any cancellation request must be made in writing. A partial refund may be granted if the project has not yet started. Once work has begun, amounts already committed for work completed are non-refundable.</p>
  <h2>6. Ownership</h2>
  <p>Once the project is paid in full and delivered, the client becomes the owner of the website and delivered items. Rouages IA reserves the right to present the project in its portfolio, unless otherwise agreed.</p>
  <h2>7. Limitation of liability</h2>
  <p>Rouages IA takes reasonable measures to ensure the quality and proper operation of deliverables, without guaranteeing a complete absence of interruptions or errors. Rouages IA cannot be held liable for indirect losses related to the use of the delivered website or automations.</p>
  <h2>8. Governing law</h2>
  <p>These terms are governed by the laws of the Province of Quebec and of Canada.</p>
  <h2>9. Contact</h2>
  <p>For any question, email us at <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>.</p>
</section>
""",
    cta_h=None,
)

PAGES["privacy"] = dict(
    title="Privacy Policy | Rouages IA",
    desc="How Rouages IA collects, uses, shares and retains personal information, and how to exercise your rights.",
    crumb="Privacy",
    eyebrow="Legal",
    h1="Privacy policy",
    lead="Last updated: December 2026. This is an English translation of our French policy; in case of discrepancy, the French version prevails.",
    body="""
<div class="notice">This document is a basic template to be reviewed by a legal professional before official use, particularly to ensure compliance with Quebec's Law 25 on the protection of personal information.</div>
<section class="block prose">
  <h2>1. Person in charge of the protection of personal information</h2>
  <p>The person in charge of the protection of personal information at Rouages IA is its founder. For any question, access or correction request, or complaint: <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>.</p>
  <h2>2. What we collect</h2>
  <ul>
    <li><strong>What you give us:</strong> your name, email, message and, if needed, your phone number, when you fill out the contact form, book a call or email us.</li>
    <li><strong>Waitlist:</strong> your name, email, agency or company name and, if you specify it, the package you're interested in, when you sign up with the waitlist form. We only collect this information if you check the consent box.</li>
    <li><strong>Payments:</strong> processed entirely by Stripe. We never have access to your full banking details.</li>
    <li><strong>Visit statistics (only if you accept):</strong> pages viewed, visit length, device and browser type, approximate region and traffic source, collected by Google Analytics.</li>
    <li><strong>Technical logs:</strong> our host, Netlify, processes the IP address and technical data of each request to serve and protect the site.</li>
  </ul>
  <h2>3. Cookies and similar technologies</h2>
  <p>Google Analytics is <strong>off by default</strong>. It only loads if you click “Accept” in the banner. If you decline, no audience measurement cookie is set.</p>
  <ul>
    <li><strong>Google Analytics</strong> (<code>_ga</code>, <code>_ga_*</code>): audience measurement, with your consent only. These cookies expire after 2 years at most. We do not use Google Analytics for advertising or to profile you.</li>
    <li><strong>Site preferences</strong> (browser local storage): your consent choice (kept 12 months), your language and whether you closed the language suggestion. They stay on your device and are not sent to us.</li>
    <li><strong>Embedded services</strong>: the Cal.com booking widget may use its own cookies when you open it to book a call. Fonts are hosted on our own site: no request is made to Google Fonts.</li>
  </ul>
  <p>You can change your choice at any time with the <a href="#preferences-cookies" data-consent-open>Cookie preferences</a> link, also at the bottom of every page. If you withdraw consent, Google Analytics stops collecting data and its cookies are deleted from our domain.</p>
  <h2>4. How we use this information</h2>
  <ul>
    <li>To respond to your requests and follow up on our exchanges.</li>
    <li>To prepare and hold a discovery call you booked.</li>
    <li>To email you when we open spots, if you joined the waitlist. That is the only use of this information: no newsletter, no advertising.</li>
    <li>To process your payments and deliver the agreed services.</li>
    <li>With your consent, to understand which pages are useful so we can improve the site.</li>
  </ul>
  <p>We do not sell or rent your personal information.</p>
  <h2>5. Service providers and transfers outside Quebec</h2>
  <p>We use these providers. Some host or process data outside Quebec, including in the United States:</p>
  <ul>
    <li><strong>Netlify</strong>: website hosting, receipt of contact form messages and storage of waitlist signups (Netlify Forms). Each signup is also forwarded to us by email.</li>
    <li><strong>Google</strong>: Google Analytics (with consent).</li>
    <li><strong>Cal.com</strong>: call booking.</li>
    <li><strong>Stripe</strong>: payments.</li>
    <li><strong>Email provider</strong>: receiving and sending our emails.</li>
  </ul>
  <p>These providers have their own privacy policies. We only share what is needed for the service provided.</p>
  <h2>6. Retention</h2>
  <ul>
    <li>Messages and exchanges: as long as needed to handle your request and follow the project, then according to our legal and tax obligations.</li>
    <li>Waitlist signups: until you opt out, or at most 24 months after you sign up. They are then deleted from Netlify and from our mailbox.</li>
    <li>Google Analytics statistics: according to our account's retention setting, 14 months at most.</li>
  </ul>
  <p>After that, the information is destroyed or anonymized.</p>
  <h2>7. Your rights</h2>
  <p>You may request access to your information, its correction or deletion, a copy in a structured, commonly used technological format, or withdraw your consent. To leave the waitlist, just email “Opt out” to the same address and we will delete your signup. Email <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>. We respond within 30 days. If you are not satisfied with our response, you may contact Quebec's <a href="https://www.cai.gouv.qc.ca/" rel="noopener">Commission d'accès à l'information</a>.</p>
  <h2>8. Changes</h2>
  <p>We will update this policy as needed. The date at the top of the page shows the latest version.</p>
</section>
""",
    cta_h=None,
)

PAGES["demo-resume-screening"] = dict(
    title="Demo: resume screening with score and summary (DEMO / CONCEPT) | Rouages IA",
    desc="Try a resume screening demo for recruitment agencies: weighted criteria, score, summary, interview questions and a client shortlist. Fictional data, nothing is sent.",
    crumb="Resume screening demo",
    eyebrow="Demo · Concept · Try it",
    h1="Demo: resume screening, for real",
    lead="One fictional position, four fictional applications. You set how much each criterion matters, run the screening, and see what the recruiter would get: a score, a summary, what is missing and what to ask in the interview. The decision stays in your hands.",
    body="""
<div class="notice"><strong>DEMO / CONCEPT.</strong> The position and applications are fictional. No data is sent: everything runs in your browser. This demo uses simple rules (keyword matching), not an AI model. It shows how it works, it does not measure a result.</div>

<section class="block" aria-label="Interactive demo">
  <span class="tag-demo">Demo · Fictional data</span>
  <div id="demo-tri"><noscript><p class="lead">This demo needs JavaScript to run.</p></noscript></div>
</section>
<script src="/assets/demo-tri-cv.js" defer></script>

<section class="block prose">
  <h2>What the demo actually does</h2>
  <ul>
    <li>It finds each criterion in the resume text and shows you the sentence that proves it. No score out of thin air.</li>
    <li>It computes the score from <strong>your</strong> weights. Move a slider, the ranking changes.</li>
    <li>When a must-have is missing, it flags it and suggests an interview question. It rejects no one.</li>
    <li>It drafts the client shortlist text from your decisions.</li>
  </ul>
  <p>Edit an application's text (for example, add "French: fluent" to application C) and watch the score change.</p>
</section>

<section class="block prose">
  <h2>What a version for your agency would add</h2>
  <ul>
    <li><strong>Real resumes, in any format:</strong> PDF or Word received by email, form or in your ATS. An AI model reads the resume like a person, instead of looking for exact words.</li>
    <li><strong>Your own criteria:</strong> defined with your team for each job order.</li>
    <li><strong>Results where you work:</strong> a record in the ATS, a summary by email, or a row in a tracking sheet.</li>
  </ul>
</section>

<section class="block prose">
  <h2>Quebec's Law 25: how we would handle real resumes</h2>
  <ul>
    <li><strong>A person decides.</strong> The system ranks and summarizes. In Quebec, a decision based exclusively on automated processing must be disclosed to the person concerned; we design so a recruiter makes the call.</li>
    <li><strong>Minimum data:</strong> only what the screening needs, with a defined retention period.</li>
    <li><strong>Known hosting:</strong> if a resume is processed outside Quebec (for example by a US AI service), a privacy impact assessment is required before sharing it. We prepare it with you.</li>
    <li><strong>Transparency:</strong> the summary always shows where each finding comes from, so you can explain it to a candidate who asks.</li>
  </ul>
  <div class="notice"><strong>Note:</strong> we are not lawyers. Your privacy policy should be reviewed by a professional.</div>
</section>
<section class="block prose">
  <p>Using a tool like this with real candidates? Read <a href="/en/blog/ai-candidate-screening-law-25">AI candidate screening and Law 25</a> first.</p>
</section>
""",
    cta_h="Want to see it with your own criteria?",
    cta_p="In 20 minutes, we look at one of your typical job orders and tell you honestly whether this screening would save you time.",
)

# Waitlist (Netlify Forms). Form name and field names must match the FR page
# (one single list in Netlify).
PAGES["waitlist"] = dict(
    title="Waitlist | Rouages IA",
    desc="Put your business on the Rouages IA waitlist. We take on new projects starting in January 2027: we'll email you to plan next steps. No payment, no commitment.",
    crumb="Waitlist",
    eyebrow="Waitlist",
    h1="Join the waitlist",
    lead="Taking on new projects starting in January 2027. The simplest way is to book a 20-minute call with the button at the top of the page. Prefer that we email you? Leave your details. No payment, no commitment, and you can opt out anytime.",
    body="""
<section class="block">
  <form class="wl-form" name="liste-attente" method="POST" action="/en/waitlist-thanks" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="liste-attente">
    <input type="hidden" name="langue" value="en">
    <p class="wl-hp"><label>Leave this field empty: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
    <div class="wl-row">
      <div class="wl-field">
        <label for="wl-nom">Name</label>
        <input id="wl-nom" type="text" name="nom" autocomplete="name" required maxlength="120">
      </div>
      <div class="wl-field">
        <label for="wl-courriel">Email</label>
        <input id="wl-courriel" type="email" name="courriel" autocomplete="email" required maxlength="160">
      </div>
    </div>
    <div class="wl-field">
      <label for="wl-cabinet">Company</label>
      <input id="wl-cabinet" type="text" name="cabinet" autocomplete="organization" required maxlength="160">
    </div>
    <div class="wl-field">
      <label for="wl-forfait">Package you're interested in <span class="wl-opt">(optional)</span></label>
      <select id="wl-forfait" name="forfait">
        <option value="">Not sure yet</option>
        <option value="Première automatisation">First Automation (from $750)</option>
        <option value="Site">Website (from $1,500)</option>
        <option value="Site + Automatisation">Website + Automation (from $3,200)</option>
        <option value="Automatisation Pro">Automation Pro (from $2,800)</option>
        <option value="Suite IA Complète">Complete AI Suite (from $5,500)</option>
      </select>
    </div>
    <label class="wl-consent">
      <input type="checkbox" name="consentement" value="oui" required>
      <span>I agree that Rouages IA keeps my name, email and company name to contact me about the waitlist. I can opt out anytime by emailing <a href="mailto:contact@rouagesia.com">contact@rouagesia.com</a>. Details in the <a href="/en/privacy">privacy policy</a>.</span>
    </label>
    <button type="submit" class="btn-primary">Join the waitlist</button>
  </form>
</section>
<script src="/assets/waitlist.js" defer></script>

<section class="block prose">
  <h2>What happens next</h2>
  <ul>
    <li>You get a single email when we open spots, not a newsletter.</li>
    <li>Your information is used for that only. We don't sell it or share it for advertising.</li>
    <li>In a hurry? You can also book a 20-minute call, even before we open.</li>
  </ul>
</section>
""",
    cta_h="Rather talk it through?",
    cta_p="A 20-minute call to see if we can help, with no commitment.",
)

PAGES["waitlist-thanks"] = dict(
    title="You're on the list | Rouages IA",
    desc="Your Rouages IA waitlist signup was received.",
    crumb="Signup received",
    eyebrow="Waitlist",
    h1="Thanks, you're on the list!",
    lead="Your waitlist signup was received. We'll email you to plan next steps. To opt out, just email contact@rouagesia.com.",
    body="""
<section class="block">
  <div class="actions" style="margin-top:0;">
    <a class="btn-primary" href="/en/demo-resume-screening">Try the resume screening demo</a>
    <a class="btn-ghost" href="/en/">Back to home</a>
  </div>
</section>
""",
    cta_h=None,
)

# General services page (small business repositioning, December 2026)
PAGES["business-automation"] = dict(
    title="AI Automation for Quebec Small Businesses | Rouages IA",
    desc="We automate repetitive work for Quebec small businesses in any industry: follow-ups, appointments, incoming requests, documents, invoices and reports. n8n, AI and the tools you already use.",
    crumb="Services",
    eyebrow="Small business automation",
    h1="AI automation for Quebec small businesses",
    lead="Whatever your industry, part of every week goes into following up, copying, confirming and filing. We set up automations (n8n and AI) that handle that work, connected to the tools you already use. Someone on your team keeps the decisions.",
    body=f"""
<section class="block">
  <h2>What we automate</h2>
  <div class="grid">
    <div class="card"><span class="num">01</span><h3>Incoming requests</h3><p>A form or email comes in: instant acknowledgment, the request is summarized and filed in your spreadsheet or CRM, and the right person is notified.</p></div>
    <div class="card"><span class="num">02</span><h3>Appointments</h3><p>Online booking in your calendar, confirmation, a reminder the day before and cancellation handling.</p></div>
    <div class="card"><span class="num">03</span><h3>Follow-ups</h3><p>An unanswered quote, a missing document, a late invoice: a polite reminder goes out at the right time and stops as soon as the person replies.</p></div>
    <div class="card"><span class="num">04</span><h3>Documents and data</h3><p>Attachments read and filed, information copied from one tool to another, records filled in without copy-pasting.</p></div>
    <div class="card"><span class="num">05</span><h3>Tracking and reports</h3><p>Your team is notified when a file changes stage, and a weekly summary is ready to review and send.</p></div>
    <div class="card"><span class="num">06</span><h3>AI agent</h3><p>An assistant that answers your customers' frequent questions in French and English, and hands off to a person as soon as something is unclear.</p></div>
  </div>
</section>

<section class="block prose">
  <h2>With the tools you already have</h2>
  <p>We start from what you use: Gmail or Outlook, Google Calendar, Google Sheets or Excel, your CRM, your management or invoicing software, Slack or Teams. To connect it all, we mostly work with n8n, and with Zapier or Make when that's simpler for you.</p>
  <p>If a tool offers no way to connect to it, we'll tell you on the first call, before you pay anything.</p>
</section>

<section class="block">
  <h2>Examples by industry</h2>
  <div class="grid">
    <div class="card"><h3><a href="/en/industries/clinics">Clinics</a></h3><p>Appointments, reminders, intake forms and waitlists.</p></div>
    <div class="card"><h3><a href="/en/industries/accounting-firms">Accounting firms</a></h3><p>Tax document collection and missing-document reminders.</p></div>
    <div class="card"><h3><a href="/en/industries/construction-contractors">Construction and renovation</a></h3><p>Complete quote requests, site visits and quote follow-ups.</p></div>
    <div class="card"><h3><a href="/en/industries/real-estate-brokers">Real estate brokers</a></h3><p>Fast replies to inquiries, showings and buyer follow-up.</p></div>
    <div class="card"><h3><a href="/en/industries/retail-shops">Retail shops</a></h3><p>Customer questions, orders and a compliant newsletter.</p></div>
    <div class="card"><h3><a href="/en/recruitment-automation">Recruitment agencies</a></h3><p>Candidate follow-ups, interviews and resume screening (<a href="/en/demo-resume-screening">try the demo</a>).</p></div>
  </div>
  <p class="prose" style="margin-top:18px;color:var(--muted);">These examples are concepts (DEMO / CONCEPT), not client projects.</p>
</section>

<section class="block prose">
  <h2>A Quebec AI automation agency</h2>
  <p>Rouages IA is a small AI automation agency in Quebec. You talk directly with the person who builds your automations, in French or English. We know the rules that apply here, like Law 25 on personal information and Canada's anti-spam law for email follow-ups, and we take them into account from the start.</p>
  <p>Want to see what it looks like? Try our <a href="/en/demo-resume-screening">resume screening demo</a> or browse the <a href="/en/use-cases">use cases</a>.</p>
</section>

<section class="block prose">
  <h2>People keep the decisions</h2>
  <p>Our automations prepare, remind and sort. Accepting a client, sending a price or turning down an application stays with someone on your team. In Quebec, an organization that makes a decision based exclusively on automated processing must also inform the person concerned.</p>
  <p>We take Quebec's Law 25 into account from the start: minimal personal information, limited access, and you know where your data is hosted. We are not lawyers; your privacy policy should be reviewed by a professional.</p>
</section>

<section class="block prose">
  <h2>Pricing</h2>
  <p>Our <a href="/en/pricing">packages</a> have published starting prices, as one-time payments: <a href="/en/website-package">Website</a> from $1,500, <a href="/en/website-automation-package">Website + Automation</a> from $3,200, <a href="/en/automation-pro-package">Automation Pro</a> from $2,800 and <a href="/en/ai-suite-package">Complete AI Suite</a> from $5,500. The exact price is set after a 20-minute call. To start small: a <a href="/en/pricing">First Automation</a> from $750, a single task, delivered in about one week. Third-party tools (n8n, Zapier or Make subscription, AI model usage fees) are listed with you before we start.</p>
  <p>Is your need a common one? Our <a href="/en/machines/">machines</a> have a fixed price, posted up front: <a href="/en/machines/no-request-forgotten">reply to every request right away</a> ($750), <a href="/en/machines/ill-get-back-to-you">follow up on unanswered quotes</a> ($750) or <a href="/en/machines/ai-review">find out what to automate first</a> (AI Review, $195).</p>
  <p><strong>Taking on new projects starting in January 2027.</strong> <a href="#" data-cal-link="rouagesia/appel-decouverte" data-cal-config='{{"layout":"month_view"}}'>Book a 20-minute call</a> to talk it over, with no commitment.</p>
</section>
""",
    cta_h="Which task costs you the most time?",
    cta_p="Walk us through it in 20 minutes. We'll tell you honestly whether it's worth automating.",
)
