# Article content for the YA Transit News & Insights section.
# Each article: slug, title, description (meta/excerpt), standfirst, body (HTML), sources [(label, url)].
# Inline citations use <a href="URL">...</a>; all sources were checked on 2 Oct 2026.

GOV_2024 = "https://www.gov.uk/government/news/self-driving-vehicles-set-to-be-on-roads-by-2026-as-automated-vehicles-act-becomes-law"
GOV_JUN25 = "https://www.gov.uk/government/news/driving-innovation-38000-jobs-on-the-horizon-as-pilots-of-self-driving-vehicles-fast-tracked"
GOV_MAY26 = "https://www.gov.uk/government/news/passengers-one-step-closer-to-booking-taxi-and-bus-style-self-driving-vehicles"
APS_REGS = "https://www.legislation.gov.uk/uksi/2026/439/made"
APS_LA = "https://www.gov.uk/government/publications/automated-passenger-service-permits-local-authority-and-transport-body-roles/automated-passenger-service-permits-local-authority-and-transport-body-roles"
APS_APPLICANTS = "https://www.gov.uk/government/publications/self-driving-vehicle-pilot-scheme-information-for-applicants/self-driving-vehicle-pilot-scheme-information-for-applicants"
UBER_REL = "https://investor.uber.com/news-events/news/press-release-details/2026/Wayve-and-Uber-Launch-First-Ever-Autonomous-Rides-in-the-UK-2026-VoFQI1WbQi/default.aspx"
BBC_SEP26 = "https://www.bbc.co.uk/news/articles/ce9e838jzpzo"
GUARDIAN_AUG26 = "https://www.theguardian.com/technology/2026/aug/26/london-rollout-robotaxis-delayed-uber-wayve"
LAWCOM = "https://lawcom.gov.uk/project/automated-vehicles/"
AVA = "https://www.legislation.gov.uk/ukpga/2024/10/contents"
AVA_S1 = "https://www.legislation.gov.uk/ukpga/2024/10/section/1"
AVA_S47 = "https://www.legislation.gov.uk/ukpga/2024/10/section/47"
AVA_NOTES = "https://www.legislation.gov.uk/ukpga/2024/10/notes/division/2/index.htm"
SOSP = "https://www.gov.uk/government/consultations/automated-vehicles-statement-of-safety-principles"
MKT_REGS = "https://www.legislation.gov.uk/uksi/2026/733/made"
COMMENCE3 = "https://www.legislation.gov.uk/uksi/2026/731/made"
WAYMO_BLOG = "https://waymo.com/blog/2025/10/hello-london-your-waymo-ride-is-arriving/"
RDW = "https://www.rdw.nl/en/news/2026/rdw-explanation-of-european-type-approval-tesla-with-provisional-validity-in-the-netherlands"
ELECTRIVE = "https://www.electrive.com/2026/09/28/eu-vote-on-tesla-fsd-not-expected-before-december/"
QZ_CYBERCAB = "https://qz.com/tesla-cybercab-robotaxi-production-giga-texas-042426"

def a(url, text):
    return f'<a href="{url}" rel="noopener">{text}</a>'

ARTICLES = [
{
 "slug": "driverless-taxis-york-leeds-manchester",
 "title": "When will driverless taxis come to York, Leeds and Manchester?",
 "seo_title": "When Will Driverless Taxis Reach York, Leeds & Manchester?",
 "description": "Where UK self-driving rules stand in October 2026, what must happen before driverless taxis carry passengers in the North, and why London is first.",
 "standfirst": "The honest answer is that nobody can give a firm date yet. Here is where the rules stand in October 2026, what has to happen before a driverless taxi can carry passengers between our three cities, and why London is going first.",
 "body": f"""
<h2>The law exists, but most of it isn’t switched on yet</h2>
<p>The Automated Vehicles Act 2024 became law on 20 May 2024 ({a(GOV_2024, "GOV.UK")}). It sets out how self-driving vehicles will be approved, who is responsible for them and how they will be policed in Great Britain. But an Act of Parliament only takes effect when its sections are brought into force, and most of this one hasn’t been yet. The government says the remaining provisions are due to come into force in late 2027 ({a(APS_APPLICANTS, "DfT guidance for applicants")}), with full implementation intended for the second half of 2027 ({a(APS_LA, "DfT guidance for local authorities")}).</p>

<h2>A faster route for pilot services</h2>
<p>In June 2025 the government said it would bring forward pilots of “taxi- and bus-like” services without a safety driver by a year, to spring 2026, ahead of a potential wider rollout once the full Act is in force ({a(GOV_JUN25, "GOV.UK, 10 June 2025")}).</p>
<p>The rules that make those pilots possible, the Automated Vehicles (Permits for Automated Passenger Services) Regulations 2026, came into force on 15 May 2026 ({a(APS_REGS, "legislation.gov.uk")}). Applications opened on 22 May 2026, and the government said passengers “could” book journeys through operators later in the year ({a(GOV_MAY26, "GOV.UK, 22 May 2026")}).</p>
<p>Under this automated passenger services (APS) scheme, the Driver and Vehicle Standards Agency (DVSA) assesses permit applications on behalf of the Transport Secretary. Separately, the vehicle has to be assessed by the Vehicle Certification Agency as able to drive itself safely and legally. The government expects that, at first, approval will be limited to an “operational design domain”: a list of streets or a town, for example, or particular conditions such as “not in snow” ({a(APS_LA, "DfT guidance")}). A permit can last for up to five years ({a(APS_REGS, "APS Regulations 2026")}).</p>

<h2>Local consent matters, and so do council boundaries</h2>
<p>For a service that resembles a taxi or private hire vehicle, every taxi and private hire licensing authority in whose area it would run has to give consent. Once DVSA asks, the authority has six weeks to respond. Taxi- and private hire-like services under the scheme apply in England only ({a(APS_LA, "DfT guidance")}).</p>
<p>That matters for journeys between cities. The government’s guidance says a cross-border service needs consent from every authority it passes through, and adds plainly: “We do not expect deployments in the pilot period to be cross-boundary” ({a(APS_LA, "DfT guidance")}). A York to Leeds or Leeds to Manchester trip crosses several council areas, so routes like these are unlikely to be among the first pilots.</p>

<h2>What is actually running today</h2>
<p>The UK’s first public robotaxi rides began in London on 3 September 2026. Uber and Wayve launched <em>supervised</em> trips in electric Ford Mustang Mach-E cars, with a trained, TfL-licensed private hire driver on board to oversee every journey ({a(UBER_REL, "Uber press release")}). The BBC reported that the service started with 15 licensed vehicles ({a(BBC_SEP26, "BBC News")}). These rides run under existing private hire licensing, not the new APS permits ({a(GUARDIAN_AUG26, "The Guardian")}).</p>
<p>Fully driverless services are taking longer. In late August 2026, The Guardian reported that no vehicles had yet been approved by DVSA. Transport for London said it understood no operator had completed the first stage, registering vehicles with the Vehicle Certification Agency, and that it had received no applications for its consent ({a(GUARDIAN_AUG26, "The Guardian")}). A Department for Transport spokesperson told the BBC it was working towards a framework so that self-driving cars could be on the roads in 2027, without giving a specific date ({a(BBC_SEP26, "BBC News")}).</p>

<h2>So what about Yorkshire and Greater Manchester?</h2>
<p>As of 2 October 2026, we have not found any announced plans for driverless taxi pilots in York, Leeds or Manchester. For that to change, an operator would need three things:</p>
<ul>
  <li>a vehicle assessed as able to drive itself safely in the local conditions;</li>
  <li>consent from each licensing authority on the route, for example City of York Council, Leeds City Council or Manchester City Council;</li>
  <li>an APS permit from DVSA.</li>
</ul>
<p>Realistically, wider services in the North look more likely after the main parts of the Act come into force, which the government expects in the second half of 2027. Even then, the timing will depend on the vehicles available, the approvals granted and decisions made by local councils.</p>

<h2>Where YA Transit fits in</h2>
<p>YA Transit is a pre-launch company. We don’t have a launch date, and we will only carry passengers once suitable vehicles are available and every approval we need is in place. If you travel between York, Leeds and Manchester, our <a href="../survey.html">route survey</a> helps us understand which journeys matter most to you.</p>
""",
 "sources": [
   ("GOV.UK: Self-driving vehicles set to be on roads by 2026 as Automated Vehicles Act becomes law (20 May 2024)", GOV_2024),
   ("GOV.UK: Pilots of self-driving vehicles fast-tracked (10 June 2025)", GOV_JUN25),
   ("GOV.UK: Passengers one step closer to booking taxi and bus-style self-driving vehicles (22 May 2026)", GOV_MAY26),
   ("legislation.gov.uk: The Automated Vehicles (Permits for Automated Passenger Services) Regulations 2026", APS_REGS),
   ("GOV.UK: Automated passenger service permits: local authority and transport body roles (31 March 2026)", APS_LA),
   ("GOV.UK: Self-driving vehicle pilot scheme: information for applicants", APS_APPLICANTS),
   ("Uber: Wayve and Uber launch first-ever autonomous rides in the UK (3 September 2026)", UBER_REL),
   ("BBC News: Uber launches UK’s first robotaxis with a driver (3 September 2026)", BBC_SEP26),
   ("The Guardian: London rollout of robotaxis delayed amid lack of guidance for firms to follow (26 August 2026)", GUARDIAN_AUG26),
 ],
},
{
 "slug": "automated-vehicles-act-explained",
 "title": "The Automated Vehicles Act explained in plain English",
 "seo_title": "Automated Vehicles Act 2024 Explained Simply | YA Transit",
 "description": "What the UK Automated Vehicles Act 2024 means: the self-driving test, who is liable, the person in the driving seat, and passenger permits.",
 "standfirst": "The Automated Vehicles Act 2024 is the law that will decide when a car can legally drive itself on British roads, and who is responsible when it does. Here is what it says, without the legal jargon.",
 "body": f"""
<h2>Where the Act came from</h2>
<p>In 2018 the government’s Centre for Connected and Autonomous Vehicles asked the Law Commission of England and Wales and the Scottish Law Commission to review the law on automated vehicles. After three rounds of public consultation, the two commissions published a joint report with recommendations on 26 January 2022 ({a(LAWCOM, "Law Commission")}). The Act puts those recommendations into law and sets the legal framework for self-driving vehicles in Great Britain ({a(AVA_NOTES, "Explanatory Notes")}). It received Royal Assent on 20 May 2024 ({a(GOV_2024, "GOV.UK")}).</p>

<h2>The self-driving test</h2>
<p>At the heart of the Act is a legal test. A vehicle “satisfies the self-driving test” if it is designed to travel autonomously and can do so “safely and legally” ({a(AVA_S1, "section 1")}). Travelling autonomously means two things at once:</p>
<ul>
  <li>the vehicle is controlled by its own equipment, not by a person; and</li>
  <li>nobody is monitoring the vehicle or the road with a view to stepping in immediately.</li>
</ul>
<p>“Safely” means to an acceptably safe standard. “Legally” means with an acceptably low risk of breaking traffic rules. Whether a vehicle passes can depend on where and in what circumstances it is meant to drive itself ({a(AVA_S1, "section 1")}). A car might qualify on certain roads, for instance, but not everywhere.</p>
<p>This draws a bright line between self-driving and <em>driver assistance</em>. Systems that steer, brake and accelerate but still need you to watch the road and take over at any moment don’t count as self-driving under this test.</p>

<h2>How safe is “safe”?</h2>
<p>When the Act became law, the government said self-driving vehicles would have to achieve a level of safety at least as high as careful and competent human drivers ({a(GOV_2024, "GOV.UK")}). The detail will be set out in a statutory <em>statement of safety principles</em>. The Department for Transport consulted on a draft between 17 June and 9 September 2026 ({a(SOSP, "GOV.UK consultation")}). Parliament will need to approve the final version.</p>

<h2>Who is responsible?</h2>
<p>The Act creates new legal roles, so it is always clear who answers for a self-driving vehicle:</p>
<ul>
  <li><strong>Authorised self-driving entity (ASDE).</strong> This is usually the developer or manufacturer of the self-driving system. It is responsible for making sure the vehicle meets, and keeps meeting, the self-driving standards.</li>
  <li><strong>No-user-in-charge operator (NUICO).</strong> For journeys with nobody in the driving seat, a licensed operator oversees the trip and deals with any problems.</li>
</ul>
<p>Both roles are described in the government’s {a(APS_LA, "guidance on the Act")}. The Act also sets up statutory inspectors to investigate incidents involving authorised automated vehicles ({a(AVA, "Part 3 of the Act")}).</p>

<h2>What about the person in the driving seat?</h2>
<p>Some vehicles will drive themselves only for part of a journey, with a person sitting in the driving seat ready to take over. While the self-driving feature is engaged, that person is the <em>user-in-charge</em>.</p>
<p>The user-in-charge does not commit an offence arising from the way the vehicle is driven while it is driving itself ({a(AVA_S47, "section 47")}). However, “the way in which a vehicle is driven” doesn’t include “the condition or qualifications of the driver”. You would still need to be fit and qualified to drive, and you remain responsible as a driver for other matters ({a(AVA, "sections 47 to 49")}).</p>
<p>In a vehicle with no user-in-charge, such as a future driverless taxi, the people on board are simply passengers. The government’s guidance says they “will not carry any responsibilities for how the vehicle behaves” ({a(APS_LA, "DfT guidance")}).</p>

<h2>No more misleading marketing</h2>
<p>Part 4 of the Act lets the government protect certain words. Under the Automated Vehicles (Marketing Restrictions) Regulations 2026, terms including “self-driving”, “driverless”, “drive itself”, “autonomous driving” and “automated driving” may only be used to promote vehicles authorised as automated vehicles ({a(MKT_REGS, "legislation.gov.uk")}). These rules come into force on 7 January 2027 ({a(COMMENCE3, "Commencement No. 3 Regulations")}).</p>

<h2>Passenger services</h2>
<p>Part 5 creates permits for automated passenger services: taxi-, private hire- and bus-like services using self-driving vehicles. This is the part already being used for pilots. The relevant sections came into force on 15 May 2026, and applications opened on 22 May 2026 ({a(COMMENCE3, "Commencement No. 3 Regulations")}; {a(GOV_MAY26, "GOV.UK")}). We explain what that means for our region in <a href="driverless-taxis-york-leeds-manchester.html">When will driverless taxis come to York, Leeds and Manchester?</a></p>

<h2>What’s in force now?</h2>
<p>Only parts of the Act apply today: mainly the passenger permit scheme, plus a handful of other sections and powers to make regulations. The marketing rules follow in January 2027, and the government intends full implementation, including the authorisation scheme, in the second half of 2027 ({a(APS_LA, "DfT guidance")}).</p>
<p class="article-note">This article is a plain-English summary for general information. It is not legal advice.</p>
""",
 "sources": [
   ("Law Commission: Automated vehicles project", LAWCOM),
   ("legislation.gov.uk: Automated Vehicles Act 2024 (contents)", AVA),
   ("legislation.gov.uk: Automated Vehicles Act 2024, section 1 (self-driving test)", AVA_S1),
   ("legislation.gov.uk: Automated Vehicles Act 2024, section 47 (user-in-charge)", AVA_S47),
   ("legislation.gov.uk: Automated Vehicles Act 2024, Explanatory Notes overview", AVA_NOTES),
   ("GOV.UK: Self-driving vehicles set to be on roads by 2026 as Automated Vehicles Act becomes law (20 May 2024)", GOV_2024),
   ("GOV.UK: Automated vehicles: statement of safety principles (consultation, 2026)", SOSP),
   ("GOV.UK: Automated passenger service permits: local authority and transport body roles", APS_LA),
   ("legislation.gov.uk: The Automated Vehicles (Marketing Restrictions) Regulations 2026", MKT_REGS),
   ("legislation.gov.uk: The Automated Vehicles Act 2024 (Commencement No. 3) Regulations 2026", COMMENCE3),
   ("GOV.UK: Passengers one step closer to booking taxi and bus-style self-driving vehicles (22 May 2026)", GOV_MAY26),
 ],
},
{
 "slug": "who-is-building-self-driving-cars-uk",
 "title": "Who’s building self-driving cars for UK roads?",
 "description": "Who is testing or planning self-driving vehicles in the UK as of October 2026, in plain English: Wayve and Uber, Waymo, Baidu, Oxa and Tesla.",
 "standfirst": "Several companies are now testing self-driving technology on British roads, and one supervised robotaxi service is already carrying passengers in London. Here is a round-up of where the main players stand as of 2 October 2026, using only what they or reputable outlets have published.",
 "body": f"""
<h2>Wayve, with Uber</h2>
<p>Wayve was founded in 2017 and is headquartered in London. Its “AI Driver” learns from driving experience rather than relying on detailed high-definition maps or hand-coded rules ({a(UBER_REL, "Uber press release")}).</p>
<p>On 3 September 2026, Uber and Wayve launched the UK’s first public autonomous rides in London. Riders requesting an UberX, Uber Electric or Uber Comfort trip may be matched with an electric Ford Mustang Mach-E running Wayve’s AI Driver, at no extra cost. At launch the cars can go anywhere in London except airports. The service is <em>supervised</em>: a trained, TfL-licensed private hire driver is on board for every trip. The companies say the launch is the first step in a partnership to put Wayve-powered vehicles on Uber’s network in 12 markets worldwide ({a(UBER_REL, "Uber press release")}). The BBC reported a starting fleet of 15 licensed vehicles, and its reporter’s safety driver took over once during a test ride ({a(BBC_SEP26, "BBC News")}).</p>
<p>For a fully driverless service, The Guardian reports that Wayve plans to switch to a new Nissan Leaf vehicle. Its chief executive, Alex Kendall, told the Financial Times he did not want to put a timeline on it ({a(GUARDIAN_AUG26, "The Guardian")}).</p>

<h2>Waymo</h2>
<p>Waymo, owned by Google’s parent company Alphabet, already runs services without drivers in US cities such as San Francisco, Austin and Phoenix ({a(BBC_SEP26, "BBC News")}). In October 2025 it said it intended to offer fully autonomous rides in London, “with no human behind the wheel”, in 2026, with Moove as its fleet operations partner ({a(WAYMO_BLOG, "Waymo blog")}).</p>
<p>Its cars have been driving in London in test mode with a safety driver and staff on board, but are not yet open to the public. Waymo says it does not intend to run a service with a human at the wheel ({a(BBC_SEP26, "BBC News")}). In August 2026 the company said it was working through the safety approval process with the Department for Transport and waiting for Transport for London’s guidance ({a(GUARDIAN_AUG26, "The Guardian")}).</p>

<h2>Baidu (Apollo Go)</h2>
<p>China’s Baidu began testing vehicles in London at the end of July 2026 and has said it plans to launch public rides next year ({a(GUARDIAN_AUG26, "The Guardian")}).</p>

<h2>Oxa</h2>
<p>Oxa, a British company, develops self-driving software. The government noted in 2025 that Oxa had supported bus-like services in the US and had begun rolling out self-driving vehicles at Heathrow Airport for baggage handling ({a(GOV_JUN25, "GOV.UK")}).</p>

<h2>Tesla</h2>
<p>Tesla’s “Full Self-Driving (Supervised)” software is, despite its name, a driver assistance system. When the Dutch vehicle authority RDW approved it for use in the Netherlands on 10 April 2026, it stated that a vehicle using the system “is not self-driving” and that the driver remains responsible and must always stay in control ({a(RDW, "RDW")}).</p>
<p>Several other EU countries have since recognised the Dutch approval. An EU-wide decision is not expected before December 2026 at the earliest ({a(ELECTRIVE, "electrive")}). Great Britain is outside the EU and has its own type approval body, the Vehicle Certification Agency ({a(APS_LA, "DfT guidance")}). At the time of writing we are not aware of any approval for the system’s use in Great Britain.</p>
<p>Tesla has also begun producing the Cybercab, a two-seat vehicle designed without a steering wheel or pedals, at its Texas factory. Elon Musk said in April 2026 that initial production would be “very slow” before ramping up ({a(QZ_CYBERCAB, "Quartz")}). It is not available in the UK.</p>
<p>Our website mentions vehicles like the Cybercab only as an example of the purpose-built vehicles being developed. We haven’t chosen a vehicle supplier, and YA Transit is not affiliated with Tesla or any other manufacturer.</p>

<h2>What this tells us</h2>
<p>Three patterns stand out. London is going first. Supervised services, with a trained person on board, come before fully driverless ones. And every operator still needs approvals that, as of late August 2026, nobody had yet received for driverless passenger services ({a(GUARDIAN_AUG26, "The Guardian")}). For York, Leeds and Manchester, that points to a later start. We look at the timeline in <a href="driverless-taxis-york-leeds-manchester.html">When will driverless taxis come to York, Leeds and Manchester?</a></p>
<p class="article-note">YA Transit is a pre-launch company and is not affiliated with, or endorsed by, any of the companies mentioned in this article.</p>
""",
 "sources": [
   ("Uber: Wayve and Uber launch first-ever autonomous rides in the UK (3 September 2026)", UBER_REL),
   ("BBC News: Uber launches UK’s first robotaxis with a driver (3 September 2026)", BBC_SEP26),
   ("The Guardian: London rollout of robotaxis delayed amid lack of guidance for firms to follow (26 August 2026)", GUARDIAN_AUG26),
   ("Waymo: Hello London! Your Waymo ride is arriving (15 October 2025)", WAYMO_BLOG),
   ("GOV.UK: Pilots of self-driving vehicles fast-tracked (10 June 2025)", GOV_JUN25),
   ("RDW: Explanation of European type approval Tesla with provisional validity in the Netherlands (10 April 2026)", RDW),
   ("electrive: EU vote on Tesla FSD not expected before December (28 September 2026)", ELECTRIVE),
   ("Quartz: Tesla is starting production of its Cybercab robotaxi (April 2026)", QZ_CYBERCAB),
   ("GOV.UK: Automated passenger service permits: local authority and transport body roles", APS_LA),
 ],
},
]
