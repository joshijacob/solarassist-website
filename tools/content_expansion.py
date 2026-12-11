"""One-off: insert expanded content + visible FAQ + FAQPage schema into the
homepage and the four service pages. Safe to re-run (skips pages already done).
Run from the site folder:  python tools/content_expansion.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "<!-- CONTENT-EXPANSION -->"


def faq_section(faqs, bg=""):
    cards = "\n".join(
        f"""      <div class="service-card">
        <div class="service-content">
          <h3>{html.escape(q)}</h3>
          <p>{html.escape(a)}</p>
        </div>
      </div>""" for q, a in faqs)
    return f"""<!-- ================= FAQ ================= -->
<section class="section-padding{bg}">
  <div class="container">
    <h2 class="section-title">Frequently Asked <span>Questions</span></h2>
    <div class="services-grid faq-grid">
{cards}
    </div>
  </div>
</section>

"""


def faq_schema(faqs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return ("  <script type=\"application/ld+json\">\n"
            + json.dumps(data, ensure_ascii=False, indent=2) + "\n  </script>\n")


PAGES = {}

# ---------------------------------------------------------------- HOMEPAGE
PAGES["index.html"] = dict(
    before="<!-- ================= WHO WE HELP ================= -->",
    html="""<!-- ================= WHY SERVICE ================= -->
<section class="section-padding">
  <div class="container prose">
    <h2 class="section-title">Why Your Solar System Needs <span>Regular Service</span></h2>
    <p>
      A rooftop solar system has no moving parts, but it is not maintenance-free. In Kerala’s
      climate, panels collect dust in the dry months, leaves and bird droppings all year round,
      and moss or salt deposits in humid and coastal areas. Inverters face voltage fluctuations
      on local grid lines, and moisture during the monsoon can trigger earth and isolation faults.
      Monitoring apps go offline when a Wi-Fi router is changed or reset.
    </p>
    <p>
      Each of these quietly reduces the units your system generates – often for months before
      anyone notices. Regular inspection, cleaning and quick repairs keep your savings on track,
      whichever company installed the system.
    </p>

    <h3>Common Problems We Fix</h3>
    <ul class="link-list">
      <li><a href="/services/solar-inverter-repair/">Inverter showing an error code or switching off</a></li>
      <li><a href="/services/solar-panel-cleaning/">Generation lower than usual on sunny days</a></li>
      <li><a href="/services/solar-monitoring-support/">Monitoring app showing “offline” or no data</a></li>
      <li><a href="/services/solar-panel-cleaning/">Dust, bird droppings, leaves or moss on panels</a></li>
      <li><a href="/services/solar-amc/">Installer no longer available for service or maintenance</a></li>
    </ul>

    <h3>How It Works</h3>
    <ol class="steps-list">
      <li><strong>Tell us the problem</strong> – call, WhatsApp or <a href="/contact/">book online</a> with your location and inverter brand.</li>
      <li><strong>We visit</strong> – most service requests are attended within 24–48 hours.</li>
      <li><strong>We fix and explain</strong> – you get a clear explanation of what we found and what was done.</li>
    </ol>
  </div>
</section>

""",
    faqs=None,  # homepage already has a visible FAQ + schema
)

# ---------------------------------------------------------------- AMC
AMC_FAQ = [
    ("Can I take an AMC if another company installed my system?",
     "Yes. We provide AMC for solar systems installed by any company, for all major inverter brands."),
    ("How many maintenance visits are included in a year?",
     "The number of scheduled visits is set in your AMC plan, based on your system size and site conditions. We recommend a schedule after seeing your system."),
    ("Does the AMC include panel cleaning?",
     "Our AMC includes inspection and basic cleaning guidance. Full panel washing can be added – ask us when choosing your plan."),
    ("Is AMC available for commercial systems?",
     "Yes. We offer AMC for residential and commercial solar systems across Pathanamthitta, Kottayam, Alappuzha and Kollam."),
]
PAGES["services/solar-amc/index.html"] = dict(
    before="<!-- ================= SERVICE AREA ================= -->",
    html="""<!-- ================= AMC GUIDE ================= -->
<section class="section-padding">
  <div class="container prose">
    <h2 class="section-title">Is a Solar AMC <span>Right for You?</span></h2>
    <p>An Annual Maintenance Contract makes most sense if:</p>
    <ul>
      <li>Your installer no longer provides service, or is too far away to visit quickly</li>
      <li>Your panels are on a roof that is difficult or unsafe to access yourself</li>
      <li>You run a commercial system where every day of downtime costs money</li>
      <li>You rarely check your monitoring app and want someone else to keep an eye on performance</li>
    </ul>

    <h3>AMC vs Calling Only When Something Breaks</h3>
    <div class="compare">
      <div>
        <h4>Without AMC</h4>
        <ul>
          <li>Faults are noticed only after generation has already dropped</li>
          <li>Loose or heated connections go unchecked</li>
          <li>You arrange and wait for each repair separately</li>
        </ul>
      </div>
      <div>
        <h4>With AMC</h4>
        <ul>
          <li>Scheduled checks catch problems early</li>
          <li>Connections, earthing and protection devices are inspected</li>
          <li>Priority response when a breakdown does happen</li>
        </ul>
      </div>
    </div>

    <h3>What Happens During a Maintenance Visit</h3>
    <ul class="check-list">
      <li>Visual inspection of panels, frames and mounting structure</li>
      <li>Check for new shading from trees, buildings or debris</li>
      <li>DC and AC connections checked for looseness, heating or corrosion</li>
      <li>Earthing, MCB and surge protection checks</li>
      <li>Inverter error history and grid settings reviewed</li>
      <li>Generation compared with what your system should produce</li>
      <li>Monitoring connection checked</li>
      <li>Findings and recommendations explained to you</li>
    </ul>
  </div>
</section>

""",
    faqs=AMC_FAQ,
)

# ---------------------------------------------------------------- CLEANING
CLEAN_FAQ = [
    ("How much does solar panel cleaning cost?",
     "Our current offer is ₹50 per panel, for a minimum number of panels depending on the site. Additional charges may apply for difficult access or height – see the terms on this page."),
    ("How often should solar panels be cleaned in Kerala?",
     "It depends on your location. Many systems benefit from cleaning every 2–3 months in the dry season and a check after the monsoon. Homes near busy roads, construction or the coast may need it more often."),
    ("Do I need to be at home during cleaning?",
     "Someone should be available to provide roof access and water, as listed in our terms."),
    ("Is an inspection included with cleaning?",
     "Yes. We do a visual inspection after cleaning and let you know if we notice anything that needs attention."),
]
PAGES["services/solar-panel-cleaning/index.html"] = dict(
    before="<!-- ================= TERMS ================= -->",
    html="""<!-- ================= CLEANING GUIDE ================= -->
<section class="section-padding">
  <div class="container prose">
    <h2 class="section-title">How Often Should Panels Be <span>Cleaned in Kerala?</span></h2>
    <p>
      There is no single rule – it depends on where your system is. In the dry months from
      December to May, dust builds up steadily, especially near busy roads, construction sites
      and quarries. Monsoon rain rinses off loose dust, but it does not remove bird droppings,
      leaves, or the moss and algae that grow on the lower edges of panels in humid weather.
      Near the coast, a thin salt film forms on the glass.
    </p>
    <p>
      Many homes benefit from cleaning every 2–3 months in the dry season and a check after the
      monsoon. The best guide is your own generation: if units on clear, sunny days drop
      noticeably compared with similar days earlier, cleaning is probably due.
    </p>

    <h3>Signs Your Panels Need Cleaning</h3>
    <ul class="check-list">
      <li>A visible layer of dust when you look at the panels</li>
      <li>Bird droppings – even a small patch can reduce a whole string’s output</li>
      <li>Leaves or coconut fronds lying on the panels</li>
      <li>Green moss or dark lines along the lower frame</li>
      <li>Lower units on sunny days than you used to get</li>
    </ul>

    <h3>Why Not Clean Them Yourself?</h3>
    <ul>
      <li><strong>Roof safety</strong> – wet panels and sloped roofs are slippery.</li>
      <li><strong>Scratches</strong> – hard brushes and scrubbers damage the anti-reflective glass coating.</li>
      <li><strong>Pressure washers</strong> can force water past frame seals and junction boxes.</li>
      <li><strong>Hot glass</strong> – cold water on panels in the midday sun causes thermal stress. Cleaning is best done in the early morning or evening.</li>
    </ul>
  </div>
</section>

""",
    faqs=CLEAN_FAQ,
)

# ---------------------------------------------------------------- INVERTER
INV_FAQ = [
    ("My inverter shows an error code. What should I do first?",
     "Take a photo of the display, check whether any MCB or isolator has tripped, and note when the problem started. Do not open the inverter or touch DC cables – they are live whenever the sun is up. Then call or WhatsApp us with the photo."),
    ("My inverter is under warranty. Should I still call you?",
     "If it is under brand warranty, the replacement is handled by the brand or your installer. We can still diagnose the fault so you know exactly what to report."),
    ("Which inverter brands do you work on?",
     "Most major brands used in Kerala, including Growatt, Solis, Deye, Sungrow, SMA, Fronius, Sofar, Enphase and Delta."),
    ("How quickly can you attend an inverter problem?",
     "For most cases we respond within 24–48 hours. AMC customers receive priority support."),
]
PAGES["services/solar-inverter-repair/index.html"] = dict(
    before="<!-- ================= BRANDS ================= -->",
    html="""<!-- ================= FAULT GUIDE ================= -->
<section class="section-padding">
  <div class="container prose">
    <h2 class="section-title">Understanding Common <span>Inverter Faults</span></h2>
    <p>
      Error codes differ from brand to brand, but most faults fall into a few groups. Knowing
      which group yours belongs to helps explain why the inverter stopped – and why it often
      comes back on its own, only to trip again later.
    </p>

    <h3>Grid Over-Voltage or Under-Voltage</h3>
    <p>
      The inverter disconnects for safety when the grid voltage goes outside its allowed range.
      This is common on rural and end-of-line feeders, and in areas with many solar systems on the
      same transformer. The fix may be checking the inverter’s grid settings, the AC cable size,
      or asking KSEB to check the line voltage.
    </p>

    <h3>Isolation or Earth Fault</h3>
    <p>
      Shown as “PV ISO low”, “Riso low”, “earth fault” or similar. Usually caused by moisture in
      DC connectors or junction boxes, or damaged cable insulation – which is why these faults
      often appear after heavy rain. They need careful testing to find the exact location.
    </p>

    <h3>No Grid / Grid Lost</h3>
    <p>
      The inverter cannot see the grid. Common causes are a tripped AC MCB, a loose AC
      connection, or simply a power cut – solar inverters switch off during outages by design.
    </p>

    <h3>Over-Temperature</h3>
    <p>
      Inverters reduce output or shut down when they get too hot – often because they are mounted
      in direct sun, in a closed space without ventilation, or have dust-blocked fans or heat sinks.
    </p>

    <h3>Before You Call Us</h3>
    <ul class="check-list">
      <li>Take a photo of the inverter display showing the error</li>
      <li>Check whether any MCB or isolator has tripped</li>
      <li>Check whether there is a power cut in your area</li>
      <li>Note when the problem started and whether it happens daily</li>
      <li><strong>Do not</strong> open the inverter or handle DC cables – they are live in daylight</li>
    </ul>
  </div>
</section>

""",
    faqs=INV_FAQ,
)

# ---------------------------------------------------------------- MONITORING
MON_FAQ = [
    ("Does my system stop generating when the app shows offline?",
     "Usually not. In most cases the system keeps generating and only the data connection is lost – but you also lose visibility of faults and generation drops until it is reconnected."),
    ("My installer set up the app and I don’t have the login. Can you help?",
     "In most cases, yes. We can help you get access to your system’s monitoring, either through the existing account or by setting up a new one."),
    ("Can you help remotely?",
     "Many app and account issues can be solved over a call or WhatsApp. If the data logger or Wi-Fi stick needs to be reconfigured on site, we arrange a visit."),
    ("How do I know if my system is generating enough?",
     "As a rough guide, a system in Kerala generates around 3.5–4.5 units per kW per day on clear days, and less during the monsoon. If your daily units stay well below that on sunny days, ask us to check."),
]
PAGES["services/solar-monitoring-support/index.html"] = dict(
    before="<!-- ================= CTA ================= -->",
    html="""<!-- ================= MONITORING GUIDE ================= -->
<section class="section-padding">
  <div class="container prose">
    <h2 class="section-title">Why Does My Solar App <span>Show Offline?</span></h2>
    <p>The most common reasons we see:</p>
    <ul class="check-list">
      <li>The Wi-Fi router was replaced, or its name or password was changed</li>
      <li>The data logger or Wi-Fi stick lost its settings after a power cut</li>
      <li>Weak Wi-Fi signal where the inverter is mounted</li>
      <li>The internet plan expired or the router is switched off during the day</li>
      <li>The app account belongs to the installer, so the owner cannot log in</li>
    </ul>

    <h3>Monitoring Apps We Work With</h3>
    <table class="simple-table">
      <thead><tr><th>Inverter brand</th><th>Monitoring app / portal</th></tr></thead>
      <tbody>
        <tr><td>Growatt</td><td>ShinePhone / Growatt Server</td></tr>
        <tr><td>Solis</td><td>SolisCloud</td></tr>
        <tr><td>Deye, Sofar</td><td>Solarman</td></tr>
        <tr><td>Sungrow</td><td>iSolarCloud</td></tr>
        <tr><td>SMA</td><td>Sunny Portal</td></tr>
        <tr><td>Fronius</td><td>Solar.web</td></tr>
        <tr><td>Enphase</td><td>Enphase App</td></tr>
      </tbody>
    </table>

    <h3>How Much Should Your System Generate?</h3>
    <p>
      As a rough guide, a well-maintained system in Kerala produces around
      <strong>3.5–4.5 units per kW per day</strong> on clear days, and less during the monsoon.
      A 3 kW system, for example, might give 10–13 units on a sunny day. If your app shows
      figures well below this on clear days, there may be dirt, shading or a fault worth checking.
    </p>
  </div>
</section>

""",
    faqs=MON_FAQ,
)


def main():
    for rel, cfg in PAGES.items():
        f = ROOT / rel
        s = f.read_bytes().decode("utf-8")
        if MARK in s:
            print("skip (already done)", rel)
            continue
        block = MARK + "\n" + cfg["html"]
        if cfg["faqs"]:
            block += faq_section(cfg["faqs"], " bg-light")
        anchor = cfg["before"]
        assert s.count(anchor) == 1, (rel, anchor)
        s = s.replace(anchor, block + anchor, 1)
        if cfg["faqs"]:
            s = s.replace("  <!-- SEO-HEAD -->", faq_schema(cfg["faqs"]) + "  <!-- SEO-HEAD -->", 1)
        f.write_bytes(s.encode("utf-8"))
        print("expanded", rel)


if __name__ == "__main__":
    main()
