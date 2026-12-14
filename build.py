"""Generates every single-service page (services/*.html) and work page (work/*.html),
plus the service cards on services.html and the builds table on work.html.
Edit the SERVICES / WORK data below, then run:  python3 build.py
"""
import html, os, re

E = html.escape

# ---------------------------------------------------------------- services
SERVICES = [
 dict(slug='whatsapp-ai-assistant', blurb='Answers, books and follows up on your WhatsApp Business number, day and night.', group='By tool', k='WhatsApp Business', name='WhatsApp AI Assistant',
  h1='WhatsApp AI assistant that answers, books and follows up, <span class="grad">day and night.</span>',
  intro='We build WhatsApp assistants on the official WhatsApp Business API that answer questions from your own content, book appointments into your calendar, capture leads into your CRM and send reminders, then hand the chat to a person with the full context when it needs one. Every reply is logged, every booking is confirmed, and the number stays in your business account.',
  tools=['WhatsApp Business API','OpenAI','Google Calendar','Google Sheets','Zoho CRM','HubSpot'],
  pains=['Messages arrive at 11 pm and get answered at 11 am, by which time the customer has booked elsewhere.',
         'Your team types the same ten answers about price, timing and location fifty times a day.',
         'Appointments are confirmed by hand, so no-shows are found out only when the slot is already wasted.',
         'Leads from WhatsApp never reach the CRM, so nobody follows up after the first chat.'],
  deliv=['A map of your top questions, answers and handoff rules, approved by you before anything goes live.',
         'An AI assistant on your WhatsApp Business number that answers from your own content, not the open internet.',
         'Calendar booking with confirmations and reminders at 24 hours and 2 hours before each slot.',
         'Every new contact logged in your CRM or a Google Sheet with the chat summary attached.',
         'One-tap human handoff, a daily summary for the owner, written docs and a video walkthrough.'],
  steps=[('WhatsApp','Message','A customer writes in on your WhatsApp Business number, any time of day.'),
         ('OpenAI','Understand','The assistant reads the question and finds the answer in your approved content.'),
         ('Google Calendar','Book','For bookings it checks real availability and holds a slot.'),
         ('Zoho CRM','Log','The contact, chat summary and booking land in your CRM.'),
         ('WhatsApp','Remind','Reminders go out before the slot; anything unclear goes to a person.')],
  pk=[('FAQ and lead bot','₹15K–₹25K','$1,500–$2,500','1 to 2 weeks',['Answers from your content','Lead capture to Sheets or CRM','Human handoff'],'A business that loses leads after hours.'),
      ('Booking assistant','₹25K–₹40K','$2,500–$4,000','2 to 3 weeks',['Everything in the FAQ bot','Calendar booking','24 h and 2 h reminders'],'Clinics, salons, coaching and service businesses.'),
      ('Multi-channel desk','From ₹1L','From $6,000','4 weeks + care plan',['WhatsApp, web chat and email','Shared inbox and routing','Monthly tuning'],'Teams handling hundreds of chats a day.')],
  proof=['clinic-whatsapp-assistant','coaching-enquiry-fees','d2c-cod-cart-recovery'],
  faq=[('Do I need the official WhatsApp Business API?','Yes, for automation at scale. We set it up on your business number through a Meta-approved provider, in your name, so the number and history stay yours.'),
       ('Will the assistant make things up?','It answers only from content you approve: your prices, timings, policies and FAQs. When it is not sure, it says so and hands the chat to a person.'),
       ('What does it cost to run each month?','Usually ₹1,500–₹6,000 ($20–$80) for WhatsApp conversation fees and AI usage at small-business volume, paid directly in your own accounts.'),
       ('Can my staff still reply manually?','Yes. Staff can take over any chat with one tap, and the assistant steps back until the conversation is handed back.')]),

 dict(slug='crm-automation', blurb='Every lead from every source lands in your CRM: scored, deduplicated and routed.', group='By tool', k='HubSpot · Zoho · Pipedrive', name='CRM Automation',
  h1='CRM automation that keeps every lead, deal and note <span class="grad">up to date on its own.</span>',
  intro='We connect HubSpot, Zoho CRM or Pipedrive to the places your leads and customers actually come from: website forms, WhatsApp, email, portals and calls. Records are created and enriched automatically, duplicates are merged, deals move when something happens, and your team gets a nudge in Slack before a deal goes cold.',
  tools=['HubSpot','Zoho CRM','Pipedrive','Slack','Gmail','OpenAI'],
  pains=['Half your leads live in inboxes and spreadsheets, so the CRM never shows the real pipeline.',
         'The same customer exists three times with three different phone numbers.',
         'Deals sit untouched for weeks because nobody notices they have gone quiet.',
         'Reps spend the end of every day typing call notes instead of selling.'],
  deliv=['An audit of your CRM fields, stages and duplicates, with a cleanup plan.',
         'Every lead source connected: forms, WhatsApp, email, portals and ads.',
         'AI enrichment and scoring on each new lead, with the reason written on the record.',
         'Stale-deal alerts in Slack with a suggested next step for the owner.',
         'Call and meeting summaries written to the CRM automatically, plus docs and a walkthrough.'],
  steps=[('Website · WhatsApp','Capture','A lead arrives from any connected source.'),
         ('OpenAI','Enrich','Company, role and intent are filled in and the lead is scored.'),
         ('HubSpot','Upsert','The record is created or merged, never duplicated.'),
         ('Slack','Route','The right rep is alerted with the score and context.'),
         ('HubSpot','Watch','Idle deals trigger a reminder and a suggested next action.')],
  pk=[('Lead capture + routing','₹15K–₹25K','$1,500–$2,500','1 week',['Up to 3 lead sources','Dedupe and owner assignment','Slack alerts'],'Small teams starting to rely on a CRM.'),
      ('Full CRM automation','₹40K–₹60K','$3,500–$5,000','2 to 3 weeks',['All lead sources','AI scoring and enrichment','Stale-deal alerts and call notes'],'Sales teams of 3 to 20 reps.'),
      ('CRM + reporting care','From ₹60K','From $5,000','3 weeks + care plan',['Everything above','Weekly pipeline report','Monthly tuning'],'Teams where the CRM runs the business.')],
  proof=['saas-lead-scoring','real-estate-portal-leads','agency-client-onboarding'],
  faq=[('Which CRMs do you work with?','HubSpot, Zoho CRM, Pipedrive, Salesforce and Freshsales, plus Google Sheets or Airtable for teams that are not ready for a full CRM.'),
       ('Will you clean up our existing data?','Yes. The first step is an audit of duplicates and missing fields, and the cleanup is scoped into the fixed price.'),
       ('Do we need a paid CRM plan?','Most automation works on starter plans. Where a feature needs a higher tier, we tell you before the build starts.'),
       ('Can AI scoring be wrong?','It can, so every score carries its reason and reps can override it. We tune the scoring against your won and lost deals.')]),

 dict(slug='shopify-automation', blurb='COD confirmation, cart recovery, AI listings and returns, inside your own store.', group='By tool', k='Shopify · WooCommerce', name='Shopify Store Automation',
  h1='Shopify automation for the work that grows with every order: <span class="grad">COD, carts, listings and returns.</span>',
  intro='We automate the daily e-commerce work that eats a store team’s week: confirming COD orders on WhatsApp before they ship, recovering abandoned carts, turning product photos into finished listings, handling returns and collecting reviews. Everything runs on the Shopify Admin API in your own store, with logs and alerts on anything that touches money.',
  tools=['Shopify','WhatsApp Business API','Razorpay','OpenAI Vision','Shiprocket','Google Sheets'],
  pains=['Fake and unconfirmed COD orders come back as RTO, and you pay shipping both ways.',
         'Shoppers leave full carts and nobody follows up.',
         'Every new product takes 20 minutes to photograph, title, describe and tag by hand.',
         'Return requests arrive by email, DM and phone, and get lost between them.'],
  deliv=['WhatsApp COD confirmation with confirm, cancel and change-address buttons before dispatch.',
         'Abandoned-cart recovery on WhatsApp and email with a timed offer.',
         'AI listing generator: photo and specs in, Shopify draft with title, description and tags out.',
         'A returns flow with reason capture, approval and courier pickup booking.',
         'Review requests after delivery, plus a daily store summary, docs and a walkthrough.'],
  steps=[('Shopify','Order','A new order or abandoned checkout fires a webhook.'),
         ('WhatsApp','Confirm','The customer confirms COD or gets a cart reminder.'),
         ('Shopify','Tag','Confirmed orders are tagged and released; unconfirmed ones are held.'),
         ('Shiprocket','Ship','Confirmed orders are pushed for pickup.'),
         ('Google Sheets','Report','RTO, recovery and revenue numbers land in a daily summary.')],
  pk=[('One store flow','₹15K–₹25K','$1,500–$2,500','1 week',['COD confirmation or cart recovery','WhatsApp templates','Daily log'],'Stores starting with one painful leak.'),
      ('Store pack','₹45K–₹60K','$4,000–$5,500','2 to 3 weeks',['COD, carts, reviews and returns','AI listing generator','Daily summary'],'D2C brands doing 50+ orders a day.'),
      ('Store pack + care','From ₹60K','From $5,500','3 weeks + care plan',['Everything in the pack','Monthly tuning','Priority fixes during sales'],'Brands running sales and launches every month.')],
  proof=['d2c-cod-cart-recovery','shopify-listing-generator','ecommerce-ticket-triage'],
  faq=[('Does this work with WooCommerce too?','Yes. The same flows run on WooCommerce through its REST API and webhooks.'),
       ('Will WhatsApp messages get my number blocked?','No. We use approved message templates on the official API and only message customers who ordered or opted in.'),
       ('How fast can COD confirmation go live?','Usually within a week, including WhatsApp template approval.'),
       ('Who owns the store data?','You do. Everything runs inside your Shopify and WhatsApp accounts, with your keys.')]),

 dict(slug='invoice-processing', blurb='Invoices and receipts read by AI, checked against your rules and posted to your books.', group='By tool', k='Tally · Zoho Books · QuickBooks · Xero', name='Invoice & Document Processing',
  h1='Invoices and receipts read, checked and posted to your books, <span class="grad">without anyone typing them.</span>',
  intro='We build document pipelines that read invoices, receipts, purchase orders and bank statements with AI, check them against your rules (GST, PO match, duplicates, totals), send exceptions to a person for one-click approval in Slack or WhatsApp, and post clean entries to Tally, Zoho Books, QuickBooks or Xero. Every document keeps a link back to its source file.',
  tools=['OpenAI Vision','Tally','Zoho Books','QuickBooks','Xero','Google Drive'],
  pains=['Someone spends days each month typing vendor invoices into the books.',
         'GST numbers and totals are checked by eye, so mistakes surface at filing time.',
         'Receipts arrive as WhatsApp photos and email attachments and are chased at month end.',
         'Nobody can find the original PDF when an entry is questioned.'],
  deliv=['A list of your document types, fields and validation rules, signed off before the build.',
         'Intake from email, WhatsApp, Google Drive and upload into one queue.',
         'AI extraction of vendor, GSTIN, dates, line items and taxes, with confidence on each field.',
         'Validation (GST format, totals, PO match, duplicates) and a Slack approval step for exceptions.',
         'Clean entries posted to your accounting software, a monthly log, docs and a walkthrough.'],
  steps=[('Gmail · WhatsApp','Collect','Invoices arrive by email, photo or upload.'),
         ('OpenAI Vision','Extract','Every field and line item is read, with a confidence score.'),
         ('Rules','Validate','GST, totals, duplicates and PO match are checked.'),
         ('Slack','Approve','Anything unclear waits for one-click approval.'),
         ('Tally','Post','The entry is posted, with a link to the original document.')],
  pk=[('One document type','₹25K–₹40K','$2,500–$4,000','2 weeks',['Invoices or receipts','Validation rules','Posting to one ledger'],'Firms processing up to 300 documents a month.'),
      ('Multi-format pipeline','₹40K–₹70K','$4,000–$6,000','3 weeks',['Invoices, receipts, POs and statements','Slack approvals','Monthly log'],'Accounting teams and CA firms.'),
      ('Pipeline + care','From ₹70K','From $6,000','3 weeks + care plan',['Everything above','Accuracy tuning each month','New vendor formats added'],'High-volume finance operations.')],
  proof=['invoice-extraction-tally','distributor-collections','recruitment-resume-screening'],
  faq=[('How accurate is the extraction?','Typically above 95% on fields and higher on totals once tuned. Every field carries a confidence score, and low-confidence documents go to a person instead of the books.'),
       ('Does it work with Tally?','Yes. We post to Tally Prime through its XML interface or a connector, and to Zoho Books, QuickBooks and Xero through their APIs.'),
       ('What about handwritten or blurry receipts?','They are flagged for review rather than guessed. Clear photos from a phone work well.'),
       ('Is our financial data safe?','Documents stay in your Google Drive or server, AI calls use providers that do not train on your data, and access is limited to your accounts.')]),

 dict(slug='inbound-sales-engine', blurb='Every enquiry answered in minutes, followed up and booked into a rep’s calendar.', group='By job', k='Leads to booked calls', name='Inbound Sales Engine',
  h1='An inbound sales engine that answers every lead in minutes and <span class="grad">books the call for you.</span>',
  intro='One connected system for the whole path from enquiry to meeting: leads captured from forms, email, WhatsApp and portals, scored and enriched by AI, written to your CRM, followed up with personalised messages that a person approves, and booked straight into a rep’s calendar. Built for teams that lose deals to whoever replies first.',
  tools=['HubSpot','Zoho CRM','WhatsApp Business API','Gmail','Calendly','OpenAI'],
  pains=['Leads wait hours for a first reply, and the fastest competitor wins.',
         'Follow-ups depend on someone remembering, so most leads get one message and silence.',
         'Booking a call takes five emails of back-and-forth about times.',
         'You cannot tell which source brings the deals that actually close.'],
  deliv=['Lead capture from every source into one queue, deduplicated.',
         'AI scoring and enrichment with the reason written on the record.',
         'A first reply within minutes, and a follow-up sequence drafted by AI and approved by a person.',
         'Calendar booking with confirmations and reminders.',
         'A weekly source-to-revenue report, docs and a walkthrough.'],
  steps=[('Forms · WhatsApp','Capture','An enquiry arrives from any connected source.'),
         ('OpenAI','Score','The lead is enriched and scored against your ideal customer.'),
         ('HubSpot','Record','The CRM record is created with source and score.'),
         ('Gmail · WhatsApp','Follow up','Personalised follow-ups go out on a schedule.'),
         ('Calendly','Book','The lead picks a slot and the rep gets a briefing.')],
  pk=[('Lead routing only','₹15K–₹25K','$1,500–$2,500','1 week',['Capture and CRM sync','AI scoring','Slack alerts'],'Teams that just need speed to first reply.'),
      ('Full engine','₹40K–₹60K','$3,500–$5,000','2 to 3 weeks',['Capture, scoring, follow-ups','Calendar booking','Weekly source report'],'B2B and service businesses with steady inbound.'),
      ('Engine + tuning','From ₹60K','From $5,000','3 weeks + care plan',['Everything above','Monthly message tuning','Conversion reporting'],'Teams where inbound is the main growth channel.')],
  proof=['saas-lead-scoring','real-estate-portal-leads','coaching-enquiry-fees'],
  faq=[('Will AI send messages without us checking?','Only if you want it to. By default, follow-ups are drafted by AI and sent after a one-click approval.'),
       ('Which lead sources can you connect?','Website forms, Typeform, Facebook and Google lead ads, WhatsApp, email, IndiaMART, JustDial and property portals.'),
       ('How fast is the first reply?','Under a minute for an automated acknowledgement, and minutes for a personalised reply once approved.'),
       ('Do we need a CRM first?','No. We can start on Google Sheets or Airtable and move you to a CRM when volume justifies it.')]),

 dict(slug='client-onboarding', blurb='A signed contract sets up folders, channels, the invoice and the kickoff on its own.', group='By job', k='Contract to kickoff', name='Client Onboarding Automation',
  h1='Client onboarding that starts the moment the contract is signed, <span class="grad">every step, in order.</span>',
  intro='We turn the checklist your team runs for every new client into a system that runs itself: the welcome email, document collection, workspace and channel setup, project board, invoice and kickoff booking, triggered by the signed contract and tracked to completion. New clients feel looked after from day one, and nothing depends on someone remembering step seven.',
  tools=['Google Workspace','Notion','Slack','Asana','Razorpay','Calendly'],
  pains=['Onboarding a client takes three days of copy-paste across six tools.',
         'Steps get skipped when the person who usually does them is away.',
         'Clients wait for a welcome email and wonder if they made the right choice.',
         'Documents and access are chased over email for weeks.'],
  deliv=['Your onboarding checklist mapped step by step, with owners and timings.',
         'Automatic welcome email and document request with reminders.',
         'Workspace setup: shared folder, Slack channel, project board and templates.',
         'First invoice raised and kickoff call booked automatically.',
         'An onboarding tracker showing every client’s progress, plus docs and a walkthrough.'],
  steps=[('E-sign','Signed','A signed contract triggers the flow.'),
         ('Gmail','Welcome','A personalised welcome and document request go out.'),
         ('Google Drive · Slack','Set up','Folder, channel and board are created from templates.'),
         ('Razorpay','Invoice','The first invoice is raised and sent.'),
         ('Calendly','Kickoff','The client books the kickoff; the team gets a brief.')],
  pk=[('Core onboarding','₹8K–₹15K','$800–$1,500','1 week',['Welcome and document request','Folder and channel setup','Kickoff booking'],'Agencies and consultants with a simple checklist.'),
      ('Full onboarding system','₹25K–₹40K','$2,500–$3,500','2 weeks',['Everything in core','Project board from templates','Invoice and tracker'],'Teams onboarding 5+ clients a month.'),
      ('Onboarding + care','From ₹40K','From $3,500','2 weeks + care plan',['Everything above','New service templates added','Monthly review'],'Growing agencies with several service lines.')],
  proof=['agency-client-onboarding','saas-lead-scoring','monday-report-builder'],
  faq=[('Which e-sign tools work?','Any that sends a webhook or email on completion, including common e-sign apps and simple PDF sign-offs.'),
       ('Can different services have different onboarding?','Yes. Each service line gets its own template, picked from the contract or deal type.'),
       ('What if a client does not send documents?','They get polite reminders on a schedule, and your team is alerted after the last one.'),
       ('Do we keep using our project tool?','Yes. We build on the tools you already use, such as Notion, Asana, ClickUp or Trello.')]),

 dict(slug='automated-reporting', blurb='Numbers pulled from every tool and summarised before your Monday meeting.', group='By job', k='Data to decisions', name='Automated Reporting & Dashboards',
  h1='Reports that build themselves from live data and land <span class="grad">before your Monday meeting.</span>',
  intro='We pull numbers from your payment, sales, CRM, ad and accounting tools on a schedule, clean and combine them, have AI write the summary of what changed and why it matters, and deliver the report to email, Slack or WhatsApp, with an archive in Notion or Google Drive. No more Monday mornings spent copying numbers between tabs.',
  tools=['Stripe','Razorpay','HubSpot','Google Analytics','Meta Ads','Looker Studio'],
  pains=['Someone loses half a day every week pulling numbers from five tools.',
         'Reports arrive late, so decisions are made on last month’s numbers.',
         'Every department has its own spreadsheet and its own version of revenue.',
         'Nobody notices a metric falling until it shows up in the bank balance.'],
  deliv=['A metric list with one agreed definition for each number.',
         'Scheduled data pulls from every source, cleaned and combined.',
         'An AI-written summary of what changed, with the numbers behind it.',
         'Delivery to email, Slack or WhatsApp, and an archive in Notion or Drive.',
         'Threshold alerts for the metrics that matter, plus docs and a walkthrough.'],
  steps=[('Schedule','Trigger','Every Monday at 8 am, or on your schedule.'),
         ('Stripe · HubSpot','Pull','Data is pulled from every connected source.'),
         ('Google Sheets','Combine','Numbers are cleaned, joined and compared with last period.'),
         ('OpenAI','Summarise','AI writes what changed and why it matters.'),
         ('Slack · Email','Deliver','The report lands with stakeholders and is archived.')],
  pk=[('Weekly report','₹15K–₹20K','$1,500–$2,000','1 week',['Up to 3 sources','AI summary','Email or Slack delivery'],'Founders who want one Monday report.'),
      ('Reporting system','₹35K–₹50K','$3,000–$4,500','2 to 3 weeks',['Up to 8 sources','Dashboard in Looker Studio','Threshold alerts'],'Teams with several departments.'),
      ('Reporting + care','From ₹50K','From $4,500','3 weeks + care plan',['Everything above','New metrics added','Monthly accuracy check'],'Businesses that run on their numbers.')],
  proof=['monday-report-builder','distributor-collections','d2c-cod-cart-recovery'],
  faq=[('Can it read from our database?','Yes. We connect to PostgreSQL, MySQL, BigQuery and most SaaS tools through their APIs.'),
       ('Will the AI summary be accurate?','It only describes the numbers in the report, and the numbers come straight from your sources. Each claim sits next to the figure it is based on.'),
       ('Do we need a BI tool?','No. Many teams are happy with an email or Slack report. Looker Studio dashboards are optional.'),
       ('How often can reports run?','Daily, weekly or monthly, and alerts can run every hour.')]),

 dict(slug='ai-support-desk', blurb='Tickets classified, answered from your docs and routed with a drafted reply.', group='By job', k='Tickets to answers', name='AI Support Desk',
  h1='An AI support desk that classifies, routes and answers tickets <span class="grad">the moment they arrive.</span>',
  intro='We connect your inbox, help desk, WhatsApp and web chat to an AI layer that reads every ticket, works out urgency and topic, answers common questions from your knowledge base, routes the rest to the right person with a drafted reply, and acknowledges the customer instantly. Urgent issues never sit in a queue, and agents spend their time on problems that need a person.',
  tools=['Freshdesk','Zendesk','Gmail','WhatsApp Business API','Claude','Slack'],
  pains=['Urgent tickets sit behind password resets in one long queue.',
         'Customers wait hours for even an acknowledgement.',
         'Agents rewrite the same answers from the help docs every day.',
         'Nobody knows which topics drive the most tickets this month.'],
  deliv=['A ticket taxonomy (topics, urgency levels, owners) agreed with your team.',
         'AI classification and routing on every new ticket, across every channel.',
         'An answer bot over your help docs and SOPs, with sources and a confidence threshold.',
         'Drafted replies for agents to approve or edit, and instant acknowledgements.',
         'A weekly topic and response-time report, plus docs and a walkthrough.'],
  steps=[('Gmail · WhatsApp','Receive','A ticket arrives from any channel.'),
         ('Claude','Classify','Urgency and topic are set and the customer is matched.'),
         ('Knowledge base','Answer','Common questions are answered with a source.'),
         ('Slack','Route','Everything else goes to the right agent with a draft.'),
         ('Freshdesk','Track','Status and response times are tracked and reported.')],
  pk=[('Triage and routing','₹20K–₹30K','$2,000–$3,000','1 to 2 weeks',['Classification and routing','Instant acknowledgement','Slack alerts for urgent tickets'],'Teams with one inbox and growing volume.'),
      ('Full support desk','₹30K–₹60K','$3,000–$5,000','2 to 4 weeks',['Everything in triage','Knowledge-base answer bot','Agent reply drafts'],'Support teams of 2 to 15 agents.'),
      ('Multi-channel + care','From ₹1L','From $6,000','4 weeks + care plan',['Email, WhatsApp and chat','Analytics dashboard','Monthly tuning'],'High-volume support operations.')],
  proof=['ecommerce-ticket-triage','clinic-whatsapp-assistant','shopify-listing-generator'],
  faq=[('Will customers know they are talking to AI?','We recommend saying so. The bot introduces itself and offers a person at any time.'),
       ('What if the AI gives a wrong answer?','It answers only above a confidence threshold, cites the source document, and hands everything else to an agent.'),
       ('Which help desks do you support?','Freshdesk, Zendesk, Zoho Desk, Intercom, Gmail and shared inboxes, plus WhatsApp and web chat.'),
       ('How long does the knowledge base take?','We build it from your existing docs and FAQs in a few days, and improve it from real tickets.')]),

 dict(slug='automation-audit', blurb='Find what to automate first, with tools and fixed prices for each process.', group='Start here', k='Not sure where to start', name='Automation Audit',
  h1='The automation audit: find out what to automate first, <span class="grad">and what it will cost.</span>',
  intro='Start with a free 30-minute call. For teams with several processes, the deep audit inventories up to 10 processes, scores each one by hours saved and risk, recommends the tools for each, and gives you a build plan with fixed price bands. The fee is credited against any build that follows, and the plan is yours to take to any builder.',
  tools=['Process map','Hours-saved score','Tool choice per process','Fixed price bands'],
  pains=['You know your team is buried in manual work but not which task to fix first.',
         'You have tried automation before and it broke quietly.',
         'Every vendor quotes something different and you cannot compare them.',
         'You need a business case before spending money.'],
  deliv=['Up to 10 processes listed and mapped with the people who run them.',
         'Each process scored by hours saved per month, error risk and ease of build.',
         'A tool recommendation for each process with the reason written beside it.',
         'A build plan with fixed price bands, timelines and the expected payback.',
         'A 60-minute walkthrough with your team, and the full document to keep.'],
  steps=[('Call','Listen','A 15-minute call to understand the business and scope the audit.'),
         ('Interviews','Map','We map each process with the people who do it.'),
         ('Scoring','Rank','Processes are scored by hours saved, risk and effort.'),
         ('Plan','Price','Each one gets a tool choice, a price band and a timeline.'),
         ('Walkthrough','Decide','We walk your team through the plan in 60 minutes.')],
  pk=[('Free audit call','Free','Free','30 minutes',['Your top 3 automation opportunities','Rough cost bands','A clear next step'],'Anyone wondering where to start.'),
      ('Deep audit','₹10K','$300','5 to 7 working days',['Up to 10 processes scored','Tool choice per process','Build plan with prices'],'Teams with several manual processes.'),
      ('Audit + first build','Audit fee credited','Audit fee credited','Audit + 1 to 4 weeks',['Everything in the deep audit','Fee credited to the build','Highest-value workflow built first'],'Teams ready to move after the plan.')],
  proof=['saas-lead-scoring','invoice-extraction-tally','agency-client-onboarding'],
  faq=[('Is the free call really free?','Yes. 30 minutes, no charge and no obligation. You leave with your top opportunities whether or not you hire us.'),
       ('What happens to the audit fee if we hire you?','It is credited in full against the first build.'),
       ('Can we give the plan to another builder?','Yes. The plan is yours, written so that any competent builder can follow it.'),
       ('How much of our time does it take?','About 2 to 3 hours in total across the interviews and the walkthrough.')]),
]

# ---------------------------------------------------------------- work (example builds)
WORK = [
 dict(slug='clinic-whatsapp-assistant', title='WhatsApp Appointment Assistant', sub='Patients book at midnight, and still show up.', ind='Healthcare', who='Multi-branch clinic', time='2 weeks', result='Bookings handled 24/7',
  summary='An AI assistant on the clinic’s WhatsApp number answers questions, books appointments into each doctor’s calendar and sends reminders that cut no-shows.',
  tools=['WhatsApp Business API','OpenAI','Google Calendar','Google Sheets'],
  inp=('WhatsApp · patient', ['Hi, is Dr. Mehta available Saturday morning?','Need a dental cleaning, around 10 if possible']),
  out=('Appointment', [('Patient','Riya S.'),('Doctor','Dr. Mehta, Dental'),('Slot','Sat, 10:30 am'),('Branch','Andheri West'),('Reminders','24 h · 2 h')], 'Booked and confirmed on WhatsApp'),
  stats=[('24/7','bookings and replies, including nights and Sundays'),('−30%','no-show target with 24 h and 2 h reminders'),('0','calls needed to book a routine visit')],
  steps=[('WhatsApp','Ask','The patient asks in plain language, in English or Hindi.'),('OpenAI','Understand','The assistant finds the doctor, service and preferred time.'),('Google Calendar','Book','Real availability is checked and the slot is held.'),('WhatsApp','Confirm','The patient confirms and gets the branch location.'),('WhatsApp','Remind','Reminders go out at 24 hours and 2 hours before.')],
  feats=[('Handoff','Anything medical goes to a person, with the chat attached',"The assistant books and answers logistics. Symptoms, reports or anything it is unsure about are handed to front-desk staff with the full conversation, so the patient never repeats themselves.",['Medical questions always go to staff','One-tap takeover from the shared inbox','Assistant pauses until handed back'],[('Booking request','Assistant','ai-t'),('Question about a report','Staff','warn-t'),('Change of slot','Assistant','ai-t')]),
         ('Reminders','No-shows found before the slot, not after',"Each booking gets two reminders with confirm and reschedule buttons. A cancelled slot is released to the calendar immediately, so the doctor’s time is not wasted.",['24 h and 2 h reminders','Reschedule in one tap','Freed slots go back on the calendar'],[('Sat 10:30 · Riya S.','Confirmed','ok-t'),('Sat 11:00 · Arjun P.','Rescheduled','warn-t'),('Sat 11:30 · Open','Released','ai-t')])],
  svc='whatsapp-ai-assistant'),

 dict(slug='d2c-cod-cart-recovery', title='COD Confirmation & Cart Recovery', sub='Fewer fake orders, more finished checkouts.', ind='E-commerce', who='D2C fashion brand', time='10 days', result='RTO cut on COD orders',
  summary='Every cash-on-delivery order is confirmed on WhatsApp before it ships, and every abandoned cart gets a timed reminder with an offer.',
  tools=['Shopify','WhatsApp Business API','Razorpay','Google Sheets'],
  inp=('Shopify · new COD order', ['Order #4821 · ₹1,499 · Cash on delivery','Customer: Karan, Jaipur']),
  out=('Order status', [('Order','#4821'),('Payment','COD'),('WhatsApp','Confirmed by customer'),('Tag','cod-confirmed'),('Dispatch','Released to courier')], 'Shipped only after confirmation'),
  stats=[('100%','of COD orders confirmed before dispatch'),('10–15%','of abandoned carts recovered on WhatsApp'),('2 min','average time to customer confirmation')],
  steps=[('Shopify','Order','A COD order or abandoned checkout fires a webhook.'),('WhatsApp','Confirm','The customer gets confirm, cancel and edit-address buttons.'),('Shopify','Tag','The order is tagged confirmed or held.'),('Razorpay','Convert','Customers can switch to prepaid with a payment link.'),('Google Sheets','Report','Confirmations, RTO and recoveries are logged daily.')],
  feats=[('Hold rule','Unconfirmed orders never leave the warehouse',"Orders without a confirmation in 12 hours get one more nudge, then are held for review. The packing team only sees orders that are tagged confirmed.",['Confirm, cancel or edit address','Second nudge at 12 hours','Prepaid switch with a payment link'],[('#4821 · ₹1,499','Confirmed','ok-t'),('#4822 · ₹899','Awaiting reply','warn-t'),('#4823 · ₹2,199','Switched to prepaid','ai-t')]),
         ('Cart recovery','A reminder that arrives while they still want it',"Abandoned carts get a WhatsApp reminder at 1 hour with the product image, and a small offer at 24 hours. Messages stop the moment the order is placed.",['1 h reminder with product image','24 h offer, once','Stops instantly on purchase'],[('Cart · Linen shirt','Reminder sent','ai-t'),('Cart · Kurta set','Recovered','ok-t'),('Cart · Sneakers','Offer at 24 h','warn-t')])],
  svc='shopify-automation'),

 dict(slug='invoice-extraction-tally', title='Invoice & Receipt Extraction to Tally', sub='From inbox to ledger without typing.', ind='Finance', who='Accounting firm', time='3 weeks', result='Under 90 s per invoice',
  summary='Vendor invoices from email and WhatsApp are read by AI, checked for GST and totals, approved in Slack when unclear, and posted to Tally with a link to the original.',
  tools=['Gmail','OpenAI Vision','Tally','Slack','Google Drive'],
  inp=('Gmail · vendor invoice', ['Invoice INV-2207 from Shree Packaging (PDF)','Attached: 1 file · 2 pages']),
  out=('Tally voucher', [('Vendor','Shree Packaging'),('GSTIN','24ABCDE1234F1Z5'),('Taxable','₹42,500'),('GST 18%','₹7,650'),('Total','₹50,150')], 'Posted to Tally · source PDF linked'),
  stats=[('90%','less time per invoice: 12 minutes to under 90 seconds'),('500+','documents a month without manual entry'),('0','duplicate entries, caught before posting')],
  steps=[('Gmail · WhatsApp','Collect','Invoices arrive by email or WhatsApp photo.'),('OpenAI Vision','Extract','Vendor, GSTIN, items and taxes are read with confidence scores.'),('Rules','Validate','GST format, totals and duplicates are checked.'),('Slack','Approve','Low-confidence documents wait for one-click approval.'),('Tally','Post','The voucher is posted with a link to the source file.')],
  feats=[('Validation','Wrong numbers stop at the gate, not at filing time',"Each invoice is checked for a valid GSTIN, line items that add up to the total, the right tax rate and duplicates by vendor and number. Anything that fails waits for a person.",['GSTIN format and state code','Line items add up to the total','Duplicate check by vendor and number'],[('INV-2207 · Shree Packaging','Valid','ok-t'),('INV-0931 · Metro Supplies','Total mismatch','warn-t'),('INV-2207 · Shree Packaging','Duplicate held','warn-t')]),
         ('Audit trail','Every entry links back to its document',"Each Tally voucher carries a link to the original file in Google Drive, so any entry questioned by a client or auditor is one click from its source.",['Originals stored in Drive','Link on every voucher','Monthly log of every posting'],[('Voucher 1184','PDF linked','ok-t'),('Voucher 1185','Photo linked','ok-t'),('Voucher 1186','Approved by Neha','ai-t')])],
  svc='invoice-processing'),

 dict(slug='real-estate-portal-leads', title='Portal Lead Sync & Instant Brochure', sub='The first agent to reply wins the visit.', ind='Real estate', who='Residential developer', time='2 weeks', result='First reply under 1 minute',
  summary='Leads from property portals land in the CRM within seconds, get the project brochure on WhatsApp instantly, and are offered a site-visit slot.',
  tools=['99acres','MagicBricks','WhatsApp Business API','Zoho CRM','Google Calendar'],
  inp=('99acres · new lead', ['Enquiry: 2 BHK, Project Skyline','Budget ₹85L–₹1Cr · Pune']),
  out=('Zoho CRM lead', [('Name','Amit K.'),('Source','99acres'),('Interest','2 BHK · Skyline'),('Brochure','Sent on WhatsApp'),('Site visit','Sun, 11 am')], 'Assigned to sales · visit booked'),
  stats=[('<1 min','from portal enquiry to WhatsApp brochure'),('100%','of portal leads logged in the CRM'),('3x','target lift in site visits booked')],
  steps=[('99acres · MagicBricks','Capture','Portal leads are pulled the moment they arrive.'),('Zoho CRM','Dedupe','Repeat enquiries are merged into one record.'),('WhatsApp','Brochure','The project brochure and price sheet go out instantly.'),('Google Calendar','Visit','The lead picks a site-visit slot.'),('Zoho CRM','Nurture','A 30-day follow-up sequence runs until they visit.')],
  feats=[('Speed','A brochure in their hand before they call the next builder',"Portal leads usually enquire with several projects at once. The brochure, price sheet and a visit link arrive on WhatsApp within a minute, while the buyer is still looking.",['Brochure and price sheet attached','Visit slots from the sales calendar','Reply in the buyer’s language'],[('Amit K. · 2 BHK','Brochure sent','ok-t'),('Sneha R. · 3 BHK','Visit booked','ai-t'),('Rahul M. · 2 BHK','Follow-up day 3','warn-t')]),
         ('One record','Same buyer, three portals, one CRM record',"Buyers enquire on several portals. Records are matched by phone and email, so the sales team sees one buyer with every source, not three cold leads.",['Matched by phone and email','All sources on one record','Owner kept on repeat enquiries'],[('Amit K.','99acres + MagicBricks','ai-t'),('Sneha R.','Housing.com','ok-t'),('Rahul M.','Website form','ok-t')])],
  svc='crm-automation'),

 dict(slug='saas-lead-scoring', title='Lead Scoring & CRM Routing', sub='Every lead answered in minutes, by the right rep.', ind='SaaS', who='B2B SaaS company', time='2 weeks', result='Lead response 4 hours → 8 minutes',
  summary='Inbound leads are enriched and scored by AI, written to HubSpot and routed to the right rep in Slack with a summary, so hot leads never wait.',
  tools=['Website form','Claude','HubSpot','Slack','Gmail'],
  inp=('Website form · demo request', ['Priya N., Head of Ops, 120-person logistics firm','“We need to automate dispatch notes”']),
  out=('HubSpot contact', [('Company','FleetLine Logistics'),('Size','120 employees'),('Score','86 / 100 · High'),('Owner','Rahul (Mid-market)'),('Next step','Demo booked Tue')], 'Routed in Slack in 40 seconds'),
  stats=[('8 min','average first response, down from 4 hours'),('100%','of leads scored with the reason on the record'),('0','leads left without an owner')],
  steps=[('Website','Capture','A demo request or contact form is submitted.'),('Claude','Enrich','Company, size and need are filled in and scored.'),('HubSpot','Record','The contact is created or merged with the score.'),('Slack','Route','The right rep gets the lead with a summary.'),('Gmail','Reply','A personalised first reply is drafted for approval.')],
  feats=[('Scoring','A score with a reason, not a mystery number',"Each lead is scored against the ideal customer profile, and the reason is written on the record: company size, role, need and urgency. Reps can override it, and overrides tune future scores.",['Score and reason on every record','Rep override with one click','Tuned on won and lost deals'],[('FleetLine · 86','High · ops lead, 120 staff','ok-t'),('Studio Nine · 42','Low · 4 staff','warn-t'),('Arcadia · 71','Medium · evaluating','ai-t')]),
         ('Routing','The right rep hears about it first',"Leads are routed by segment and territory, with a Slack message that includes the summary and a one-click link to reply. If nobody picks it up in 15 minutes, the lead is escalated.",['Routed by segment and region','15-minute escalation','Summary and reply link in Slack'],[('#sales-midmarket','FleetLine → Rahul','ai-t'),('#sales-smb','Studio Nine → Meera','ai-t'),('Escalation','None needed','ok-t')])],
  svc='inbound-sales-engine'),

 dict(slug='agency-client-onboarding', title='Client Onboarding Autopilot', sub='Signed at 4 pm, ready by 8 pm.', ind='Services', who='Marketing agency', time='10 days', result='Onboarding 3 days → 4 hours',
  summary='A signed contract triggers every onboarding step in order: welcome email, document request, shared folder, Slack channel, project board, first invoice and kickoff booking.',
  tools=['E-sign','Gmail','Google Drive','Slack','Notion','Razorpay'],
  inp=('E-sign · contract completed', ['Bright Foods signed “Growth Retainer”','Start date: 1 Feb']),
  out=('New client workspace', [('Folder','Bright Foods / 2027'),('Slack','#client-bright-foods'),('Board','Notion · Growth template'),('Invoice','INV-0142 sent'),('Kickoff','Thu, 3 pm')], 'Client onboarded in 4 hours'),
  stats=[('4 hrs','to fully onboard a client, down from 3 days'),('12','manual steps replaced by one trigger'),('0','skipped steps when someone is on leave')],
  steps=[('E-sign','Trigger','The completed contract starts the flow.'),('Gmail','Welcome','A personalised welcome and document request go out.'),('Drive · Slack','Set up','Folder, channel and board are created from templates.'),('Razorpay','Invoice','The first invoice is raised and sent.'),('Calendly','Kickoff','The client books the kickoff and the team gets a brief.')],
  feats=[('Templates','Every service line gets its own playbook',"SEO, ads and content retainers each have their own folder structure, board and checklist. The contract type decides which template runs.",['One template per service','Board pre-filled with tasks','Owners assigned automatically'],[('Growth Retainer','Template A','ai-t'),('Ads Only','Template B','ai-t'),('One-off Project','Template C','ai-t')]),
         ('Tracking','A tracker that shows where every client is',"A Notion tracker shows each new client’s progress: documents received, access granted, invoice paid and kickoff held, so account managers know who to chase.",['Live status per client','Reminders for missing documents','Alert if kickoff is not booked in 3 days'],[('Bright Foods','Kickoff booked','ok-t'),('Nova Clinics','Awaiting documents','warn-t'),('UrbanFit','Invoice paid','ok-t')])],
  svc='client-onboarding'),

 dict(slug='distributor-collections', title='Payment Reminders & Collections', sub='Overdue invoices chased on schedule, politely.', ind='Finance', who='Wholesale distributor', time='2 weeks', result='Collection rate up 35%',
  summary='Overdue invoices in Zoho Books trigger a reminder sequence on WhatsApp and email, escalate to a call task on day 7, and alert finance with a daily summary.',
  tools=['Zoho Books','WhatsApp Business API','Gmail','Razorpay','Slack'],
  inp=('Zoho Books · overdue', ['INV-3381 · ₹1,84,000 · 5 days overdue','Customer: Gupta Traders, Indore']),
  out=('Collection status', [('Invoice','INV-3381'),('Amount','₹1,84,000'),('Reminders','Day 1, 3, 5 sent'),('Payment link','Razorpay'),('Status','Paid on day 6')], 'Marked paid in Zoho Books'),
  stats=[('+35%','collection rate on invoices past due'),('0','reminders typed by hand'),('Day 7','automatic escalation to a call task')],
  steps=[('Zoho Books','Detect','A daily check finds invoices past their due date.'),('WhatsApp','Remind','A polite reminder with a payment link goes out.'),('Gmail','Repeat','The sequence continues on days 3 and 5, firmer each time.'),('Slack','Escalate','On day 7, the account owner gets a call task.'),('Zoho Books','Close','Payments are matched and the sequence stops.')],
  feats=[('Tone','Reminders that get paid without damaging the relationship',"The tone changes with days overdue and customer history. Good customers get a gentle nudge; repeat late payers get firmer messages sooner.",['Tone set by days overdue','Payment link in every message','Stops the moment payment lands'],[('Day 1','Friendly reminder','ai-t'),('Day 5','Firm reminder','warn-t'),('Day 7','Call task to owner','warn-t')]),
         ('Visibility','Finance sees the whole ledger every morning',"A daily Slack summary lists what is overdue, what was collected yesterday and which accounts need a call, so nobody has to open the books to know where cash stands.",['Daily overdue summary','Collected yesterday','Accounts needing a call'],[('Overdue','₹6,40,000 · 14 invoices','warn-t'),('Collected yesterday','₹2,12,000','ok-t'),('Calls needed','3 accounts','ai-t')])],
  svc='invoice-processing'),

 dict(slug='monday-report-builder', title='Monday Report Builder', sub='The weekly report writes itself before the first meeting.', ind='SaaS', who='SaaS operations team', time='1 week', result='4 hours a week of reporting removed',
  summary='Revenue, pipeline and product numbers are pulled from Stripe, HubSpot and the product database every Monday, summarised by AI and delivered to Slack and Notion.',
  tools=['Stripe','HubSpot','PostgreSQL','OpenAI','Notion','Slack'],
  inp=('Schedule · Monday 8:00', ['Pull: Stripe MRR, HubSpot pipeline','Pull: active users from product DB']),
  out=('Weekly report', [('MRR','$84,200 (+3.1%)'),('New deals','14 ($21,600)'),('Churned','2 accounts'),('Active users','3,412 (+6%)'),('Summary','AI-written, 5 bullets')], 'Posted to #leadership · archived in Notion'),
  stats=[('4 hrs','of manual reporting removed every week'),('8:05','am, every Monday, before the first meeting'),('1','agreed definition for every metric')],
  steps=[('Schedule','Trigger','Every Monday at 8 am.'),('Stripe · HubSpot','Pull','Revenue and pipeline numbers are fetched.'),('PostgreSQL','Query','Product usage is pulled from the database.'),('OpenAI','Summarise','AI writes what changed and why it matters.'),('Slack · Notion','Deliver','The report is posted and archived.')],
  feats=[('Summary','Five bullets on what changed, each next to its number',"The AI summary only describes numbers in the report, comparing them with last week and last month. Each bullet sits next to the figure it is about, so the summary can be checked at a glance.",['Week-on-week and month-on-month','Every claim next to its number','Flags metrics past a threshold'],[('MRR +3.1%','Above target','ok-t'),('Churn 2 accounts','Watch','warn-t'),('Activation +6%','New high','ok-t')]),
         ('Archive','Every week kept, searchable, in Notion',"Each report is saved to a Notion database with its numbers as properties, so trends across months can be filtered without rebuilding anything.",['One page per week','Numbers stored as properties','Linked to the raw data pull'],[('Week 6','Archived','ok-t'),('Week 5','Archived','ok-t'),('Week 4','Archived','ok-t')])],
  svc='automated-reporting'),

 dict(slug='ecommerce-ticket-triage', title='Ticket Triage & Auto-Acknowledge', sub='Urgent issues first, every time.', ind='E-commerce', who='Online store support team', time='2 weeks', result='First response hours → seconds',
  summary='Every support email and WhatsApp message is classified by urgency and topic, acknowledged instantly, answered from the help docs when possible, and routed to the right agent with a draft reply.',
  tools=['Freshdesk','Gmail','WhatsApp Business API','Claude','Shopify','Slack'],
  inp=('Email · support', ['“My order #5512 says delivered but I never got it”','From: neha@…  · 2nd message today']),
  out=('Freshdesk ticket', [('Topic','Delivery issue'),('Urgency','P1 · repeat contact'),('Order','#5512 · Shopify'),('Agent','Vikram (Logistics)'),('Draft','Reply ready to approve')], 'Customer acknowledged in 12 seconds'),
  stats=[('12 s','to acknowledge every new ticket'),('40%','of questions answered from help docs'),('P1','tickets routed to a person immediately')],
  steps=[('Gmail · WhatsApp','Receive','A message arrives on any support channel.'),('Claude','Classify','Topic and urgency are set; repeat contacts are flagged.'),('Shopify','Look up','The order and its status are attached.'),('Slack','Route','The right agent gets the ticket with a draft.'),('Freshdesk','Track','Response times and topics are tracked.')],
  feats=[('Urgency','Delivery failures jump the queue; password resets do not',"Urgency comes from the topic, order value and whether the customer has written before. P1 tickets alert an agent in Slack straight away.",['Urgency from topic, value and history','Repeat contacts flagged','P1 alerts in Slack'],[('#5512 · Not delivered','P1','warn-t'),('#5519 · Size exchange','P3','ai-t'),('Password reset','Answered by bot','ok-t')]),
         ('Answers','Common questions answered, with the source',"Shipping times, return policy and size guides are answered from the help docs with a link to the source. Anything below the confidence threshold goes to an agent.",['Answers cite the help doc','Confidence threshold','Agent takeover any time'],[('Return policy','Answered · doc linked','ok-t'),('COD available?','Answered · doc linked','ok-t'),('Damaged item','To agent','warn-t')])],
  svc='ai-support-desk'),

 dict(slug='coaching-enquiry-fees', title='Enquiry Assistant & Fee Reminders', sub='Parents get answers, fees get paid on time.', ind='Education', who='Coaching institute', time='2 weeks', result='Fee follow-ups fully automated',
  summary='A WhatsApp assistant answers course enquiries and books demo classes, and a fee engine sends reminders with payment links and updates the records when parents pay.',
  tools=['WhatsApp Business API','OpenAI','Google Sheets','Razorpay','Google Calendar'],
  inp=('WhatsApp · parent', ['What are the timings for the Class 10 maths batch?','Is there a demo class this week?']),
  out=('Enquiry record', [('Student','Class 10 · Maths'),('Batch','Mon-Wed-Fri, 5 pm'),('Demo','Thu, 5 pm'),('Fee plan','Quarterly'),('Counsellor','Ms. Rao')], 'Demo booked · counsellor notified'),
  stats=[('100%','of fee reminders sent without staff time'),('24/7','answers on batches, fees and timings'),('2x','target lift in demo-class bookings')],
  steps=[('WhatsApp','Ask','A parent or student asks about courses.'),('OpenAI','Answer','Batch timings, fees and syllabus are answered.'),('Google Calendar','Demo','A demo class is booked.'),('Razorpay','Collect','Fee reminders carry a payment link.'),('Google Sheets','Update','Payments update the fee register automatically.')],
  feats=[('Enquiries','Evening enquiries answered while parents are still deciding',"Most enquiries arrive after work hours. The assistant answers batch, fee and syllabus questions, books a demo class and passes warm leads to a counsellor in the morning.",['Answers from the course sheet','Demo booking','Morning lead list for counsellors'],[('Class 10 · Maths','Demo booked','ok-t'),('JEE · Physics','Counsellor call','ai-t'),('Class 8 · Science','Answered','ok-t')]),
         ('Fees','Reminders that parents can pay from in one tap',"Fee reminders go out before the due date with a Razorpay link. Paid fees update the register instantly, and the office sees who is still pending each morning.",['Reminder 5 days before due','Payment link in every message','Register updated on payment'],[('Aarav · Q2 fee','Paid','ok-t'),('Diya · Q2 fee','Reminder sent','warn-t'),('Kabir · Q2 fee','Paid','ok-t')])],
  svc='whatsapp-ai-assistant'),

 dict(slug='shopify-listing-generator', title='AI Product Listing Generator', sub='From a product photo to a Shopify draft in two minutes.', ind='E-commerce', who='Ethnic wear store', time='2 weeks', result='Listing 20 min → 2 min',
  summary='Product photos and supplier notes are read by AI, turned into titles, descriptions, tags and variants in the store’s style, reviewed in Airtable, and created as Shopify drafts.',
  tools=['OpenAI Vision','Google Drive','Airtable','Shopify'],
  inp=('Google Drive · new photos', ['IMG_2041.jpg · IMG_2042.jpg','Note: cotton, sizes S–XL, ₹1,299']),
  out=('Shopify draft', [('Title','Indigo Block Print Cotton Kurta'),('Price','₹1,299'),('Sizes','S · M · L · XL'),('Tags','kurta, block print, cotton'),('Status','Ready to publish')], 'Created as a Shopify draft'),
  stats=[('2 min','per listing, down from 20'),('30','products a day without extra staff'),('<1%','listing errors after review')],
  steps=[('Google Drive','Upload','Photos and a short note are dropped in a folder.'),('OpenAI Vision','Read','Colour, pattern, fabric and type are identified.'),('OpenAI','Write','Title, description and tags follow the store style guide.'),('Airtable','Review','Unclear products are flagged for a person.'),('Shopify','Draft','Approved products are created as drafts.')],
  feats=[('Style guide','Product 300 reads like product 1',"Every title follows colour · pattern · fabric · type, every description follows the same length and tone, and every product gets the same tag set, so the catalogue stays consistent as it grows.",['One title pattern','Consistent tags and sizes','Descriptions in the store voice'],[('Indigo Block Print Kurta','Pattern OK','ok-t'),('Rani Pink Cotton Saree','Pattern OK','ok-t'),('Mint Chiffon Dupatta','Pattern OK','ok-t')]),
         ('Review gate','Unclear products wait for a person',"If the photo is blurry or a price or size is missing, the product is flagged in Airtable instead of drafted with gaps. Nothing half-filled reaches the store.",['Missing fields flagged','Blurry photos flagged','Only complete products drafted'],[('Kurta set','Ready','ok-t'),('Lehenga','Price missing','warn-t'),('Silk stole','Ready','ok-t')])],
  svc='shopify-automation'),

 dict(slug='recruitment-resume-screening', title='Resume Screening Pipeline', sub='A ranked shortlist in minutes, not days.', ind='Services', who='Recruitment agency', time='2 weeks', result='Shortlist in minutes',
  summary='Resumes from email and job boards are parsed, scored against the job description with reasons, ranked in a shared sheet, and top candidates are invited to book an interview.',
  tools=['Gmail','OpenAI','Google Drive','Google Sheets','Calendly'],
  inp=('Gmail · application', ['Resume: Ananya_Iyer.pdf','Role: Senior Accountant, Mumbai']),
  out=('Shortlist row', [('Candidate','Ananya Iyer'),('Experience','6 yrs · Big 4'),('Match','88 / 100'),('Reasons','GST, Tally, team lead'),('Next','Interview link sent')], 'Ranked #2 of 140 applicants'),
  stats=[('140','resumes ranked in under 10 minutes'),('100%','of scores with written reasons'),('1 day','from job post to first interviews')],
  steps=[('Gmail · job boards','Collect','Applications are collected into one folder.'),('OpenAI','Parse','Experience, skills and history are extracted.'),('OpenAI','Score','Each resume is scored against the job description.'),('Google Sheets','Rank','Candidates are ranked with reasons.'),('Calendly','Invite','Top candidates get an interview link.')],
  feats=[('Fair scoring','Every score explains itself',"Scores come with the reasons that drove them: skills matched, years of relevant experience and gaps. Recruiters can override any score, and personal details like age or photo are ignored.",['Reasons on every score','Recruiter override','Personal details excluded'],[('Ananya I. · 88','GST, Tally, team lead','ok-t'),('Rohit S. · 74','Strong Tally, no GST','ai-t'),('Meera K. · 52','Junior level','warn-t')]),
         ('Speed','Interviews booked the same day the role goes live',"Top candidates receive an interview link automatically, and the hiring manager gets a shortlist summary in the morning.",['Auto-invite above a set score','Morning shortlist for the manager','Rejection emails on approval'],[('Top 10','Invited','ok-t'),('Next 20','On hold','ai-t'),('Rest','Rejection drafted','warn-t')])],
  svc='invoice-processing'),
]

SVC_BY = {s['slug']: s for s in SERVICES}
WORK_BY = {w['slug']: w for w in WORK}

# ---------------------------------------------------------------- shared chrome
def head(p, title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add('js');addEventListener('load',()=>{{if(!window.observeReveals)document.documentElement.classList.remove('js')}})</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Inter+Tight:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>

<nav id="nav" aria-label="Main">
  <div class="wrap nav-in">
    <a href="{p}index.html" class="logo" aria-label="Mozloo home"><span class="logo-mark" aria-hidden="true">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18V6l8 8 8-8v12"/></svg></span>Mozloo</a>
    <div class="nav-links" id="navLinks">
      <a href="{p}index.html">Home</a><a href="{p}services.html">Services</a><a href="{p}work.html">Work</a><a href="{p}index.html#pricing">Pricing</a><a href="{p}index.html#faq">FAQ</a>
    </div>
    <a href="#contact" class="btn btn-primary nav-cta">Book a free audit</a>
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="navLinks">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</nav>
'''

def contact(eyebrow, h2, lead, options):
    opts = ''.join(f'<option>{E(o)}</option>' for o in options)
    return f'''
<section id="contact" style="padding-top:40px">
  <div class="wrap">
    <div class="cta-box">
            <div>
        <span class="eyebrow">{eyebrow}</span>
        <h2 class="h2">{h2}</h2>
        <p class="lead">{lead}</p>
        <div class="cta-bot" aria-hidden="true"><div class="bot" data-bot></div></div>
      </div>
      <div>
        <form id="form" novalidate>
          <div class="row2">
            <input class="in" name="name" placeholder="Your name" autocomplete="name" required aria-label="Your name">
            <input class="in" name="email" type="email" placeholder="Work email" autocomplete="email" required aria-label="Work email">
          </div>
          <div class="row2">
            <input class="in" name="company" placeholder="Company" autocomplete="organization" aria-label="Company">
            <select class="in" name="topic" aria-label="Topic"><option value="">What do you need?</option>{opts}<option>Not sure yet</option></select>
          </div>
          <textarea class="in" name="msg" placeholder="Describe the manual process in a few lines" aria-label="Describe the process"></textarea>
          <div class="err-msg" id="err" role="alert"></div>
          <button class="btn btn-white" type="submit" style="justify-content:center">Request my free audit</button>
        </form>
        <div class="ok-msg" id="ok" role="status">Thanks! We'll reply within one working day to book your audit.</div>
      </div>
    </div>
  </div>
</section>
'''

def foot(p):
    svc_links = ''.join(f'<a href="{p}services/{s["slug"]}.html">{E(s["name"])}</a>' for s in SERVICES[:4])
    return f'''</main>

<footer>
  <div class="wrap">
    <div class="foot">
      <div style="max-width:320px"><a href="{p}index.html" class="logo"><span class="logo-mark" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18V6l8 8 8-8v12"/></svg></span>Mozloo</a>
        <p style="color:var(--muted);font-size:14px;margin-top:14px">AI automation systems for teams in India and abroad.</p></div>
      <div class="foot-cols">
        <div><h5>Services</h5><a href="{p}services.html">All services</a>{svc_links}</div>
        <div><h5>Company</h5><a href="{p}work.html">Work</a><a href="{p}services/automation-audit.html">Automation audit</a><a href="{p}index.html#pricing">Pricing</a><a href="#contact">Contact</a></div>
      </div>
    </div>
    <div class="copy"><span>© <span class="yr"></span> Mozloo. All rights reserved.</span><span>WhatsApp · HubSpot · Zoho · Tally · Shopify · OpenAI</span></div>
  </div>
</footer>
<script src="{p}assets/site.js"></script>
</body>
</html>
'''

def flow(steps):
    return '<div class="flow-steps" data-stagger>' + ''.join(
        f'<div class="fstep" data-tilt><div class="n">{i+1:02d}</div><span class="tool">{E(t)}</span><h4>{E(h)}</h4><p>{E(d)}</p></div>'
        for i, (t, h, d) in enumerate(steps)) + '</div>'

def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items) + '</div>'

def work_card(p, w):
    return (f'<a class="pcard" data-tilt href="{p}work/{w["slug"]}.html"><span class="k">{E(w["ind"])} · Example</span>'
            f'<h4>{E(w["title"])}</h4><p class="r">{E(w["result"])}</p><span class="go">Read the build →</span></a>')

# ---------------------------------------------------------------- service page
def service_page(s):
    p = '../'
    chips = ''.join(f'<span>{E(t)}</span>' for t in s['tools'])
    rows = ''.join(f'''<tr><td>{E(n)}</td><td class="pr">{E(inr)}<small>{E(usd)}</small></td><td>{E(t)}</td>
      <td><ul>{''.join(f'<li>{E(x)}</li>' for x in inc)}</ul></td><td>{E(best)}</td></tr>''' for n, inr, usd, t, inc, best in s['pk'])
    others = ''.join(f'<a href="{o["slug"]}.html">{E(o["name"])}</a>' for o in SERVICES if o['slug'] != s['slug'])
    body = f'''
<main>
<section class="page-hero">
  <div class="glow-bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="ph-grid">
      <div>
        <nav class="crumb" aria-label="Breadcrumb"><a href="{p}index.html">Home</a><span aria-hidden="true">/</span><a href="{p}services.html">Services</a><span aria-hidden="true">/</span><span>{E(s["name"])}</span></nav>
        <h1>{s["h1"]}</h1>
        <p class="lead">{E(s["intro"])}</p>
        <div class="ctas"><a href="#contact" class="btn btn-primary">Book a free audit</a><a href="#pricing" class="btn btn-ghost">See packages</a><span class="cta-note">30 minutes, no charge</span></div>
        <div class="chips">{chips}</div>
      </div>
      <div class="visual" aria-hidden="true">
        <span class="ring" style="inset:14% 12%" data-speed="0.08"></span>
        <div class="bot" data-bot></div>
      </div>
    </div>
  </div>
</section>

<section style="padding-top:40px">
  <div class="wrap">
    <span class="eyebrow">The week you have now</span>
    <h2 class="h2" style="margin-bottom:40px">If this is your week, <br>you are in the right place.</h2>
    <div class="pains" data-stagger>{''.join(f'<div>{E(x)}</div>' for x in s["pains"])}</div>
  </div>
</section>

<section style="padding-top:40px">
  <div class="wrap" style="display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:60px" id="deliv-grid">
    <div><span class="eyebrow">Deliverables</span><h2 class="h2">What you get, <br>in the order it happens.</h2></div>
    <ol class="deliv" data-stagger>{''.join(f'<li>{E(x)}</li>' for x in s["deliv"])}</ol>
  </div>
</section>

<section style="padding-top:40px">
  <div class="wrap">
    <span class="eyebrow">How it runs</span>
    <h2 class="h2" style="margin-bottom:44px">Five steps, running <br>on their own.</h2>
    {flow(s["steps"])}
  </div>
</section>

<section id="pricing" style="padding-top:40px">
  <div class="wrap">
    <span class="eyebrow">Pricing</span>
    <h2 class="h2">Packages and price bands.</h2>
    <p class="lead" style="margin-bottom:40px">Fixed scope, quoted before work starts. Tool subscriptions stay in your own accounts and are billed separately.</p>
    <div class="ledger-wrap reveal"><table class="ptable">
      <thead><tr><th>Package</th><th>Price</th><th>Timeline</th><th>Includes</th><th>Best for</th></tr></thead>
      <tbody>{rows}</tbody></table></div>
  </div>
</section>

<section style="padding-top:40px">
  <div class="wrap">
    <span class="eyebrow">Proof</span>
    <h2 class="h2" style="margin-bottom:40px">Builds like this one.</h2>
    <div class="proofs" data-stagger>{''.join(work_card(p, WORK_BY[w]) for w in s["proof"])}</div>
  </div>
</section>

<section id="faq" style="padding-top:40px">
  <div class="wrap">
    <div style="text-align:center;margin-bottom:48px"><span class="eyebrow">FAQ</span><h2 class="h2">Questions buyers ask <br>before they hire.</h2></div>
    {faq(s["faq"])}
    <div style="max-width:820px;margin:60px auto 0"><span class="eyebrow">Other ways to work with us</span><div class="others">{others}<a href="{p}services.html">All services, with prices</a></div></div>
  </div>
</section>
'''
    return (head(p, f'{s["name"]} | Mozloo', s['intro'][:155]) + body +
            contact('Free automation audit', f'Talk to us about <br>{E(s["name"].lower())}.',
                    'Tell us what eats your week. We reply within one working day with a time for your free 30-minute audit.',
                    [s['name']] + [o['name'] for o in SERVICES if o['slug'] != s['slug']]) + foot(p))

# ---------------------------------------------------------------- work page
def work_page(w):
    p = '../'
    svc = SVC_BY[w['svc']]
    src, msgs = w['inp']; otitle, orows, ost = w['out']
    bubbles = ''.join(f'<div class="bubble" style="--i:{i}">{E(m)}</div>' for i, m in enumerate(msgs))
    rows = ''.join(f'<div class="row" style="--i:{i}"><span>{E(k)}</span><b style="font-weight:500">{E(v)}</b></div>' for i, (k, v) in enumerate(orows))
    feats = ''.join(f'''<div class="frow reveal"><div><span class="eyebrow">{E(k)}</span><h3>{E(h)}</h3><p>{E(t)}</p>
      <ul>{''.join(f'<li>{E(b)}</li>' for b in bl)}</ul></div>
      <div class="fvis" data-tilt>{''.join(f'<div class="line"><span>{E(a)}</span><em class="{c}">{E(b)}</em></div>' for a, b, c in vis)}<small>Rows are illustrative.</small></div></div>'''
      for k, h, t, bl, vis in w['feats'])
    related = [x for x in WORK if x['slug'] != w['slug'] and (x['ind'] == w['ind'] or x['svc'] == w['svc'])][:3]
    related += [x for x in WORK if x['slug'] != w['slug'] and x not in related][:3 - len(related)]
    body = f'''
<main>
<section class="page-hero" style="padding-bottom:60px">
  <div class="glow-bg" aria-hidden="true"></div>
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="{p}index.html">Home</a><span aria-hidden="true">/</span><a href="{p}work.html">Work</a><span aria-hidden="true">/</span><span>Example build</span></nav>
    <span class="eyebrow" style="margin-top:26px">Example build · {E(w["ind"])} · {E(w["who"])}</span>
    <h1 style="max-width:980px">{E(w["title"])}: <span class="grad">{E(w["sub"])}</span></h1>
    <p class="lead" style="max-width:760px">{E(w["summary"])}</p>
    <div class="chips">{''.join(f'<span>{E(t)}</span>' for t in w["tools"])}</div>
    <div class="case-meta reveal">
      <div><small>Result</small><b>{E(w["result"])}</b></div>
      <div><small>Build time</small><b>{E(w["time"])}</b></div>
      <div><small>Industry</small><b>{E(w["ind"])}</b></div>
      <div><small>Status</small><b>Example build</b></div>
    </div>
    <div class="io reveal" aria-label="What goes in and what comes out">
      <div class="io-in"><div class="io-src">{E(src)}</div>{bubbles}</div>
      <div class="io-mid"><div class="pulse"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>automated</div>
      <div class="io-out"><div class="hd"><span>{E(otitle)}</span><span>new record</span></div>{rows}<div class="st">{E(ost)}</div></div>
    </div>
  </div>
</section>

<section style="padding-top:20px">
  <div class="wrap"><div class="big3" data-stagger>{''.join(f'<div><b>{E(b)}</b><span>{E(t)}</span></div>' for b, t in w["stats"])}</div>
  <p class="note">Outcomes are the targets this build is designed and measured against.</p></div>
</section>

<section style="padding-top:40px">
  <div class="wrap">
    <span class="eyebrow">How it runs</span>
    <h2 class="h2" style="margin-bottom:44px">From the first message <br>to the finished record.</h2>
    {flow(w["steps"])}
  </div>
</section>

<section style="padding-top:20px">
  <div class="wrap">{feats}</div>
</section>

<section style="padding-top:20px">
  <div class="wrap">
    <div class="audit reveal" style="margin-top:0">
      <div><span class="eyebrow">Work with us</span><h3>Want this for your business?</h3>
        <p>This build comes from our {E(svc["name"])} service. Packages start at {E(svc["pk"][0][1])} ({E(svc["pk"][0][2])}), fixed price, agreed before the build.</p>
        <div style="display:flex;gap:12px;margin-top:26px;flex-wrap:wrap"><a href="{p}services/{svc["slug"]}.html" class="btn btn-primary">See {E(svc["name"])}</a><a href="#contact" class="btn btn-ghost">Book a free audit</a></div></div>
      <ul>{''.join(f'<li>{E(x)}</li>' for x in svc["deliv"][:4])}</ul>
    </div>
  </div>
</section>

<section style="padding-top:40px">
  <div class="wrap">
    <span class="eyebrow">More builds</span>
    <h2 class="h2" style="margin-bottom:40px">Related work.</h2>
    <div class="proofs" data-stagger>{''.join(work_card(p, r) for r in related)}</div>
    <p class="disclaim">This is an example build that shows the scope and typical outcome of this kind of system. Client case studies with their own figures will be published as projects ship.</p>
  </div>
</section>
'''
    return (head(p, f'{w["title"]} | Example build | Mozloo', w['summary'][:155]) + body +
            contact('Free automation audit', 'Want one of these <br>for your business?',
                    'Tell us what is closest to what you need. We reply within one working day with a time for your free 30-minute audit.',
                    [w['title'], svc['name']]) + foot(p))

# ---------------------------------------------------------------- sections inside services.html / work.html
def hire_cards():
    out = []
    for g, note in [('By tool', 'You know the tool. You need it connected and running properly.'),
                    ('By job', 'You know the outcome. We pick the tools for the process.')]:
        cards = ''
        for s in [x for x in SERVICES if x['group'] == g]:
            pb = ''.join(f'<div><span>{E(n)}</span><b>{E(inr)}<small>{E(usd)}</small></b></div>' for n, inr, usd, *_ in s['pk'])
            cards += (f'<a class="hcard" data-tilt href="services/{s["slug"]}.html"><span class="k">{E(s["k"])}</span><h4>{E(s["name"])}</h4>'
                      f'<p>{E(s["blurb"])}</p><div class="pb">{pb}</div>'
                      f'<div class="proof"><em>Example build</em>{E(WORK_BY[s["proof"][0]]["title"])}: {E(WORK_BY[s["proof"][0]]["result"])}</div></a>')
        out.append(f'<div class="group-title"><h3>{g}</h3><p>{note}</p></div>\n    <div class="hire two" data-stagger>{cards}</div>')
    return '\n    '.join(out)

def ledger_rows():
    return ''.join(f'''<tr data-ind="{E(w["ind"])}"><td class="no">{i+1:02d}</td><td>{E(w["who"])}<span class="ind">{E(w["ind"])}</span></td>
     <td><a class="sys" href="work/{w["slug"]}.html">{E(w["title"])}</a><span class="ex">Example</span></td>
     <td><div class="tags">{''.join(f'<span>{E(t)}</span>' for t in w["tools"])}</div></td><td class="res">{E(w["result"])}</td></tr>'''
     for i, w in enumerate(WORK))

def stack_bars():
    from collections import Counter
    # group tool spellings so the bars count families, not exact names
    fam = {'WhatsApp Business API':'WhatsApp API','OpenAI':'OpenAI / Claude','OpenAI Vision':'OpenAI / Claude','Claude':'OpenAI / Claude',
           'Google Sheets':'Google Workspace','Google Drive':'Google Workspace','Google Calendar':'Google Workspace','Gmail':'Google Workspace'}
    c = Counter(t for w in WORK for t in {fam.get(x, x) for x in w['tools']})
    n = len(WORK)
    return ''.join(f'<div class="sbar"><span>{E(t)}</span><div class="tr"><div class="fl" style="--w:{round(k/n*100)}%"></div></div><span>{k}/{n}</span></div>'
                   for t, k in c.most_common(6))

def work_hire():
    return ''.join(f'<a class="hcard" data-tilt href="services/{s["slug"]}.html"><span class="k">{E(s["name"])}</span>'
                   f'<h4>From {E(s["pk"][0][1].split("–")[0])} · {E(s["pk"][0][2].split("–")[0])}</h4><p>{E(s["pk"][0][5])}</p></a>'
                   for s in SERVICES if s['slug'] in ('whatsapp-ai-assistant','invoice-processing','inbound-sales-engine'))

def put(path, marker, content):
    s = open(path).read()
    pat = re.compile(rf'(<!-- {marker}:START -->).*?(<!-- {marker}:END -->)', re.S)
    assert pat.search(s), f'{marker} markers missing in {path}'
    open(path, 'w').write(pat.sub(lambda m: m.group(1) + '\n    ' + content + '\n    ' + m.group(2), s))

if __name__ == '__main__':
    root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(root)
    os.makedirs('services', exist_ok=True); os.makedirs('work', exist_ok=True)
    assert all(w['svc'] in SVC_BY for w in WORK) and all(x in WORK_BY for s in SERVICES for x in s['proof'])
    for s in SERVICES: open(f'services/{s["slug"]}.html', 'w').write(service_page(s))
    for w in WORK: open(f'work/{w["slug"]}.html', 'w').write(work_page(w))
    put('services.html', 'HIRE', hire_cards())
    put('work.html', 'LEDGER', ledger_rows())
    put('work.html', 'STACK', stack_bars())
    put('work.html', 'WHIRE', work_hire())
    # stamp a content hash on the shared CSS/JS links so browsers never serve a stale copy
    import glob, hashlib
    ver = hashlib.md5(open('assets/site.css', 'rb').read() + open('assets/site.js', 'rb').read()).hexdigest()[:8]
    for f in ['index.html', 'services.html', 'work.html'] + glob.glob('services/*.html') + glob.glob('work/*.html'):
        t = open(f).read()
        open(f, 'w').write(re.sub(r'(assets/site\.(?:css|js))(\?v=\w+)?"', rf'\1?v={ver}"', t))
    print(f'built {len(SERVICES)} service pages and {len(WORK)} work pages, assets v={ver}')
