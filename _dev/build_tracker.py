"""Builds tracker.html (pre-rendered, no-JS fallback) from tracker/data.json.
Run: python3 _dev/build_tracker.py   — js/tracker.js re-renders the table from the same JSON in the browser."""
import os, sys, json
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_dev"))
from news_content import ARTICLES
from build_news import head, header, footer, hidden, honeypot, esc, write, SITE, FORM_ACTION

DATA = json.load(open(os.path.join(ROOT, "tracker", "data.json"), encoding="utf-8"))
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
MONTHS_LONG = ["January","February","March","April","May","June","July","August","September","October","November","December"]
def human(iso, long=False):
    d = date.fromisoformat(iso); return f"{d.day} {(MONTHS_LONG if long else MONTHS)[d.month-1]} {d.year}"
LV = DATA["lastVerified"]; LV_H = human(LV, True)
STATUS = {s["id"]: s for s in DATA["statuses"]}
DISCLOSURE = ("YA Transit is a pre-launch, would-be operator and is not affiliated with any company listed. "
              "This tracker reports public information neutrally.")

def ext(url, label):
    return f'<a href="{esc(url)}" rel="noopener">{esc(label)}</a>'

def status_badge(sid):
    return f'<span class="rt-status rt-s-{sid}"><span class="rt-dot" aria-hidden="true"></span>{esc(STATUS[sid]["label"])}</span>'

def row(o):  # keep in sync with renderRow() in js/tracker.js
    fleet = (f'<strong>{esc(o["fleet"])}</strong><span class="rt-sub">{esc(o["fleetNote"])}</span>' if o["fleet"]
             else f'<span class="rt-muted">{esc(o["fleetNote"])}</span>')
    srcs = "".join(f'<li>{ext(s["url"], s["label"])}</li>' for s in o["sources"])
    return f'''            <tr data-region="{esc(o["region"])}" data-status="{esc(o["status"])}">
              <th scope="row" data-label="Place"><span class="rt-place">{esc(o["place"])}</span><span class="rt-sub">{esc(o["country"])}</span></th>
              <td data-label="Operator"><span class="rt-op">{esc(o["operator"])}</span><span class="rt-sub">{esc(o["type"])}</span></td>
              <td data-label="Status">{status_badge(o["status"])}<span class="rt-sub">{esc(o["statusText"])}</span></td>
              <td data-label="Fleet (official)">{fleet}</td>
              <td data-label="Notes" class="rt-note">{esc(o["note"])}</td>
              <td data-label="Sources"><ul class="rt-sources">{srcs}</ul><span class="rt-verified">Last verified <time datetime="{o["lastVerified"]}">{human(o["lastVerified"])}</time></span></td>
            </tr>'''

def legend():
    stages = [s for s in DATA["statuses"] if s["id"] not in ("paused", "ended")]
    other = [s for s in DATA["statuses"] if s["id"] in ("paused", "ended")]
    li = lambda s: f'<li>{status_badge(s["id"])}<span class="rt-legend-desc">{esc(s["description"])}</span></li>'
    return (f'''        <div class="rt-legend" aria-labelledby="legend-title">
          <h3 id="legend-title" class="rt-legend-title">Status legend</h3>
          <ol class="rt-stages">{"".join(li(s) for s in stages)}</ol>
          <ul class="rt-stages rt-stages-other">{"".join(li(s) for s in other)}</ul>
        </div>''')

def changelog():
    out = []
    for e in DATA["changelog"]:
        items = "".join(f"<li>{esc(i)}</li>" for i in e["items"])
        out.append(f'''          <li class="rt-log-entry">
            <p class="rt-log-date"><time datetime="{e["date"]}">{human(e["date"], True)}</time></p>
            <h3>{esc(e["title"])}</h3>
            <ul>{items}</ul>
          </li>''')
    return "\n".join(out)

def tl(when_iso, when_text, title, body, src_html):
    t = f'<time datetime="{when_iso}">{when_text}</time>' if when_iso else when_text
    return f'''          <li class="rt-tl-item">
            <p class="rt-tl-date">{t}</p>
            <h3>{title}</h3>
            <p>{body}</p>
            <p class="rt-src">Source: {src_html} &middot; Last verified {human(LV)}</p>
          </li>'''

def choice(name, uid, i, val, required=False):
    return (f'<label class="choice" for="{uid}-{i}"><input type="radio" id="{uid}-{i}" name="{esc(name)}" value="{esc(val)}"'
            f'{" required" if required else ""}><span>{esc(val)}</span></label>')

def build():
    ops = DATA["operators"]; permits = DATA["permits"]
    uk = sum(1 for o in ops if o["region"] == "UK")
    rows = "\n".join(row(o) for o in ops)
    title = "UK Robotaxi Tracker: Driverless Taxis by City (2026)"
    # the "Updated" date comes from data.json lastVerified, so each weekly rebuild refreshes it
    desc = ("Self-driving taxi services testing or live in the UK and Europe, by city and operator, with UK rules. "
            "Every fact sourced. Updated " + human(LV) + ".")
    page = head("", title, desc, f"{SITE}/tracker.html",
                extra='\n  <script src="js/tracker.js" defer></script>')
    page += header("", "Tracker")
    perm_src = " and ".join(ext(s["url"], s["label"]) for s in permits["sources"])
    status_opts = "".join(f'<option value="{s["id"]}">{esc(s["label"])}</option>' for s in DATA["statuses"])
    page += f'''
  <main id="main">
    <section class="page-hero rt-hero" aria-labelledby="page-title">
      <div class="container">
        <p class="kicker kicker-light">Tracker</p>
        <h1 id="page-title">UK &amp; Europe Robotaxi Tracker</h1>
        <p class="page-intro">Where self-driving taxi and shuttle services stand in the UK and Europe: who is operating where, at what stage, and under which rules. Every entry links to its sources.</p>
        <p class="rt-hero-meta">Last verified <time datetime="{LV}">{LV_H}</time> &middot; Updated weekly &middot; <a href="#changes">What’s changed</a></p>
        <p class="rt-disclosure" role="note"><strong>Disclosure:</strong> {esc(DISCLOSURE)}</p>
      </div>
    </section>

    <nav class="rt-toc" aria-label="On this page">
      <div class="container">
        <ul>
          <li><a href="#operators">Operators by city</a></li>
          <li><a href="#uk-rules">UK rules</a></li>
          <li><a href="#europe">Europe</a></li>
          <li><a href="#north">York, Leeds &amp; Manchester</a></li>
          <li><a href="#changes">What’s changed</a></li>
          <li><a href="#methodology">Methodology</a></li>
          <li><a href="#report">Corrections &amp; sightings</a></li>
        </ul>
      </div>
    </nav>

    <!-- ============ OPERATOR x CITY TABLE ============ -->
    <section class="section section-white rt-section" id="operators" aria-labelledby="operators-title">
      <div class="container">
        <div class="section-head">
          <p class="kicker">Operators by city</p>
          <h2 id="operators-title">Who is testing or running services, and where</h2>
          <p>{len(ops)} entries: {uk} in the UK and {len(ops) - uk} elsewhere in Europe. Fleet sizes appear only where the operator, project or licensing authority has officially stated them.</p>
        </div>
{legend()}
        <div class="rt-filters" data-tracker-filters hidden>
          <div class="rt-filter">
            <label for="rt-region">Region</label>
            <select id="rt-region" data-filter="region">
              <option value="">UK and Europe</option>
              <option value="UK">UK only</option>
              <option value="Europe">Europe (outside the UK)</option>
            </select>
          </div>
          <div class="rt-filter">
            <label for="rt-status">Status</label>
            <select id="rt-status" data-filter="status">
              <option value="">All statuses</option>
              {status_opts}
            </select>
          </div>
          <p class="rt-count" data-tracker-count aria-live="polite"></p>
        </div>
        <div class="rt-table-wrap">
          <table class="rt-table" data-tracker-table data-src="tracker/data.json">
            <caption class="visually-hidden">Self-driving taxi and shuttle services in the UK and Europe, by place and operator. Last verified {LV_H}.</caption>
            <thead>
              <tr>
                <th scope="col">Place</th>
                <th scope="col">Operator</th>
                <th scope="col">Status</th>
                <th scope="col">Fleet (official)</th>
                <th scope="col">Notes</th>
                <th scope="col">Sources</th>
              </tr>
            </thead>
            <tbody data-tracker-rows>
{rows}
            </tbody>
          </table>
        </div>
        <p class="rt-table-foot">Status shows the most advanced stage we could confirm from the sources for each entry. The data is also available as <a href="tracker/data.json">JSON</a>.</p>
      </div>
    </section>

    <!-- ============ UK RULES ============ -->
    <section class="section section-light rt-section" id="uk-rules" aria-labelledby="uk-title">
      <div class="container">
        <div class="section-head">
          <p class="kicker">UK rules</p>
          <h2 id="uk-title">UK rules timeline</h2>
          <p>How the Automated Vehicles Act 2024 is coming into force across Great Britain.</p>
        </div>
        <div class="rt-uk-grid">
          <ol class="rt-timeline">
{tl("2024-05-20", "20 May 2024", "Automated Vehicles Act receives Royal Assent", "The Automated Vehicles Act 2024 became law, setting out a framework for self-driving vehicles, including a permitting scheme for automated passenger services (APS).", ext("https://www.gov.uk/government/news/self-driving-vehicles-set-to-be-on-roads-by-2026-as-automated-vehicles-act-becomes-law", "GOV.UK, 20 May 2024"))}
{tl("2026-05-15", "15 May 2026", "APS permit regulations in force (SI 2026/439)", "The Automated Vehicles (Permits for Automated Passenger Services) Regulations 2026 came into force. They extend to England and Wales and Scotland.", ext("https://www.legislation.gov.uk/uksi/2026/439/made", "legislation.gov.uk: SI 2026/439"))}
{tl("2026-05-22", "22 May 2026", "DVSA opens the APS permit application portal", "Operators can apply to the Driver and Vehicle Standards Agency (DVSA) for a permit to run a taxi-, private hire- or bus-like passenger service using self-driving vehicles without a safety driver.", ext("https://aps.data.dvsa.gov.uk/", "DVSA APS portal") + " and " + ext("https://www.gov.uk/government/news/passengers-one-step-closer-to-booking-taxi-and-bus-style-self-driving-vehicles", "GOV.UK, 22 May 2026"))}
{tl("2027-01-07", "7 January 2027", "Marketing restrictions in force (SI 2026/733)", "The Automated Vehicles (Marketing Restrictions) Regulations 2026 list restricted terms, including “self-driving”, “driverless”, “autonomous” and “drive itself”. Under section 78 of the Act, these may be used to promote or supply road vehicles only in connection with authorised automated vehicles. On 18 December 2026 DfT and DVSA published GOV.UK guidance setting out the eight restricted terms, the broader confusion offence and how to report suspected breaches to DVSA.", ext("https://www.legislation.gov.uk/uksi/2026/733/made", "legislation.gov.uk: SI 2026/733") + " and " + ext("https://www.gov.uk/government/publications/marketing-automated-and-self-driving-vehicles/marketing-automated-and-self-driving-vehicles", "GOV.UK guidance, 18 Dec 2026"))}
{tl("", "Expected late 2027", "Rest of the Act expected", "The government says the remaining provisions of the Automated Vehicles Act are due to come into force in late 2027.", ext("https://www.gov.uk/government/publications/self-driving-vehicle-pilot-scheme-information-for-applicants/self-driving-vehicle-pilot-scheme-information-for-applicants", "GOV.UK: pilot scheme information for applicants"))}
          </ol>
          <aside class="rt-counter" aria-labelledby="counter-title">
            <p class="rt-counter-value" aria-hidden="true">{permits["value"]}</p>
            <h3 id="counter-title" class="rt-counter-label">{esc(permits["label"])}: {permits["value"]}</h3>
            <p class="rt-counter-asof">As of <time datetime="{permits["asOf"]}">{human(permits["asOf"], True)}</time></p>
            <p>{esc(permits["note"])}</p>
            <p class="rt-src">Sources: {perm_src} &middot; Last verified {human(LV)}</p>
          </aside>
        </div>
      </div>
    </section>

    <!-- ============ EUROPE ============ -->
    <section class="section section-white rt-section" id="europe" aria-labelledby="europe-title">
      <div class="container">
        <div class="section-head">
          <p class="kicker">Europe</p>
          <h2 id="europe-title">European regulation at a glance</h2>
          <p>The main rules behind the European entries above.</p>
        </div>
        <div class="rt-eu-grid">
          <article class="rt-eu-card">
            <h3>Germany: Level 4 law and KBA testing approvals</h3>
            <p>Germany’s Autonomous Driving Act came into force on 28 July 2021. It allows autonomous (Level 4) vehicles to run in regular service on public roads within approved operating areas.</p>
            <p>The Federal Motor Transport Authority (KBA) publishes a list of the testing approvals it has granted. In July 2026 Momenta said it had received Germany-wide Level 4 testing approval from the KBA.</p>
            <p>The KBA list page (dated 13 November 2026 when checked on 28 December 2026) includes three Level 4 testing approvals for Momenta Europe GmbH: one granted on 8 July 2026 (valid until 31 July 2028) and two granted on 20 October 2026 (valid until 31 October 2028), all with no local restriction. It also lists Level 4 testing approvals for HOLON GmbH (19 May 2026, no local restriction) and Level 3 testing approvals for Autobrains AI Technologies GmbH (June, July and September 2026, limited to defined test areas). Since 18 November 2026 Uber and Momenta have carried selected passengers in Munich under Momenta’s approvals, free of charge and with a safety specialist on board.</p>
            <p>On 23 December 2026 Verne, Pony.ai and Uber announced plans for autonomous rides in Berlin. They said Verne holds a nationwide KBA Level 4 testing permit and has begun mapping, with non-commercial testing expected to start in early 2027 (see the Berlin entry in the table).</p>
            <p class="rt-src">Sources: {ext("https://www.bmv.de/SharedDocs/DE/Artikel/StV/gesetz-zum-autonomen-fahren.html", "Federal Ministry of Transport (German)")}, {ext("https://www.kba.de/DE/Themen/Typgenehmigung/Autonomes_automatisiertes_Fahren/Erprobungsgenehmigung/dl_liste_erprobungsgenehmigungen.html", "KBA list of testing approvals (German)")}, {ext("https://momenta.ai/en/article/596.html", "Momenta, 29 Jul 2026")}, {ext("https://www.uber.com/de/de/newsroom/uber-momenta-pilot/", "Uber newsroom, 18 Nov 2026 (German)")}, {ext("https://www.prnewswire.com/news-releases/verne-and-ponyai-enter-germany-with-plans-to-offer-autonomous-rides-in-berlin-with-uber-302974206.html", "Verne, Pony.ai and Uber, 23 Dec 2026")} &middot; Last verified {human(LV)}</p>
          </article>
          <article class="rt-eu-card">
            <h3>Switzerland: Ordinance on Automated Driving</h3>
            <p>Since 1 March 2025, three uses of automated driving have been allowed: a motorway pilot, driverless vehicles on approved routes supervised by an operator, and automated parking in designated car parks.</p>
            <p>PostBus’s AmiGo vehicles in eastern Switzerland are testing with safety drivers under a special permit from the Federal Roads Office (FEDRO). In the Furttal near Zurich, the iamo pilot, which FEDRO approved for automated driving in November 2025, has carried paying passengers since 28 September 2026 with a safety person in the driver’s seat. WeRide and Uber plan a robotaxi service in the Zurich region; on 16 October 2026 FEDRO told the Keystone-SDA news agency that it had not received an application from Uber.</p>
            <p>Separately, ASTRA has approved Tesla’s “Assisted Driving” system for use in Switzerland (reported 21 December 2026). This is supervised driver assistance, not automated driving: the system must be actively monitored by the driver.</p>
            <p class="rt-src">Sources: {ext("https://www.astra.admin.ch/de/verordnung-ueber-das-automatisierte-fahren", "FEDRO (German)")}, {ext("https://www.postauto.ch/en/about-us-and-news/innovation/automated-driving/amigo/amigo-news/2026/milestone-for-autonomous-mobility-in-switzerland", "PostBus, 12 Jun 2026")}, {ext("https://iamo.swiss/news/oeffentlicher-passagierbetrieb-furttal", "iamo, 24 Sep 2026 (German)")}, {ext("https://www.watson.ch/schweiz/auto/219309270-das-zuercher-robotaxi-von-uber-verzoegert-sich", "watson (Keystone-SDA), 16 Oct 2026 (German)")}, {ext("https://www.bluewin.ch/en/news/tesla-gets-the-green-light-for-driver-assistance-system-in-switzerland-li.3722199", "blue News (Keystone-SDA), 21 Dec 2026")} &middot; Last verified {human(LV)}</p>
          </article>
          <article class="rt-eu-card">
            <h3>EU: type approval for fully automated vehicles (Regulation 2022/1426)</h3>
            <p>Implementing Regulation (EU) 2022/1426 sets out how the automated driving systems of fully automated vehicles are approved, for uses such as hub-to-hub routes, defined areas and automated valet parking. For now it covers vehicles built in small series.</p>
            <p>A companion amendment to the EU type-approval framework caps small-series approvals of fully automated buses and heavy goods vehicles at 1,500 vehicles a year per type.</p>
            <p>Proposals, not law: on 4 November 2026 three European Parliament committees adopted a report on the Commission’s Automotive Omnibus that would make national authorisations for testing or deploying automated vehicles valid across the EU (mutual recognition) and add an “intermediate type-approval” for fully automated vehicles. Robotaxi passenger services would still need national and local transport permits. On 15 December 2026 Parliament adopted its negotiating mandate (363 votes to 196, with 92 abstentions) and referred the file back to committee for negotiations with EU governments.</p>
            <p>A note from Estonia, Austria, Latvia, the Netherlands, Portugal, Slovakia and Spain for the Transport Council on 30 November 2026 says the joint declaration on a cross-border testbed for automated vehicles, first signed by 18 member states in June 2026, now has 22 participating countries. It calls on the Commission to prioritise harmonised rules for autonomous passenger services.</p>
            <p>On 4 December 2026 the Commission published the results of its call for expressions of interest under ADACities (Autonomous Drive Ambition Cities), its initiative launched in June 2026 to move Level 4 autonomous passenger services from isolated trials towards larger-scale deployment. It received 39 expressions of interest from city-led partnerships. A related Horizon Europe funding call is open until 16 February 2027. ADACities does not grant permits; services still need national and local approvals.</p>
            <p class="rt-src">Sources: {ext("https://eur-lex.europa.eu/eli/reg_impl/2022/1426/oj/eng", "EUR-Lex: Regulation (EU) 2022/1426")}, {ext("https://assets.publishing.service.gov.uk/media/62e0f8ffe90e0766b251ab71/EM_on_EU_delegated_regulation_updating_road_vehicle_approval_framework.pdf", "DfT explanatory memorandum, Jul 2022 (PDF)")}, {ext("https://www.insideglobaltech.com/2026/11/10/european-parliament-committees-propose-eu-wide-rules-for-automated-driving-testing-and-deployment/", "Inside Global Tech (Covington), 10 Nov 2026")}, {ext("https://data.consilium.europa.eu/doc/document/ST-16395-2026-REV-1/en/pdf", "Council of the EU note 16395/1/26, 27 Nov 2026 (PDF)")}, {ext("https://digital-strategy.ec.europa.eu/en/library/european-cities-set-out-ambitions-autonomous-mobility-under-adacities", "European Commission, 4 Dec 2026")}, {ext("https://www.europarl.europa.eu/doceo/document/PV-10-2026-12-15-ITM-009-11_EN.html", "European Parliament minutes, 15 Dec 2026")} &middot; Last verified {human(LV)}</p>
          </article>
          <article class="rt-eu-card">
            <h3>Netherlands: draft law on testing automated vehicles</h3>
            <p>Proposal, not law: on 7 December 2026 the Dutch Ministry of Infrastructure and Water Management opened a public consultation, running until 24 January 2027, on a bill amending the Road Traffic Act 1994 to give manufacturers and other organisations more ways to test automated vehicles on public roads, for type approval or for learning purposes, with the driver inside or outside the vehicle. The RDW would assess applications and grant exemptions or advise the minister on permits.</p>
            <p class="rt-src">Sources: {ext("https://www.internetconsultatie.nl/ads_testen/b1", "Overheid.nl consultation: Wetsvoorstel testen ADS (Dutch)")} &middot; Last verified {human(LV)}</p>
          </article>
          <article class="rt-eu-card rt-eu-card-note">
            <h3>Netherlands &amp; EU: Tesla Assisted Driving (formerly FSD Supervised)</h3>
            <p class="rt-label-l2">Driver assistance (supervised, SAE Level 2), not self-driving</p>
            <p>On 10 April 2026 the RDW, the Dutch vehicle authority, granted type approval for Tesla’s FSD (Supervised) in the Netherlands. The RDW says: “A vehicle with FSD Supervised is not self-driving.” The driver remains responsible and must stay in control.</p>
            <p>On 15 December 2026 EU member states voted in favour in the Technical Committee on Motor Vehicles (TCMV) — 22 in favour, 1 abstention, none against — of extending approval for Tesla Assisted Driving (formerly FSD Supervised) across the EU. The RDW says that once the decision is formally adopted, translated and published in the Official Journal of the EU, it will amend the type approval to be valid throughout the EU; actual deployment via software update remains subject to national law in each member state, and the UK is not covered. It remains a driver assistance system, not self-driving.</p>
            <p>On 22 December 2026 Germany’s Federal Ministry of Transport (BMV) recognised the Dutch RDW type approval, so Tesla vehicles may use Tesla Assisted Driving (TAD) on German roads. The driver remains responsible, must monitor traffic and must be ready to take control at any time (SAE Level 2). Tesla still has to provide the software update.</p>
            <p class="rt-src">Sources: {ext("https://www.rdw.nl/en/news/2026/rdw-explanation-of-european-type-approval-tesla-with-provisional-validity-in-the-netherlands", "RDW, 10 Apr 2026")}, {ext("https://www.heise.de/en/news/Tesla-s-FSD-approved-in-the-Netherlands-only-in-the-Netherlands-11253269.html", "heise online (SAE Level 2)")}, {ext("https://www.electrive.com/2026/09/28/eu-vote-on-tesla-fsd-not-expected-before-december/", "electrive, 28 Sep 2026")}, {ext("https://circabc.europa.eu/sd/a/cd7afd62-f795-4439-b14f-f7271f3fbd57/Draft%20Agenda%20TCMV%2015.12.2026.pdf", "TCMV draft agenda, 15 Dec 2026 (PDF)")}, {ext("https://www.rdw.nl/en/news/2026/rdw-explanation-of-european-type-approval-for-tesla-assisted-driving", "RDW, 15 Dec 2026")}, {ext("https://agenceurope.eu/en/bulletin/article/14004/6/member-states-approve-possibility-of-eu-wide-authorisation-for-teslas-assisted-driving-system", "Agence Europe, 15 Dec 2026")}, {ext("https://www.tagesschau.de/wirtschaft/technologie/tesla-vorstufe-autonomes-fahren-assistenzsystem-100.html", "tagesschau, 23 Dec 2026 (German)")} &middot; Last verified {human(LV)}</p>
          </article>
        </div>
      </div>
    </section>

    <!-- ============ YORK / LEEDS / MANCHESTER ============ -->
    <section class="section section-dark rt-section" id="north" aria-labelledby="north-title">
      <div class="container container-narrow">
        <p class="kicker kicker-light">Closer to home</p>
        <h2 id="north-title">What’s next for York, Leeds and Manchester</h2>
        <p><strong>Manchester now has robotaxi testing.</strong> Since 14 October 2026 Uber, Pony.ai and Verne have been testing Pony.ai’s Gen-7 robotaxis in Manchester. The Guardian reported that the cars are mapping the city’s streets with a safety driver behind the wheel and no passengers. Transport for Greater Manchester said no applications had been made to operate driverless taxis in Greater Manchester. See the Manchester entry in the table.</p>
        <p><strong>We found no confirmed self-driving taxi or shuttle trials in York or Leeds</strong> as of {LV_H}.</p>
        <p>Under the UK’s automated passenger services (APS) scheme, a taxi- or private hire-like service needs the consent of each licensing authority (usually the local council) in the area it would serve, and the authority has six weeks to respond. For a bus-like service in an area with franchised buses, the franchising authority must consent. The Department for Transport also says: “We do not expect deployments in the pilot period to be cross-boundary.”</p>
        <p>In January 2025 Auto Express reported that Manchester council officials had agreed in principle for the city to be a future rollout site for Verne. No date for passenger rides in Manchester has been announced.</p>
        <p class="rt-src">Sources: {ext("https://www.gov.uk/government/publications/automated-passenger-service-permits-local-authority-and-transport-body-roles/automated-passenger-service-permits-local-authority-and-transport-body-roles", "GOV.UK: local authority and transport body roles")}, {ext("https://www.theguardian.com/technology/2026/oct/14/uber-self-driving-robotaxi-trial-manchester", "The Guardian, 14 Oct 2026")}, {ext("https://www.autoexpress.co.uk/news/363539/taxi-future-heads-manchester-verne-self-driving-robo-taxi-approved-use", "Auto Express, 10 Jan 2025")} &middot; Last verified {human(LV)}</p>
        <p class="rt-north-cta"><a class="btn btn-primary" href="news/driverless-taxis-york-leeds-manchester.html">Read: When will driverless taxis come to York, Leeds and Manchester?</a></p>
      </div>
    </section>

    <!-- ============ CHANGELOG ============ -->
    <section class="section section-white rt-section" id="explainers" aria-labelledby="explainers-title">
      <div class="container">
        <h2 id="explainers-title">Explainers</h2>
        <p>Background on the rules and the companies in this tracker, from YA Transit News &amp; Insights:</p>
        <ul>
{"".join(f'          <li><a href="news/{a['slug']}.html">{a['title']}</a></li>' + chr(10) for a in ARTICLES)}        </ul>
      </div>
    </section>

    <section class="section section-light rt-section" id="changes" aria-labelledby="changes-title">
      <div class="container container-narrow">
        <div class="section-head">
          <p class="kicker">Updates</p>
          <h2 id="changes-title">What’s changed</h2>
          <p>We review the tracker weekly and log every change here, newest first.</p>
        </div>
        <ol class="rt-log">
{changelog()}
        </ol>
      </div>
    </section>

    <!-- ============ METHODOLOGY ============ -->
    <section class="section section-white rt-section" id="methodology" aria-labelledby="method-title">
      <div class="container container-narrow prose">
        <p class="kicker">Methodology</p>
        <h2 id="method-title">How we compile the tracker</h2>
        <ul>
          <li><strong>Sources.</strong> We use official sources first: operator and partner press releases, company blogs, regulators and government publications. We use established news outlets only to fill gaps, and we say so when we do. Each entry links to its sources and shows the date we last checked them.</li>
          <li><strong>Statuses.</strong> Each entry shows the most advanced stage we could confirm: Announced, Testing with safety driver, Passenger rides with safety driver, Driverless testing or Driverless commercial. Paused and Ended are shown separately. Where a source’s wording and other reports differ, we use the more cautious status and explain why in the notes.</li>
          <li><strong>Fleet sizes.</strong> We show a fleet size only when the operator, the project or the licensing authority officially states one. Estimates from other sources are left out.</li>
          <li><strong>What’s included.</strong> Self-driving taxi, ride-pooling and shuttle services carrying, or planned to carry, passengers on public roads in the UK and Europe. Driver assistance systems such as Tesla FSD (Supervised) are not self-driving, so they appear only in the regulation box.</li>
          <li><strong>Updates.</strong> We review the sources weekly and record changes in <a href="#changes">What’s changed</a>. If something is wrong or out of date, please <a href="#report">tell us</a>.</li>
          <li><strong>Independence.</strong> We don’t copy data from other trackers, and no company listed has paid for or reviewed its entry.</li>
        </ul>
      </div>
    </section>

    <!-- ============ CORRECTIONS & SIGHTINGS ============ -->
    <section class="section section-light rt-section" id="report" aria-labelledby="report-title">
      <div class="container container-narrow">
        <div class="section-head">
          <p class="kicker">Help keep it accurate</p>
          <h2 id="report-title">Send a correction or sighting</h2>
          <p>Spotted an error, a new announcement or a test vehicle on the road? Tell us and we’ll check it against public sources before changing anything.</p>
        </div>
        <form class="yat-form survey-form rt-form" action="{FORM_ACTION}" method="POST" data-yat-form>
          {hidden("_subject", "YA Transit tracker: correction or sighting")}
          {hidden("_next", SITE + "/thanks.html?form=tracker")}
          {hidden("_captcha", "false")}
          {hidden("_template", "table")}
          {hidden("Form", "Tracker correction or sighting")}
          {hidden("Page", "/tracker.html")}
          {honeypot("tracker")}
          <p class="rt-form-warning" role="note"><strong>Text only.</strong> We don’t accept photos or files. Please don’t include anyone’s face, name, number plate or other personal data.</p>
          <fieldset class="q">
            <legend>What are you sending?</legend>
            <div class="choices">
              {choice("Report type", "tracker-type", 1, "A correction to the tracker", True)}
              {choice("Report type", "tracker-type", 2, "A sighting of a test vehicle")}
              {choice("Report type", "tracker-type", 3, "A new announcement or source")}
              {choice("Report type", "tracker-type", 4, "Something else")}
            </div>
          </fieldset>
          <div class="field">
            <label for="tracker-entry">Which entry, operator or place?</label>
            <input id="tracker-entry" name="Entry or place" type="text" required maxlength="200">
          </div>
          <div class="field">
            <label for="tracker-details">What did you see, or what should change?</label>
            <textarea id="tracker-details" name="Details" required maxlength="2000" aria-describedby="tracker-details-hint"></textarea>
            <p class="hint" id="tracker-details-hint">For sightings, say roughly where and when, and what you saw (for example the vehicle’s branding). Please describe vehicles, not people.</p>
          </div>
          <div class="form-row">
            <div class="field">
              <label for="tracker-date">Date seen <span class="optional">(optional)</span></label>
              <input id="tracker-date" name="Date seen" type="text" maxlength="40" placeholder="e.g. 3 Oct 2026">
            </div>
            <div class="field">
              <label for="tracker-source">Source link <span class="optional">(optional)</span></label>
              <input id="tracker-source" name="Source link" type="url" maxlength="500" placeholder="https://">
            </div>
          </div>
          <div class="field">
            <label for="tracker-email">Your email <span class="optional">(optional, only if you’d like a reply)</span></label>
            <input id="tracker-email" name="email" type="email" autocomplete="email" inputmode="email" maxlength="200">
          </div>
          <div class="field">
            <label class="check">
              <input type="checkbox" name="Consent to tracker submission" value="Yes: agreed YA Transit may use this report to check and update the tracker, and confirmed no photos or personal data are included" required>
              <span>I agree that YA Transit may use this report to check and update the tracker, as described in the <a href="privacy.html#tracker-data">privacy notice</a>. I haven’t included photos, faces or anyone’s personal data.</span>
            </label>
          </div>
          <button class="btn btn-primary" type="submit">Send report</button>
          <p class="form-note">Your report reaches us through FormSubmit, the service that processes our forms. We never publish your name or email address.</p>
        </form>
      </div>
    </section>

    <section class="rt-bottom-disclosure" aria-label="Disclosure">
      <div class="container">
        <p class="rt-disclosure rt-disclosure-light" role="note"><strong>Disclosure:</strong> {esc(DISCLOSURE)}</p>
        <p class="rt-bottom-meta">Last verified <time datetime="{LV}">{LV_H}</time>. Information can change quickly; check the linked sources for the latest position.</p>
      </div>
    </section>
  </main>
'''
    page += footer("", "Tracker")
    write("tracker.html", page)
    # /tracker/ directory index: send visitors to the canonical page
    write("tracker/index.html", f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <title>UK Robotaxi Tracker: Driverless Taxis by City (2026)</title>
  <meta name="robots" content="noindex">
  <link rel="canonical" href="{SITE}/tracker.html">
  <meta http-equiv="refresh" content="0; url=/tracker.html">
  <script>location.replace("/tracker.html" + location.search + location.hash);</script>
</head>
<body>
  <p><a href="/tracker.html">Go to the UK &amp; Europe Robotaxi Tracker</a></p>
</body>
</html>
''')

if __name__ == "__main__":
    build(); print("tracker built")
