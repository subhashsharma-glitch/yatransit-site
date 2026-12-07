"""Generates the News & Insights pages, RSS feed, survey and thank-you pages.
Run from anywhere:  python3 _dev/build_news.py   (edit _dev/news_content.py to add articles)"""
import os, sys, html, json, re
from email.utils import format_datetime
from datetime import datetime, timezone, timedelta
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_dev"))
from news_content import ARTICLES

SITE = "https://yatransit.co.uk"
PUB_DATE = "2026-10-02"; PUB_HUMAN = "2 October 2026"
PUB_RFC = format_datetime(datetime(2026, 10, 2, 9, 0, tzinfo=timezone(timedelta(hours=1))))
FORM_ACTION = "https://formsubmit.co/7b9ac021329bbe6ac2b7830b0eee257e"  # FormSubmit alias for hello@yatransit.co.uk, activated 2 Oct 2026

X_LINK = ('<a class="x-link" href="https://x.com/yatransit" target="_blank" rel="noopener"><span class="x-badge">'
 '<svg class="x-logo" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>'
 '</span><span>Follow us on X: <strong>@yatransit</strong></span><span class="visually-hidden"> (opens in a new tab)</span></a>')

def esc(s): return html.escape(s, quote=True)

def head(p, title, desc, canonical, og_type="website", extra=""):
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="theme-color" content="#0B1628">
  <link rel="canonical" href="{canonical}">

  <!-- Open Graph / social sharing -->
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="YA Transit">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}/assets/og-image.jpg">
  <meta property="og:locale" content="en_GB">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@yatransit">

  <link rel="alternate" type="application/rss+xml" title="YA Transit News &amp; Insights" href="{SITE}/news/feed.xml">
  <link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{p}favicon.ico" sizes="32x32">
  <link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
  <link rel="preload" href="{p}assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{p}assets/fonts/space-grotesk-latin-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{p}css/styles.css">
  <script src="{p}js/main.js" defer></script>{extra}
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
'''

def header(p, current=None):
    items = [("About", f"{p}index.html#about"), ("How it works", f"{p}index.html#how-it-works"),
             ("Routes", f"{p}index.html#routes"), ("FAQ", f"{p}index.html#faq"),
             ("News", f"{p}news/"), ("Tracker", f"{p}tracker.html")]
    lis = "\n".join(f'          <li><a href="{h}"{" aria-current=\"page\"" if t==current else ""}>{t}</a></li>' for t,h in items)
    return f'''
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{p}index.html" aria-label="YA Transit – home">
        <img src="{p}assets/logo-mark.svg" alt="YA Transit logo" width="40" height="40">
        <span class="brand-name">YA<span>Transit</span></span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
        <span class="nav-toggle-bar" aria-hidden="true"></span>
        <span class="visually-hidden">Menu</span>
      </button>
      <nav class="site-nav" id="site-nav" aria-label="Main">
        <ul>
{lis}
        </ul>
      </nav>
    </div>
  </header>
'''

def footer(p, current=None):
    items = [("About", f"{p}index.html#about"), ("Routes", f"{p}index.html#routes"), ("FAQ", f"{p}index.html#faq"),
             ("News", f"{p}news/"), ("Tracker", f"{p}tracker.html"), ("Route survey", f"{p}survey.html"),
             ("Privacy notice", f"{p}privacy.html")]
    lis = "\n".join(f'          <li><a href="{h}"{" aria-current=\"page\"" if t==current else ""}>{t}</a></li>' for t,h in items)
    return f'''
  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="footer-brand">
        <img src="{p}assets/logo-light.svg" alt="YA Transit" width="180" height="38">
        <p>Driverless, electric journeys between York, Leeds and Manchester. Coming soon.</p>
      </div>
      <nav class="footer-nav" aria-label="Footer">
        <ul>
{lis}
        </ul>
      </nav>
      <div class="footer-contact">
        <h2 class="footer-heading">Contact</h2>
        <p><a href="mailto:hello@yatransit.co.uk">hello@yatransit.co.uk</a></p>
        <p class="footer-social">{X_LINK}</p>
      </div>
    </div>
    <div class="container footer-legal">
      <p>&copy; <span data-year>2026</span> Yorkshire Autonomous Transit Ltd. Registered in England &amp; Wales, company number 17446470. Registered office: Skipwith Road, York, YO19 6JA.</p>
      <p>Tesla and Cybercab are trademarks of their respective owners. Yorkshire Autonomous Transit Ltd is not affiliated with Tesla.</p>
    </div>
  </footer>
</body>
</html>
'''

def hidden(name, value): return f'<input type="hidden" name="{esc(name)}" value="{esc(value)}">'

def honeypot(uid):
    return (f'<div class="hp-field" aria-hidden="true"><label for="{uid}-hp">Leave this field empty</label>'
            f'<input type="text" id="{uid}-hp" name="_honey" tabindex="-1" autocomplete="off"></div>')

def briefing_form(p, page_path, uid="briefing"):
    """Monthly briefing sign-up block (FormSubmit). page_path is the path of the page it sits on."""
    return f'''
    <section class="section briefing" id="briefing" aria-labelledby="{uid}-title">
      <div class="container briefing-inner">
        <div class="briefing-copy">
          <p class="kicker kicker-light">Monthly briefing</p>
          <h2 id="{uid}-title">Get the monthly YA Transit briefing</h2>
          <p>One short email a month on our progress and the latest on self-driving rules and services in the UK.</p>
          <p class="briefing-survey">Travel between York, Leeds or Manchester? <a href="{p}survey.html">Take our route survey</a>.</p>
        </div>
        <form class="yat-form briefing-form" action="{FORM_ACTION}" method="POST" data-yat-form>
          {hidden("_subject", "YA Transit: new monthly briefing sign-up")}
          {hidden("_next", SITE + "/thanks.html?form=briefing")}
          {hidden("_captcha", "false")}
          {hidden("_template", "table")}
          {hidden("Form", "Monthly briefing sign-up")}
          {hidden("Page", page_path)}
          {honeypot(uid)}
          <div class="form-row">
            <div class="field">
              <label for="{uid}-name">First name <span class="optional">(optional)</span></label>
              <input id="{uid}-name" name="First name" type="text" autocomplete="given-name" maxlength="80">
            </div>
            <div class="field">
              <label for="{uid}-email">Email address</label>
              <input id="{uid}-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="200">
            </div>
          </div>
          <div class="field">
            <label class="check">
              <input type="checkbox" name="Consent to monthly briefing" value="Yes: ticked the box agreeing to receive the monthly YA Transit briefing by email" required>
              <span>Yes, please email me the monthly YA Transit briefing. I understand I can unsubscribe at any time by emailing <a href="mailto:hello@yatransit.co.uk">hello@yatransit.co.uk</a>. See our <a href="{p}privacy.html#briefing-data">privacy notice</a>.</span>
            </label>
          </div>
          <button class="btn btn-primary" type="submit">Sign up</button>
          <p class="form-note">Your details reach us through FormSubmit, the service that processes our forms. We won’t sell them or share them for anyone else’s marketing.</p>
        </form>
      </div>
    </section>
'''

def date_line(): return f'<time datetime="{PUB_DATE}">{PUB_HUMAN}</time>'

def news_card(art, p_to_news):
    return f'''        <article class="news-card">
          <p class="news-meta">{date_line()} &middot; YA Transit</p>
          <h3 class="news-title"><a href="{p_to_news}{art["slug"]}.html">{art["title"]}</a></h3>
          <p class="news-excerpt">{art["description"]}</p>
          <a class="news-more" href="{p_to_news}{art["slug"]}.html" aria-hidden="true" tabindex="-1">Read article <span aria-hidden="true">&rarr;</span></a>
        </article>'''

def news_cards(p_to_news, arts=None):
    return "\n".join(news_card(a, p_to_news) for a in (arts or ARTICLES))

def write(rel, text):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    if rel.endswith(".html"):
        from ext_links import ext_links
        text = ext_links(text)[0]
    open(path, "w", encoding="utf-8").write(text)

def build():
    # ---- news index
    p = "../"
    page = head(p, "News & Insights | YA Transit", "Plain-English news and explainers on self-driving vehicles in the UK, and what they mean for York, Leeds and Manchester.", f"{SITE}/news/")
    page += header(p, "News")
    page += f'''
  <main id="main">
    <section class="page-hero" aria-labelledby="page-title">
      <div class="container">
        <p class="kicker kicker-light">News &amp; Insights</p>
        <h1 id="page-title">News &amp; Insights</h1>
        <p class="page-intro">Plain-English explainers on self-driving vehicles in the UK, the rules that govern them and what they could mean for journeys between York, Leeds and Manchester.</p>
      </div>
    </section>

    <section class="section section-light news-section" aria-label="Articles">
      <div class="container">
        <div class="news-grid">
{news_cards("")}
        </div>
        <p class="feed-link"><a href="feed.xml">Subscribe via RSS</a></p>
      </div>
    </section>
{briefing_form(p, "/news/")}
  </main>
'''
    page += footer(p, "News")
    write("news/index.html", page)

    # ---- articles
    for i, art in enumerate(ARTICLES):
        url = f"{SITE}/news/{art['slug']}.html"
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": html.unescape(art["title"]),
              "description": art["description"], "datePublished": PUB_DATE, "dateModified": PUB_DATE,
              "author": {"@type": "Organization", "name": "YA Transit", "url": SITE},
              "publisher": {"@type": "Organization", "name": "YA Transit", "url": SITE,
                            "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/apple-touch-icon.png"}},
              "mainEntityOfPage": url, "image": f"{SITE}/assets/og-image.jpg", "inLanguage": "en-GB"}
        extra = f'\n  <meta property="article:published_time" content="{PUB_DATE}">\n  <script type="application/ld+json">\n{json.dumps(ld, ensure_ascii=False, indent=2)}\n  </script>'
        page = head(p, art.get("seo_title") or f'{html.unescape(art["title"])} | YA Transit', art["description"], url, "article", extra)
        page += header(p, "News")
        srcs = "\n".join(f'            <li><a href="{u}" rel="noopener">{esc(l)}</a></li>' for l, u in art["sources"])
        others = [a for a in ARTICLES if a is not art]
        page += f'''
  <main id="main">
    <article class="article" aria-labelledby="article-title">
      <header class="page-hero article-hero">
        <div class="container container-narrow">
          <p class="kicker kicker-light"><a href="./">News &amp; Insights</a></p>
          <h1 id="article-title">{art["title"]}</h1>
          <p class="article-meta">By YA Transit &middot; {date_line()}</p>
        </div>
      </header>
      <div class="container container-narrow prose article-body">
        <p class="standfirst">{art["standfirst"]}</p>
{art["body"]}
        <aside class="callout tracker-link" aria-label="Robotaxi tracker">
          <p><strong>Follow the latest:</strong> our <a href="{p}tracker.html">UK Robotaxi Tracker</a> lists which self-driving taxi services are testing or live in the UK and Europe, by city and operator, with sources. It is reviewed weekly.</p>
        </aside>
        <section class="sources" aria-labelledby="sources-title">
          <h2 id="sources-title">Sources</h2>
          <ol>
{srcs}
          </ol>
          <p class="sources-note">All sources checked on {PUB_HUMAN}. Things are moving quickly; if you spot something out of date, email <a href="mailto:hello@yatransit.co.uk">hello@yatransit.co.uk</a>.</p>
        </section>
      </div>
    </article>

    <section class="section section-light more-news" aria-labelledby="more-title">
      <div class="container">
        <h2 id="more-title" class="more-title">More from News &amp; Insights</h2>
        <div class="news-grid news-grid-2">
{news_cards("", others)}
        </div>
      </div>
    </section>
{briefing_form(p, f"/news/{art['slug']}.html")}
  </main>
'''
        page += footer(p, "News")
        write(f"news/{art['slug']}.html", page)

    # ---- RSS
    items = "\n".join(f'''    <item>
      <title>{esc(html.unescape(a["title"]))}</title>
      <link>{SITE}/news/{a["slug"]}.html</link>
      <guid isPermaLink="true">{SITE}/news/{a["slug"]}.html</guid>
      <pubDate>{PUB_RFC}</pubDate>
      <dc:creator>YA Transit</dc:creator>
      <description>{esc(a["description"])}</description>
    </item>''' for a in ARTICLES)
    write("news/feed.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <channel>
    <title>YA Transit News &amp; Insights</title>
    <link>{SITE}/news/</link>
    <atom:link href="{SITE}/news/feed.xml" rel="self" type="application/rss+xml"/>
    <description>Plain-English news and explainers on self-driving vehicles in the UK, from YA Transit (Yorkshire Autonomous Transit Ltd).</description>
    <language>en-gb</language>
    <lastBuildDate>{PUB_RFC}</lastBuildDate>
{items}
  </channel>
</rss>
''')
    build_survey(); build_thanks()

def radios(name, uid, options, required=False, kind="radio"):
    out = []
    for i, o in enumerate(options):
        req = " required" if (required and kind == "radio" and i == 0) else ""
        if kind == "checkbox":   # one field per option, so every ticked box arrives (no duplicate field names)
            out.append(f'<label class="choice"><input type="checkbox" name="{esc(name)}: {esc(o)}" value="Yes" data-group="{esc(name)}"><span>{esc(o)}</span></label>')
        else:
            out.append(f'<label class="choice"><input type="radio" name="{esc(name)}" value="{esc(o)}"{req}><span>{esc(o)}</span></label>')
    return "\n              ".join(out)

def build_survey():
    p = ""
    page = head(p, "Route survey | YA Transit", "Tell us which journeys between York, Leeds and Manchester matter to you. A short survey to help YA Transit plan its routes.", f"{SITE}/survey.html")
    page += header(p)
    uid = "survey"
    page += f'''
  <main id="main">
    <section class="page-hero" aria-labelledby="page-title">
      <div class="container container-narrow">
        <p class="kicker kicker-light">Route survey</p>
        <h1 id="page-title">Help us plan our routes</h1>
        <p class="page-intro">Tell us how you travel between York, Leeds and Manchester today. It only takes a few minutes, every question is optional apart from the first, and you don’t need to give us your email.</p>
      </div>
    </section>

    <section class="section section-light survey-section" aria-label="Survey">
      <div class="container container-narrow">
        <form class="yat-form survey-form" action="{FORM_ACTION}" method="POST" data-yat-form data-survey>
          {hidden("_subject", "YA Transit: new route survey response")}
          {hidden("_next", SITE + "/thanks.html?form=survey")}
          {hidden("_captcha", "false")}
          {hidden("_template", "table")}
          {hidden("Form", "Route survey")}
          {honeypot(uid)}

          <fieldset class="q">
            <legend>1. Which journeys do you make, or would you like to make? <span class="optional">(tick any that apply)</span></legend>
            <div class="choices">
              {radios("Journeys", uid, ["York ↔ Leeds", "Leeds ↔ Manchester", "York ↔ Manchester", "Other"], kind="checkbox")}
            </div>
            <div class="field field-other">
              <label for="{uid}-other">Other journey <span class="optional">(optional)</span></label>
              <input id="{uid}-other" name="Other journey" type="text" maxlength="200" placeholder="e.g. Harrogate to Leeds">
            </div>
            <p class="field-error" id="{uid}-journeys-error" hidden>Please tick at least one journey, or tell us about another one.</p>
          </fieldset>

          <fieldset class="q">
            <legend>2. How often do you make these journeys? <span class="optional">(optional)</span></legend>
            <div class="choices">
              {radios("How often", uid, ["Most weekdays", "1–2 times a week", "A few times a month", "About once a month", "Less often"])}
            </div>
          </fieldset>

          <fieldset class="q">
            <legend>3. What are these journeys for? <span class="optional">(tick any that apply)</span></legend>
            <div class="choices">
              {radios("Purpose", uid, ["Commuting", "Business travel", "Leisure or visiting people", "Getting to or from an airport"], kind="checkbox")}
            </div>
          </fieldset>

          <fieldset class="q">
            <legend>4. How do you usually travel on these routes now? <span class="optional">(tick any that apply)</span></legend>
            <div class="choices">
              {radios("Current mode", uid, ["Train", "Driving my own car", "Coach or bus", "Taxi or private hire", "Lift from someone else", "Other"], kind="checkbox")}
            </div>
          </fieldset>

          <fieldset class="q">
            <legend>5. Roughly how much does one single journey cost you now? <span class="optional">(optional)</span></legend>
            <div class="choices">
              {radios("Current cost per single journey", uid, ["Under £10", "£10–£20", "£20–£40", "£40–£80", "Over £80", "Not sure"])}
            </div>
          </fieldset>

          <fieldset class="q">
            <legend>6. For a door-to-door electric service on the same journey, what would you consider paying compared with what you pay now? <span class="optional">(optional)</span></legend>
            <div class="choices choices-1">
              {radios("Would consider paying", uid, ["Less than I pay now", "About the same as now", "Up to a quarter more than now", "More than a quarter more, if the service was right", "Not sure"])}
            </div>
            <p class="hint">This is only to help us understand demand. We haven’t set any prices.</p>
          </fieldset>

          <fieldset class="q">
            <legend>7. If an electric private-hire service with a human driver ran on these routes before driverless vehicles are approved, would you use it? <span class="optional">(optional)</span></legend>
            <div class="choices">
              {radios("Would use an EV private-hire service before driverless", uid, ["Yes, definitely", "Possibly", "Probably not", "Not sure"])}
            </div>
          </fieldset>

          <div class="field q">
            <label for="{uid}-comments">8. Anything else you’d like to tell us? <span class="optional">(optional)</span></label>
            <textarea id="{uid}-comments" name="Comments" rows="4" maxlength="2000" placeholder="Please don’t include personal details you don’t want to share."></textarea>
          </div>

          <fieldset class="q q-contact">
            <legend>9. Stay in touch <span class="optional">(optional)</span></legend>
            <p class="hint">You can send this survey without giving an email address. If you do give one, we’ll only use it for the options you tick below.</p>
            <div class="field">
              <label for="{uid}-email">Email address <span class="optional">(optional)</span></label>
              <input id="{uid}-email" name="email" type="email" autocomplete="email" inputmode="email" maxlength="200">
            </div>
            <label class="check">
              <input type="checkbox" name="Consent to monthly briefing" value="Yes: ticked the box agreeing to receive the monthly YA Transit briefing by email" data-needs-email>
              <span>Yes, please email me the monthly YA Transit briefing. I understand I can unsubscribe at any time by emailing <a href="mailto:hello@yatransit.co.uk">hello@yatransit.co.uk</a>.</span>
            </label>
            <label class="check">
              <input type="checkbox" name="Consent to follow-up" value="Yes: ticked the box agreeing that YA Transit may email follow-up questions about these answers" data-needs-email>
              <span>YA Transit may email me with follow-up questions about my answers.</span>
            </label>
            <p class="field-error" id="{uid}-email-error" hidden>Please enter your email address, or untick the boxes above.</p>
          </fieldset>

          <p class="form-note">By sending this survey you agree that we can use your answers to plan our routes, as explained in our <a href="privacy.html#survey-data">privacy notice</a>. Your answers are sent to us through FormSubmit, our form processor.</p>
          <button class="btn btn-primary" type="submit">Send my answers</button>
        </form>
      </div>
    </section>
  </main>
'''
    page += footer(p, "Route survey")
    write("survey.html", page)

def build_thanks():
    p = ""
    page = head(p, "Thank you | YA Transit", "Thank you for getting in touch with YA Transit.", f"{SITE}/thanks.html",
                extra='\n  <meta name="robots" content="noindex">')
    page += header(p)
    page += '''
  <main id="main">
    <section class="page-hero thanks-hero" aria-labelledby="page-title">
      <div class="container container-narrow">
        <p class="kicker kicker-light">Thank you</p>
        <h1 id="page-title" data-thanks-title>Thank you</h1>
        <p class="page-intro" data-thanks-text>We’ve received your details.</p>
        <div class="thanks-actions">
          <a class="btn btn-primary" href="news/">Read News &amp; Insights</a>
          <a class="btn btn-ghost" href="index.html">Back to the home page</a>
        </div>
      </div>
    </section>
  </main>
'''
    page += footer(p)
    write("thanks.html", page)

if __name__ == "__main__":
    build(); print("built")
