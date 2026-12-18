#!/usr/bin/env python3
"""Builds the dziugas.ie pages. Edit the text here, run `python3 build.py`, and upload the folder.
Every page gets the same header, footer and SEO tags, so nothing drifts out of step.
The contact email comes from the SITE_EMAIL environment variable (set it before building)."""
import json, os, datetime

SITE = "https://dziugas.ie"
EMAIL = os.environ.get("SITE_EMAIL", "hello@dziugas.ie")
LINKEDIN = "https://www.linkedin.com/in/dziugas-lukasevicius"
NAME = "Dziugas Lukasevicius"
YEAR = datetime.date.today().year

ICONS = {
  "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
  "web": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
  "social": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
  "design": '<path d="M12 3a9 9 0 1 0 0 18c1 0 1.5-.7 1.5-1.5 0-1.2-1-1.3-1-2.5 0-1 .8-1.5 1.8-1.5H17a4 4 0 0 0 4-4c0-4.7-4-8.5-9-8.5z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10.5" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
  "tools": '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 1.4-1.4a4 4 0 0 0-5-5L5 13 3 11l8-8 2 2z"/>',
  "phone": '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
  "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
  "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
  "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
  "lead": '<path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/>',
  "bell": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/>',
  "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}
def ic(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg>'
def ticks(items): return '<ul class="ticks">' + "".join(f"<li>{ic('check')}<span>{t}</span></li>" for t in items) + "</ul>"

NAV = [("services.html", "Services"), ("portal.html", "Client portal"), ("work.html", "Work"), ("about.html", "About"), ("contact.html", "Contact")]

def page(file, title, desc, body, current=None, extra_head=""):
    canon = SITE + "/" + ("" if file == "index.html" else file)
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    ld = {
      "@context": "https://schema.org", "@type": "ProfessionalService", "name": "Dziugas — Digital marketing & websites",
      "url": SITE, "email": EMAIL, "founder": {"@type": "Person", "name": NAME, "sameAs": [LINKEDIN]},
      "areaServed": ["Dublin", "County Meath", "Ireland"], "image": SITE + "/assets/img/og.png",
      "description": "Google Ads, websites, social media ads and a client results app for clinics and local businesses in Dublin and Meath.",
      "address": {"@type": "PostalAddress", "addressLocality": "Dublin", "addressCountry": "IE"},
    }
    html = f'''<!doctype html>
<html lang="en-IE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="The website of a Dublin freelance digital marketer: Google Ads, websites, Instagram and Facebook ads, design and a client results app for clinics and local businesses. Black, grey and white minimal design with a phone mock-up, service cards, a case study and contact and book-a-call forms. Like an agency or freelancer portfolio site.">
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0a0a0a">
<meta property="og:type" content="website"><meta property="og:site_name" content="dziugas.ie">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/assets/img/og.png">
<meta property="og:locale" content="en_IE"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/inter-tight-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
<script type="application/ld+json">{json.dumps(ld)}</script>
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="logo" href="index.html" aria-label="dziugas.ie home"><span class="mark">D</span><span>dziugas<i>.ie</i></span></a>
  <button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav">{ic('menu')}</button>
  <nav class="nav" id="nav" aria-label="Main">{nav}<a class="btn coral" href="contact.html#call">Book a free call</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div><a class="logo" href="index.html"><span class="mark">D</span><span>dziugas<i>.ie</i></span></a>
    <p>Google Ads, websites and social ads for clinics and local businesses in Dublin and Meath, with your results in your own app.</p></div>
  <div><h4>Pages</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
  <div><h4>Get in touch</h4><ul>
    <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li>
    <li><a href="contact.html#call">Book a free call</a></li>
    <li>Based in Dublin, Ireland</li></ul></div>
  <div class="legal"><span>© {YEAR} {NAME}</span><span><a href="privacy.html">Privacy</a></span></div>
</div></footer>
<script src="js/site.js" defer></script>
</body>
</html>
'''
    with open(file, "w") as f: f.write(html)

def cta(title="Let’s see what your ads could be doing", text="Book a free 20-minute call. I’ll look at your website and ads first, so you get real ideas, not a sales pitch."):
    return f'''<section class="band"><div class="wrap"><div class="cta reveal">
  <div><h2>{title}</h2><p>{text}</p></div>
  <a class="btn dark" href="contact.html#call">{ic('cal')} Book a free call</a></div></div></section>'''

SERVICES = [
  ("search", "Google Ads", "Campaigns built around the treatments and services you actually want more of, with every call and enquiry tracked.", "services.html#google-ads"),
  ("web", "Websites", "Fast, mobile-first websites built from scratch, or fixes to the one you have, so visitors turn into bookings.", "services.html#websites"),
  ("social", "Instagram & Facebook ads", "Ads that show real work and real offers to people near you, with a clear next step to book.", "services.html#social"),
  ("design", "Design & print", "Posters, treatment plans, price lists and leaflets that match your brand.", "services.html#design"),
  ("tools", "Booking & tech help", "Booking systems like Dentally, tracking sheets and the small tech jobs nobody has time for.", "services.html#tech"),
  ("phone", "Your own results app", "See your leads, spend and updates on your phone, chat with me and get urgent help with one tap.", "portal.html"),
]
def service_cards():
    out = []
    for icn, t, d, h in SERVICES:
        cls = "card feature" if h == "portal.html" else "card"
        out.append(f'<a class="{cls} reveal" href="{h}"><span class="ic">{ic(icn)}</span><h3>{t}</h3><p>{d}</p><span class="more">Learn more →</span></a>')
    return '<div class="cards">' + "".join(out) + "</div>"

FAQ = [
  ("How much does it cost?", "It depends on what you need, so I don’t use one price list. Usually there’s a one-off setup fee and a monthly management fee, agreed in writing before anything starts. Your ad budget is paid straight to Google or Meta, so you always see exactly what’s spent on ads. After a free call you get a clear quote."),
  ("Can I try it before committing?", "Yes. We can start with a short trial period and a review at the end, so you see how it performs before deciding on anything longer."),
  ("How soon will I see results?", "Ads can bring calls within days of going live. The first few weeks are about learning which searches bring real patients or customers, then cutting the waste. You’ll see each step in your app."),
  ("Do you work with businesses outside Dublin?", "I’m based in Dublin and work with clinics and businesses across Dublin and Meath, and I meet in person where it helps. Ads and websites can be managed for anywhere in Ireland."),
  ("What do you need from me?", "Access to your Google Ads account (or I’ll set one up in your name), your website login if there’s website work, and 20 minutes to tell me which services you want more of."),
  ("Do you handle patient information?", "No. I work with ad and website numbers only. Patient details stay in your own systems, and the client app reminds everyone not to share health information in chat."),
]
def faq_html(items=FAQ):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"
def faq_ld(items=FAQ):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}) + "</script>\n"

# Shown only once js/reviews.js has real reviews in it.
REVIEWS_BLOCK = '''<section class="band soft" id="reviews" hidden><div class="wrap center">
  <p class="kicker">Reviews</p><h2>What clients say</h2><div class="reviews" data-reviews></div></div></section>'''

# ------------------------------------------------------------------ HOME
home = f'''
<section class="hero"><div class="wrap">
  <div class="hero-copy">
    <p class="kicker">Google Ads · Websites · Social ads</p>
    <h1>More bookings from Google, <em>without the guesswork.</em></h1>
    <p class="lead">I’m Dziugas, a Dublin-based digital marketer for clinics and local businesses. I run your ads and website, show you every result in your own app, and answer when you message.</p>
    <div class="btns"><a class="btn coral" href="contact.html#call">{ic('cal')} Book a free call</a><a class="btn line" href="services.html">See what I do</a></div>
    <ul class="hero-points"><li>{ic('check')} Free one-page ads plan</li><li>{ic('check')} Every lead tracked</li><li>{ic('check')} One person, fast replies</li></ul>
  </div>
  <div class="hero-art" aria-label="Example of the client results app on a phone">
    <div class="phone"><img src="assets/img/portal-dashboard.webp" alt="Client app showing leads, cost per lead and ad spend for the month" width="390" height="600" fetchpriority="high"></div>
    <div class="float f1"><span class="dot">{ic('lead')}</span><span><b>30 leads</b><small>this month, up 11%</small></span></div>
    <div class="float f2"><span class="dot">{ic('bell')}</span><span><b>New message</b><small>“Can we push braces?”</small></span></div>
    <span class="art-note">Example data</span>
  </div>
</div></section>

<div class="sectors"><div class="wrap"><span>Built for</span><span>Dental clinics</span><span>Orthodontists</span><span>Aesthetic & physio clinics</span><span>Growing local businesses</span></div></div>

<section class="band"><div class="wrap split">
  <div class="reveal"><p class="kicker">The problem</p><h2>Most small-business ads quietly waste money.</h2>
    <p class="lead">Not because Google Ads doesn’t work, but because nobody has the time to set it up properly and check it every week. Here’s what I usually find, and what I do about it.</p></div>
  <ol class="leaks reveal">
    <li><span class="n">1</span><div><b>Clicks from the wrong people</b><p>Job seekers, students and bargain hunters clicking ads meant for patients.</p><p class="fix">→ Tight keywords and long negative lists, checked weekly.</p></div></li>
    <li><span class="n">2</span><div><b>No idea what worked</b><p>Spend goes out every month, but calls and enquiries aren’t tracked back to the ads.</p><p class="fix">→ Call, form and booking tracking from day one.</p></div></li>
    <li><span class="n">3</span><div><b>Visitors who don’t book</b><p>Slow pages and hidden booking buttons lose people who were ready to book.</p><p class="fix">→ Clear, fast pages with one obvious next step.</p></div></li>
    <li><span class="n">4</span><div><b>Google changing things for you</b><p>“Auto-applied recommendations” quietly raise budgets and add broad keywords.</p><p class="fix">→ I switch them off and review every change myself.</p></div></li>
  </ol>
</div></section>

<section class="band soft"><div class="wrap">
  <div class="center"><p class="kicker">Services</p><h2>Everything marketing, in one place</h2>
  <p class="lead">Pick one thing or let me run the whole side of it. Either way, you deal with one person who knows your business.</p></div>
  {service_cards()}
</div></section>

<section class="band green"><div class="wrap">
  <p class="kicker">How it works</p><h2 style="color:#fff">From first call to results in your pocket</h2>
  <ol class="steps">
    <li class="reveal"><h3>Free call</h3><p>20 minutes about your business, the services you want more of and what’s worked before.</p></li>
    <li class="reveal"><h3>Free ads plan</h3><p>A one-page plan: campaigns, keywords, budget and what results to expect. Yours to keep.</p></li>
    <li class="reveal"><h3>Build & launch</h3><p>I set up tracking, campaigns and any website changes, and you approve before anything goes live.</p></li>
    <li class="reveal"><h3>Review & improve</h3><p>Weekly checks, monthly figures in your app, and a straight answer to “is this working?”</p></li>
  </ol>
</div></section>

<section class="band"><div class="wrap split">
  <div class="reveal"><p class="kicker">Included with management</p><h2>Your results, in your own app</h2>
    <p class="lead">No more waiting for a PDF. Your business gets its own app in your colours, on your phone and laptop.</p>
    {ticks(["Leads, calls, spend and cost per lead, month by month", "Chat with me, with a notification for every reply", "An <b>Urgent help</b> button when the website or ads need fixing fast", "Private to your business: you only ever see your own data"])}
    <div class="btns"><a class="btn dark" href="portal.html">See the app</a></div></div>
  <div class="shots two reveal" style="margin-top:0">
    <figure class="shot"><div class="frame"><img src="assets/img/portal-chat.webp" alt="Chat between the business and Dziugas in the app" loading="lazy" width="390" height="780"></div><figcaption>Chat<small>Notifications both ways</small></figcaption></figure>
    <figure class="shot"><div class="frame"><img src="assets/img/portal-urgent.webp" alt="Urgent help screen with topics and reply hours" loading="lazy" width="390" height="780"></div><figcaption>Urgent help<small>One tap, straight to my phone</small></figcaption></figure>
  </div>
</div></section>

<section class="band soft"><div class="wrap">
  <p class="kicker">Recent work</p>
  <div class="case reveal">
    <div class="case-l"><span class="tag">Case study</span><h3>Specialist orthodontic clinic</h3>
      <p>An existing Google Ads account that was spending, but not clearly bringing in new patients.</p>
      <a class="btn dark" href="work.html">Read the case study</a></div>
    <div class="case-r"><h4>What I did</h4><ul>
      <li>Audited and rebuilt the account from scratch</li>
      <li>Four focused ad groups: general orthodontics, braces, aligners and high-intent searches</li>
      <li>New keyword and negative-keyword lists, all ad copy rewritten</li>
      <li>Conversion tracking set up, plus website edits</li></ul>
      <h4>Result</h4><p>A clean, high-scoring account where every enquiry from the ads is counted, and the first conversions came in through the new campaigns.</p></div>
  </div>
</div></section>

{REVIEWS_BLOCK}

<section class="band"><div class="wrap"><div class="center"><p class="kicker">Questions</p><h2>Good to know</h2></div>{faq_html()}</div></section>
{cta()}
'''
page("index.html", "Dziugas | Google Ads & websites for clinics in Dublin", "Dublin-based Google Ads, websites and social media ads for dental clinics, orthodontists and local businesses — with your results in your own app.", home, extra_head=faq_ld())

# ------------------------------------------------------------------ SERVICES
def svc(id_, icn, title, forwho, intro, items):
    return f'''<article class="svc reveal" id="{id_}"><div><span class="ic">{ic(icn)}</span><h2>{title}</h2><p class="for">{forwho}</p></div>
  <div><p class="lead" style="margin-bottom:18px">{intro}</p>{ticks(items)}</div></article>'''
services = f'''
<section class="page-head"><div class="wrap"><p class="kicker">Services</p><h1>Marketing and tech, handled properly</h1>
  <p class="lead">Choose one service or hand me the whole lot. Every job starts with a free call and a clear, written quote.</p></div></section>
<section class="band"><div class="wrap">
{svc("google-ads", "search", "Google Ads", "For businesses that want more calls and bookings from people already searching.", "Campaigns structured around your real services, so your budget goes on the patients and customers you want, not on random clicks.", [
  "Full audit of your current account (or a new one set up in your name)",
  "Campaigns and ad groups by treatment or service",
  "Keyword research and long negative-keyword lists",
  "Ad copy written for your offers, like free consultations",
  "Tracking for calls, forms and online bookings",
  "Weekly checks, including blocking Google’s auto-applied changes",
  "Monthly figures and updates in your client app"])}
{svc("websites", "web", "Websites", "For new businesses, tired websites and campaigns that need a landing page.", "Clean, fast websites built from scratch, or careful edits to the site you already have (WordPress and Elementor included).", [
  "Mobile-first design that loads fast",
  "Clear booking and call buttons on every page",
  "Landing pages that match your ads",
  "Price lists, team pages and service pages kept up to date",
  "Basic SEO: titles, descriptions and Google-friendly structure",
  "Ongoing website management if you want it"])}
{svc("social", "social", "Instagram & Facebook ads", "For clinics and businesses with work worth showing off.", "Ads that show real results and real offers to people nearby, with one clear way to book.", [
  "Campaign setup and audience targeting by area",
  "Ad images and short copy that fit your brand",
  "Offer and seasonal campaigns",
  "Results reported next to your Google Ads in the same app"])}
{svc("design", "design", "Design & print", "For anything your patients or customers will hold or see on the wall.", "Simple, professional design that matches your brand.", [
  "Posters for services and offers",
  "Treatment plan and price list layouts",
  "Leaflets and handouts",
  "Social media graphics"])}
{svc("tech", "tools", "Booking & tech help", "For the jobs that sit on the to-do list for months.", "Hands-on help with the systems behind your marketing.", [
  "Booking systems like Dentally: setup, booking links and website buttons",
  "Spreadsheets to track enquiries and where patients come from",
  "Google Business Profile and small website fixes",
  "Quick help when something breaks, through the Urgent help button"])}
{svc("portal", "phone", "Your own results app", "Included with ongoing management.", "Your figures, updates and a direct line to me, in an app with your business’s colours.", [
  "Monthly leads, calls, spend and cost per lead",
  "Updates on what I changed and why",
  "Chat with notifications both ways",
  "Urgent help button with my working hours shown"])}
<p class="center" style="margin-top:24px"><a class="btn dark" href="portal.html">See the app in detail</a></p>
</div></section>
{cta("Not sure what you need?", "Tell me about your business on a free call. I’ll tell you honestly what I’d do first, even if it’s small.")}
'''
page("services.html", "Services | Google Ads, websites & social ads — Dziugas", "Google Ads management, websites, Instagram and Facebook ads, design and booking-system help for clinics and local businesses in Dublin and Meath.", services, "services.html")

# ------------------------------------------------------------------ PORTAL
portal = f'''
<section class="page-head"><div class="wrap"><p class="kicker">Client portal</p><h1>Know exactly what your marketing is doing, any time</h1>
  <p class="lead">Every client on ongoing management gets their own app. It installs on your phone like a normal app, and works on your laptop too.</p></div></section>
<section class="band"><div class="wrap">
  <div class="shots">
    <figure class="shot reveal"><div class="frame"><img src="assets/img/portal-dashboard.webp" alt="Dashboard with monthly leads, cost per lead and a chart" width="390" height="780"></div><figcaption>Dashboard<small>Month by month, with a chart</small></figcaption></figure>
    <figure class="shot reveal"><div class="frame"><img src="assets/img/portal-chat.webp" alt="Chat screen" loading="lazy" width="390" height="780"></div><figcaption>Chat<small>Replies arrive as notifications</small></figcaption></figure>
    <figure class="shot reveal"><div class="frame"><img src="assets/img/portal-urgent.webp" alt="Urgent help screen" loading="lazy" width="390" height="780"></div><figcaption>Urgent help<small>Straight to my phone</small></figcaption></figure>
  </div>
  <p class="note center">Screens from the app with example data.</p>
</div></section>
<section class="band soft"><div class="wrap split">
  <div class="reveal"><h2>What’s inside</h2><p class="lead">Simple on purpose: the numbers that matter, and a quick way to reach me.</p></div>
  <div class="reveal">{ticks([
    "<b>Results dashboard:</b> leads, calls, clicks, ad spend and cost per lead, compared with last month",
    "<b>Updates:</b> short notes on what I changed and why, with a notification when there’s a new one",
    "<b>Chat:</b> message me any time; you get a notification when I reply",
    "<b>Urgent help:</b> pick what’s wrong (website down, ads stopped, calls not coming through), add a note, and I get an alert with your number",
    "<b>Your colours:</b> branded for your clinic or business",
    "<b>Private:</b> each business signs in with its own email and code, and can only ever see its own data"])}</div>
</div></section>
<section class="band"><div class="wrap center"><h2>Good to know</h2>
{faq_html([
  ("Does it cost extra?", "No. The app is included for clients on ongoing management."),
  ("Do I need to download anything from the App Store?", "No. You open a link, tap “Add to Home Screen”, and it works like an app, including notifications on iPhone and Android."),
  ("Who can see my data?", "Only you, the people from your business you choose, and me. Each business is kept separate in the database itself, not just hidden on screen."),
  ("Is the urgent button 24/7?", "It shows my working hours right next to the button. Outside those hours I pick requests up first thing, and you can always call."),
])}</div></section>
{cta("Want this for your business?", "Book a free call and I’ll show you the app live on your phone.")}
'''
page("portal.html", "Client portal | Your marketing results in one app — Dziugas", "Every client gets their own app: monthly leads, cost per lead and spend, updates, chat with notifications and an urgent help button.", portal, "portal.html")

# ------------------------------------------------------------------ WORK
work = f'''
<section class="page-head"><div class="wrap"><p class="kicker">Work</p><h1>Real projects, explained plainly</h1>
  <p class="lead">Client names stay private unless they’re happy to be named.</p></div></section>
<section class="band"><div class="wrap">
  <div class="case reveal" id="orthodontic">
    <div class="case-l"><span class="tag">Google Ads · Website</span><h3>Specialist orthodontic clinic</h3>
      <p><b>The situation:</b> a running Google Ads campaign with spend going out each month, but a loose structure, generic ads and no reliable way to see which clicks turned into enquiries.</p></div>
    <div class="case-r">
      <h4>What I did</h4><ul>
        <li>Audited the whole account and rebuilt it from scratch</li>
        <li>Split it into four focused ad groups: general orthodontics, braces, clear aligners and high-intent searches</li>
        <li>Built detailed keyword lists and long negative-keyword lists to stop wasted clicks</li>
        <li>Rewrote all the ad copy around the clinic’s real offers, including free consultations</li>
        <li>Set up conversion tracking so every enquiry from the ads is counted</li>
        <li>Made website edits: price list updates and team page changes</li>
        <li>Switched off Google’s auto-applied recommendations and reviewed changes by hand</li></ul>
      <h4>Result</h4><p>The account reached a high Google optimisation score and recorded its first tracked conversions through the new campaigns. The clinic can now see what the ads are actually doing.</p></div>
  </div>
</div></section>
<section class="band soft"><div class="wrap">
  <p class="kicker">Built in-house</p><h2>Apps and tools</h2>
  <div class="cards">
    <a class="card feature reveal" href="portal.html"><span class="ic">{ic('phone')}</span><h3>Client results app</h3><p>A multi-client app with dashboards, chat, phone notifications and an urgent help button, with each business’s data kept separate.</p><span class="more">See it →</span></a>
    <div class="card reveal"><span class="ic">{ic('phone')}</span><h3>Personal collection app</h3><p>A custom phone app with barcode and photo scanning, cloud sync between two phones, push notifications and offline use.</p></div>
    <div class="card reveal"><span class="ic">{ic('web')}</span><h3>Websites from scratch</h3><p>Hand-built, fast websites, including this one: no page builders, no bloat.</p></div>
  </div>
</div></section>
{REVIEWS_BLOCK}
{cta("Could your account use a second look?", "Book a free call. I’ll check your ads and website beforehand and tell you what I’d fix first.")}
'''
page("work.html", "Work | Case studies — Dziugas", "Case study: rebuilding the Google Ads account of a specialist orthodontic clinic, plus apps and websites built in-house.", work, "work.html")

# ------------------------------------------------------------------ ABOUT
about = f'''
<section class="page-head"><div class="wrap"><p class="kicker">About</p><h1>Hi, I’m Dziugas</h1>
  <p class="lead">A Dublin-based freelancer who runs the marketing and tech side for clinics and local businesses, so they can get on with their work.</p></div></section>
<section class="band"><div class="wrap about-grid solo">
  <!-- Photo later: put <div class="portrait"><img src="assets/img/dziugas.jpg" alt="Dziugas Lukasevicius"></div> here and remove "solo" above -->
  <div class="reveal">
    <h2>Why I do this</h2>
    <p class="lead">Lots of good clinics and businesses pay for ads that nobody really looks after. I like fixing that: tidy accounts, honest numbers and quick replies.</p>
    <p>I’m studying Management Science and Information Systems at Trinity College Dublin, which is a mix of business, data and IT, and I put it to work every day on clients’ accounts. I build websites and apps myself, in HTML, Python and Java, so when something needs building or fixing I don’t have to pass it on to someone else.</p>
    <p>Before marketing, I spent years in Dublin hospitality. That taught me what good service feels like from the customer’s side, and that’s how I try to treat clients: clear, friendly and reachable.</p>
    <div class="facts">
      <div><b>Google Ads</b><span>Search campaigns, tracking, weekly optimisation</span></div>
      <div><b>Web & apps</b><span>Built from scratch: HTML, JavaScript, Python</span></div>
      <div><b>Trinity College Dublin</b><span>Management Science & Information Systems</span></div>
      <div><b>Dublin & Meath</b><span>Happy to meet in person</span></div>
    </div>
    <div class="btns"><a class="btn dark" href="contact.html#call">{ic('cal')} Book a free call</a><a class="btn line" style="color:var(--green)" href="{LINKEDIN}" target="_blank" rel="noopener">{ic('in')} LinkedIn</a></div>
  </div>
</div></section>
<section class="band soft"><div class="wrap"><div class="center"><p class="kicker">How I work</p><h2>What you can expect</h2></div>
  <div class="cards">
    <div class="card reveal"><h3>One person</h3><p>You deal with me directly, from the first call to every monthly update. No account managers passing messages along.</p></div>
    <div class="card reveal"><h3>Plain English</h3><p>No jargon in reports. Every month: what happened, what I changed, and what I’d do next.</p></div>
    <div class="card reveal"><h3>Your accounts, your data</h3><p>Your ad budget goes straight to Google or Meta, and you can see every figure in your own app.</p></div>
  </div></div></section>
{cta()}
'''
page("about.html", "About | Dziugas Lukasevicius — Dublin digital marketer", "About Dziugas Lukasevicius, a Dublin-based freelancer running Google Ads, websites and tech for clinics and local businesses.", about, "about.html")

# ------------------------------------------------------------------ CONTACT
consent = '<label class="consent full"><input type="checkbox" name="consent" required><span>I agree that Dziugas can use these details to reply to me, as explained in the <a href="privacy.html">privacy notice</a>.</span></label>'
contact = f'''
<section class="page-head"><div class="wrap"><p class="kicker">Contact</p><h1>Let’s talk about your business</h1>
  <p class="lead">Send a message or book a free 20-minute call. I usually reply the same working day.</p></div></section>
<section class="band"><div class="wrap contact-grid">
  <div>
    <div class="tabs" role="tablist" aria-label="How to get in touch">
      <button role="tab" id="tab-call" aria-controls="panel-call" aria-selected="true" data-tab="call">Book a free call</button>
      <button role="tab" id="tab-msg" aria-controls="panel-msg" aria-selected="false" data-tab="msg">Send a message</button>
    </div>
    <form class="form" id="panel-call" role="tabpanel" aria-labelledby="tab-call" data-form="call" data-to="{EMAIL}" novalidate>
      <input type="hidden" name="_subject" value="New call booking from dziugas.ie">
      <input type="hidden" name="type" value="Call booking">
      <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="field"><label for="c-name">Your name</label><input id="c-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="c-biz">Business or clinic</label><input id="c-biz" name="business" autocomplete="organization" required></div>
      <div class="field"><label for="c-phone">Phone number <small>(I’ll call you)</small></label><input id="c-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
      <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field full"><label>Best days <small>(pick any)</small></label><div class="chips">
        {"".join(f'<label><input type="checkbox" name="days" value="{d}" id="c-day-{d.lower()}"><span>{d}</span></label>' for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"])}</div></div>
      <div class="field full"><label>Best time</label><div class="chips">
        {"".join(f'<label><input type="radio" name="time" value="{t}" id="c-time-{t.lower()}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, t in enumerate(["Morning", "Lunchtime", "Afternoon", "Evening"]))}</div></div>
      <div class="field full"><label for="c-about">What would you like to talk about? <small>(optional)</small></label><textarea id="c-about" name="message" rows="3" placeholder="e.g. We run Google Ads but don’t know if they work"></textarea></div>
      {consent.replace('name="consent"', 'name="consent" id="c-consent"')}
      <div class="full"><button class="btn dark" type="submit">{ic('cal')} Request my call</button></div>
      <div class="form-msg" role="status" aria-live="polite"></div>
    </form>
    <form class="form" id="panel-msg" role="tabpanel" aria-labelledby="tab-msg" data-form="msg" data-to="{EMAIL}" hidden novalidate>
      <input type="hidden" name="_subject" value="New message from dziugas.ie">
      <input type="hidden" name="type" value="Message">
      <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="field"><label for="m-name">Your name</label><input id="m-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="m-email">Email</label><input id="m-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="m-biz">Business or clinic <small>(optional)</small></label><input id="m-biz" name="business" autocomplete="organization"></div>
      <div class="field"><label for="m-web">Website <small>(optional)</small></label><input id="m-web" name="website" inputmode="url" autocapitalize="off" placeholder="yourclinic.ie"></div>
      <div class="field full"><label for="m-help">I’m interested in</label><select id="m-help" name="interest">
        {"".join(f"<option>{o}</option>" for o in ["Google Ads", "A new website or website changes", "Instagram & Facebook ads", "Design & print", "Booking system / tech help", "Not sure yet"])}</select></div>
      <div class="field full"><label for="m-msg">Message</label><textarea id="m-msg" name="message" required></textarea></div>
      {consent.replace('name="consent"', 'name="consent" id="m-consent"')}
      <div class="full"><button class="btn dark" type="submit">{ic('mail')} Send message</button></div>
      <div class="form-msg" role="status" aria-live="polite"></div>
    </form>
  </div>
  <aside class="side">
    <div><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <div><h3>LinkedIn</h3><p><a href="{LINKEDIN}" target="_blank" rel="noopener">Dziugas Lukasevicius</a></p></div>
    <div><h3>Where</h3><p>Based in Dublin. Working with clinics and businesses across Dublin and Meath, in person or online.</p></div>
    <div><h3>What happens next</h3><p>I’ll get back to you to confirm a time. Before the call I look at your website and ads, so the 20 minutes are useful.</p></div>
  </aside>
</div></section>
<section class="band soft"><div class="wrap"><div class="center"><h2>Before you get in touch</h2></div>{faq_html()}</div></section>
'''
page("contact.html", "Contact | Book a free call — Dziugas", "Book a free 20-minute call or send a message about Google Ads, websites or social ads for your clinic or business in Dublin and Meath.", contact, "contact.html", extra_head=faq_ld())

# ------------------------------------------------------------------ PRIVACY
privacy = f'''
<section class="page-head"><div class="wrap"><p class="kicker">Privacy</p><h1>Privacy notice</h1><p class="lead">Short and plain: what happens to the details you send through this website.</p></div></section>
<section class="band"><div class="wrap prose">
<p><b>Who I am.</b> This website is run by {NAME}, a sole trader based in Dublin, Ireland. I am the data controller for the personal data described here. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>What I collect</h2>
<ul><li>What you type into the contact or call-booking forms: your name, email, phone number, business name, website and message.</li>
<li>Basic technical logs kept by the website host (GitHub Pages), such as IP address, for security.</li></ul>
<p>This website uses <b>no tracking cookies and no analytics</b>. Fonts are stored on this website, so loading a page doesn’t send your details to Google.</p>
<h2>Why I use it</h2>
<p>Only to reply to you, arrange the call you asked for, and prepare a quote. The legal basis is taking steps at your request before a possible contract, and my legitimate interest in answering enquiries. I never sell your details or add you to a mailing list.</p>
<h2>Who else handles it</h2>
<ul><li><b>FormSubmit</b> (formsubmit.co) passes your form to my email inbox.</li>
<li><b>Google</b> (Gmail) stores the email I receive.</li>
<li><b>GitHub</b> hosts this website.</li></ul>
<p>Some of these companies may process data outside the EU under the European Commission’s standard contractual clauses or the EU–US Data Privacy Framework.</p>
<h2>How long I keep it</h2>
<p>If we don’t end up working together, I delete your enquiry within 12 months. If we do, I keep business records for as long as Irish tax law requires.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete your data, or object to how I use it, by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to the Data Protection Commission at <a href="https://www.dataprotection.ie" target="_blank" rel="noopener">dataprotection.ie</a>.</p>
<p class="note">Last updated {datetime.date.today().strftime("%d %B %Y").lstrip("0")}.</p>
</div></section>
'''
page("privacy.html", "Privacy notice — Dziugas", "How dziugas.ie handles the details you send through its contact and booking forms.", privacy)

# ------------------------------------------------------------------ 404
nf = '''<section class="page-head"><div class="wrap"><p class="kicker">404</p><h1>That page doesn’t exist</h1><p class="lead">It may have moved. Try one of these instead.</p>
<div class="btns"><a class="btn coral" href="index.html">Home</a><a class="btn line" href="services.html">Services</a><a class="btn line" href="contact.html">Contact</a></div></div></section>'''
page("404.html", "Page not found — Dziugas", "This page doesn’t exist.", nf)

# ------------------------------------------------------------------ SEO files
pages = ["", "services.html", "portal.html", "work.html", "about.html", "contact.html", "privacy.html"]
today = datetime.date.today().isoformat()
with open("sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{today}</lastmod></url>\n" for p in pages) + "</urlset>\n")
with open("robots.txt", "w") as f: f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
with open("CNAME", "w") as f: f.write("dziugas.ie\n")
print("built", len(pages) + 1, "pages")
