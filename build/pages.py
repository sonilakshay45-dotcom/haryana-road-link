"""Page bodies. Copy follows the client brief."""
from template import (head, header, footer, cta_band, page_hero, faq, faq_schema,
                      milestones, form, PHONE1_HUMAN, PHONE1_TEL, PHONE2_HUMAN,
                      PHONE2_TEL, EMAIL, GSTIN)

CLIENTS = [
    ("Zimdra Food Pvt. Ltd.", "food"),
    ("Bhutan Ferro Alloys", "mining"),
    ("RSA Pvt. Ltd. Bhutan", "trading"),
    ("Saint-Gobain Ceramic Materials Bhutan Pvt. Ltd.", "mfg"),
    ("Bhutan Dairy Pvt. Ltd.", "food"),
    ("Umang Dairy Ltd.", "food"),
    ("Elken India Pvt. Ltd.", "mfg"),
    ("Corniche India Pvt. Ltd.", "food"),
    ("FDC Ltd., Mumbai", "mfg"),
    ("Life Health Food India Pvt. Ltd.", "food"),
    ("Grindwell Norton Ltd.", "mfg"),
    ("Annapurna Good &amp; Beverage", "food"),
    ("Sunderbans Food Products I Pvt. Ltd.", "food"),
    ("Bhutan Brewery Pvt. Ltd.", "food"),
    ("Dabur India Ltd.", "food"),
    ("Jindal Nickel and Alloys Ltd.", "mining"),
    ("Ugen Ferro Alloys Pvt. Ltd.", "mining"),
    ("Apple Aircon Pvt. Ltd.", "mfg"),
    ("Jeena and Company Pvt. Ltd.", "trading"),
    ("Asawa Insulation Pvt. Ltd.", "mfg"),
    ("Yatharth Trading, Kolkata", "trading"),
    ("StoneX Group of Mining and Industries", "mining"),
]

SECTORS = [("all", "All 22 clients"), ("food", "Food, dairy &amp; FMCG"),
           ("mining", "Ferro alloys &amp; mining"), ("mfg", "Manufacturing &amp; industrial"),
           ("trading", "Trading &amp; logistics")]


# ============================================================ ABOUT ========
def about():
    tabs = "\n".join(
        f'        <li><button class="tab" type="button" data-sector="{s}" aria-selected="{"true" if s=="all" else "false"}">{label}</button></li>'
        for s, label in SECTORS)
    clients = "\n".join(
        f'        <li data-sector="{sec}"><i>{i:02d}</i> {name}</li>'
        for i, (name, sec) in enumerate(CLIENTS, 1))

    body = page_hero(
        "About Haryana Road Link",
        "Serving India and Bhutan since 2007",
        "We started in 2007 in Jaigaon, West Bengal. Today we move goods for factories and companies, and shift homes and offices, across India and Bhutan."
    ) + f"""
  <section data-reveal class="band">
    <div class="wrap">
      <div class="bio">
        <figure class="bio-photo">
          <img src="/assets/director.webp" alt="Mr. Darshan Lal Soni, Director of Haryana Road Link" width="720" height="900" loading="lazy">
        </figure>
        <div class="bio-text">
          <h2>Mr. Darshan Lal Soni</h2>
          <p class="role">Director</p>
          <p>Mr. Darshan Lal Soni started Haryana Road Link in 2007. He has more than thirty years of direct experience in goods transport, company logistics and shifting work.</p>
          <p>Under him, the company has become a name that factories, businesses and families rely on. We treat every load as if it were our own.</p>
        </div>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--cream">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="grid grid--2">
        <article class="card card--plain">
          <h3>Who we are</h3>
          <p class="mb-0">We are a transport and logistics company based in Jaigaon, West Bengal. Over the years we have worked with well-known private companies in manufacturing, FMCG, mining, and food and drinks, as well as big companies in Bhutan.</p>
        </article>
        <article class="card card--plain">
          <h3>Our network</h3>
          <p class="mb-0">To make booking and delivery easy, we have offices in Navi Mumbai, Pune and Bengaluru. For shifting work, we cover Gurgaon, Delhi, West Bengal and Bhutan.</p>
        </article>
      </div>
    </div>
  </section>

  <section data-reveal class="band">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="grid grid--2">
        <article class="card">
          <h3>Our mission</h3>
          <p class="mb-0">To be the transport company that businesses and families in India and Bhutan can depend on, by working safely, honestly and on time, and by putting the customer first.</p>
        </article>
        <article class="card">
          <h3>Our vision</h3>
          <p class="mb-0">To be known across India as one of the most trusted names in transport, company logistics and shifting.</p>
        </article>
      </div>

      <div class="section-head" style="margin-top:3rem">
        <h2>How we work</h2>
      </div>
      <div class="grid grid--3">
        <article class="card card--plain">
          <h3>Safety first</h3>
          <p class="mb-0">The right vehicle for the load, transport partners we have checked, and careful loading on every trip.</p>
        </article>
        <article class="card card--plain">
          <h3>Honest dealing</h3>
          <p class="mb-0">Clear rates, proper papers, and regular updates from pickup until delivery.</p>
        </article>
        <article class="card card--plain">
          <h3>Keeping to time</h3>
          <p class="mb-0">We follow up on each trip so factory schedules and family shifting dates are not missed.</p>
        </article>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--cream">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Our offices and facilities</h2>
      </div>
      <div class="table-scroll">
        <table class="data stacking">
          <tbody>
            <tr>
              <th scope="row">Head office and godown</th>
              <td data-label="Head office and godown">Our own office and a 2,898 sq. ft. godown at Raigaon, near Glory School, Jaigaon. Fully computerised.</td>
            </tr>
            <tr>
              <th scope="row">Branch offices</th>
              <td data-label="Branch offices">Rented offices in good industrial areas &mdash; Navi Mumbai, Pune and Bengaluru &mdash; fully furnished, computerised, with trained staff. Some branches have storage space, and we are adding more.</td>
            </tr>
            <tr>
              <th scope="row">Our staff</th>
              <td data-label="Our staff">Our work is handled by trained and experienced staff, directly under Director Mr. Darshan Lal Soni.</td>
            </tr>
            <tr>
              <th scope="row">How we arrange vehicles</th>
              <td data-label="How we arrange vehicles">We do not depend on a fixed number of vehicles. Through our large network of trusted brokers we can arrange trucks anywhere, any time.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section data-reveal class="band" id="clients">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Major clientele</h2>
        <p>Twenty-two companies in India and Bhutan work with us. Choose an industry to see the names.</p>
      </div>
      <ul class="tabs">
{tabs}
      </ul>
      <p class="client-count" data-client-count>Showing all 22 clients</p>
      <ul class="clients">
{clients}
      </ul>
    </div>
  </section>
""" + cta_band()

    return ("About Haryana Road Link | Est. 2007 &middot; Director Mr. Darshan Lal Soni",
            "Learn about Haryana Road Link, founded in 2007 by Director Mr. Darshan Lal Soni. Serving 22+ enterprise clients across India &amp; Bhutan with 30+ years leadership experience.",
            "/about/", body, "")


# ================================================== CORPORATE CONTRACTS ====
CORP_FAQ = [
    ("Do you handle cross-border corporate cargo to Bhutan?",
     "Yes. We have been serving big companies in Bhutan for years, along with the main industrial areas in India."),
    ("Can we sign a monthly or annual transport contract?",
     "Yes. We can make a monthly or yearly contract based on how much you send and on which routes."),
    ("Do you provide direct Full Truck Load without transshipment?",
     "Yes. A full truck load goes straight from pickup to delivery. Nothing is unloaded in between."),
]


def corporate():
    steps = [
        ("We understand your requirement",
         "Tell us how much you send in a month, the size of the load, the pickup and delivery points, and how often."),
        ("We give you a rate",
         "We give you a clear rate for your routes and load sizes, with nothing hidden."),
        ("We send a checked vehicle",
         "We send a checked vehicle from our trusted broker network, on the agreed date."),
        ("We follow the trip until delivery",
         "We track the trip until the goods are delivered safely and the signed delivery proof is collected."),
    ]

    fields = [
        dict(name="company", label="Company name", type="text", required=True, placeholder="e.g. ABC Manufacturing Pvt. Ltd."),
        dict(name="contact_person", label="Contact person", type="text", required=True, placeholder="Full name"),
        dict(name="phone", label="Phone number", type="tel", required=True, placeholder="10-digit mobile number"),
        dict(name="email", label="Official email", type="email", placeholder="name@company.com"),
        dict(name="route", label="Origin and destination", type="text", required=True, full=True, placeholder="e.g. Navi Mumbai to Jaigaon / Bhutan"),
        dict(name="cargo", label="Cargo type and load size", type="select",
             options=["Full Truck Load", "Bulk industrial", "Mining and alloys", "FMCG", "Food and beverage", "Other"]),
        dict(name="contract_type", label="Contract type", type="select",
             options=["One-time Full Truck Load", "Monthly contract", "Annual contract"]),
        dict(name="notes", label="Additional notes", type="textarea", full=True,
             placeholder="Approximate monthly trips, vehicle preference, or special handling notes"),
    ]

    body = page_hero(
        "Corporate contracts and bulk logistics",
        "Transport contracts that fit your production schedule",
        "We move raw material, finished goods and heavy industrial loads by road for companies &mdash; safely, on time, and at a fair contract rate.",
        '<a class="btn btn--primary" href="#quote">Request a corporate quote</a>'
    ) + f"""
  <section data-reveal class="band">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>What we move for companies</h2>
        <p>From one truck load to a full year contract covering many routes, we keep your goods moving without a break.</p>
      </div>
      <div class="table-scroll">
        <table class="data stacking">
          <tbody>
            <tr><th scope="row">Contract transportation</th><td data-label="Contract transportation">A regular transport arrangement for companies that need vehicles available every month, steady service, and a fixed monthly or yearly rate.</td></tr>
            <tr><th scope="row">Full Truck Load (FTL)</th><td data-label="Full Truck Load">One full truck for your load only. It goes straight from your factory or godown to the delivery point &mdash; nothing is unloaded or changed on the way.</td></tr>
            <tr><th scope="row">Industrial and commercial logistics</th><td data-label="Industrial and commercial logistics">Planned movement of raw material, machinery, packed equipment and finished goods for factories and traders, within the state and across India.</td></tr>
            <tr><th scope="row">Mining and construction logistics</th><td data-label="Mining and construction logistics">Transport of minerals, ferro alloys and heavy construction material for mining companies and project sites in India and Bhutan.</td></tr>
            <tr><th scope="row">Bulk cargo transportation</th><td data-label="Bulk cargo transportation">Safe handling of large and heavy loads, with exactly the right vehicle chosen for each type of goods.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--cream">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>Industries we serve</h2></div>
      <div class="grid grid--3">
        <article class="card card--plain"><h3>Manufacturing and infrastructure</h3><p class="mb-0">Raw material, machine parts, insulation, ceramics and project equipment that must reach the site on a fixed date.</p></article>
        <article class="card card--plain"><h3>FMCG businesses</h3><p class="mb-0">Regular delivery of packed consumer goods to depots and wholesale markets.</p></article>
        <article class="card card--plain"><h3>Food and beverage</h3><p class="mb-0">On-time delivery of packed food, dairy items and drinks across India and Bhutan, in clean vehicles.</p></article>
        <article class="card card--plain"><h3>Mining operators</h3><p class="mb-0">Bulk transport of minerals, ore and ferro alloys from mines and processing units to buyers.</p></article>
        <article class="card card--plain"><h3>Forestry and logging</h3><p class="mb-0">Heavy-load transport for timber and forest-related businesses, with proper route planning.</p></article>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--navy">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>How a company contract works</h2></div>
{milestones(steps)}
    </div>
  </section>

  <section data-reveal class="band">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Bills, papers and compliance</h2>
        <p>What your accounts and dispatch teams get with every load.</p>
      </div>
      <div class="grid grid--2">
        <article class="card card--plain"><h3>Proper GST billing</h3><p class="mb-0">Transparent billing issued under Haryana Road Link (GSTIN: {GSTIN}) with clear route and freight breakdowns.</p></article>
        <article class="card card--plain"><h3>LR and transit papers</h3><p class="mb-0">We issue the Lorry Receipt (LR) and consignment note, and help with the E-Way Bill so the vehicle is not held up on the highway.</p></article>
        <article class="card card--plain"><h3>Proof of delivery</h3><p class="mb-0">We collect the signed delivery receipt and send it to you, so your payment is not delayed.</p></article>
        <article class="card card--plain"><h3>Experience at the Bhutan border</h3><p class="mb-0">We know the Bhutan border paperwork and procedure well, in both directions.</p></article>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--cream" id="quote">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Request a corporate or bulk quote</h2>
        <p>Tell us what you send and how often. Our contracts team will get back to you with a rate.</p>
      </div>
{form("corporate", "Corporate Quote", "Thank you. Our B2B contracts desk will contact you shortly. If it is urgent, please call " + PHONE1_HUMAN + ".", "Request a quote", fields)}
    </div>
  </section>
""" + faq(CORP_FAQ) + cta_band()

    return ("Corporate Transport Contracts &amp; Bulk Logistics | Haryana Road Link",
            "Reliable B2B contract transportation, Full Truck Load, and bulk cargo logistics across India &amp; Bhutan for FMCG, manufacturing, and mining sectors.",
            "/corporate-contracts/", body, faq_schema(CORP_FAQ))


# ===================================================== VEHICLE SOURCING ====
VEHICLE_FAQ = [
    ("What types of vehicles can Haryana Road Link arrange?",
     "Through our broker network we can arrange any commercial vehicle &mdash; closed container, open truck, trailer or small truck."),
    ("How do you ensure reliability when sourcing through brokers?",
     "We work only with brokers we have checked, we see the vehicle papers before loading, and our branch offices follow the trip."),
    ("Can you arrange vehicles for urgent or peak-season dispatches?",
     "Yes. Because we work through a large broker network, we can usually arrange a vehicle even at short notice or in the busy season."),
]


def vehicle():
    steps = [
        ("We check the broker", "We work only with established brokers we know, in the main industrial areas."),
        ("We check the papers", "RC, permit and driver papers are checked before the vehicle is loaded."),
        ("We match vehicle to load", "We match the right body type and capacity to your load, so it is safe and you do not overpay."),
        ("We follow the trip", "Our branch offices keep track of the vehicle and update you until delivery."),
    ]
    fields = [
        dict(name="name", label="Name or company", type="text", required=True, placeholder="Your name or business name"),
        dict(name="phone", label="Mobile number", type="tel", required=True, placeholder="10-digit contact number"),
        dict(name="route", label="Pickup and drop location", type="text", required=True, full=True, placeholder="Origin city to destination city"),
        dict(name="vehicle_type", label="Vehicle type needed", type="select",
             options=["Closed container truck", "Open body truck", "Trailer or heavy carrier", "Light commercial vehicle", "Not sure &mdash; please advise"]),
        dict(name="weight_date", label="Approximate weight and date", type="text", placeholder="e.g. 15 tons, pickup tomorrow"),
    ]

    body = page_hero(
        "All-vehicle sourcing network",
        "Any truck you need, through brokers we trust",
        "We work with a large network of transport brokers across India whom we have checked ourselves. So we can arrange any kind of commercial vehicle, matched to your load weight, size and route &mdash; anywhere, any time.",
        '<a class="btn btn--primary" href="#request">Request a vehicle</a>'
    ) + f"""
  <section data-reveal class="band">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>Vehicles we can arrange</h2></div>
      <div class="grid grid--2">
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M4 14h26v18H4z"/><path d="M30 20h7l5 7v5h-12"/><circle cx="13" cy="36" r="4"/><circle cx="35" cy="36" r="4"/></svg></div>
          <h3>Closed container trucks</h3>
          <p class="mb-0">Closed container trucks in different lengths, protected from rain and dust. Suitable for FMCG, food and drinks, electronics and packed industrial goods.</p>
        </article>
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M4 32V18h26v14M4 18h26"/><path d="M30 22h7l5 6v4h-12"/><circle cx="13" cy="36" r="4"/><circle cx="35" cy="36" r="4"/></svg></div>
          <h3>Open body trucks</h3>
          <p class="mb-0">Open trucks for machinery, bulk industrial material, bags and construction material.</p>
        </article>
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M2 30h30V20h10l4 6v4h-6"/><circle cx="12" cy="36" r="4"/><circle cx="24" cy="36" r="4"/><circle cx="40" cy="36" r="4"/><path d="M2 20h18v10"/></svg></div>
          <h3>Trailers and heavy carriers</h3>
          <p class="mb-0">Large trailers and heavy carriers for mining loads, ferro alloys and over-size project material.</p>
        </article>
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M6 32V20h16v12M22 24h8l6 5v3h-6"/><circle cx="14" cy="35" r="3.5"/><circle cx="32" cy="35" r="3.5"/></svg></div>
          <h3>Light commercial vehicles</h3>
          <p class="mb-0">Small trucks for local delivery, quick city-to-city runs and smaller loads.</p>
        </article>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--navy">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>How we check every vehicle</h2>
        <p>A vehicle arranged through a broker is still checked by us. Every trip goes through these four steps.</p>
      </div>
{milestones(steps)}
    </div>
  </section>

  <section data-reveal class="band band--cream">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Which vehicle suits your goods</h2>
        <p>A quick guide, so you know what to ask for.</p>
      </div>
      <div class="table-scroll">
        <table class="data stacking">
          <thead><tr><th scope="col">Cargo type</th><th scope="col">Recommended vehicle</th><th scope="col">Why it works</th></tr></thead>
          <tbody>
            <tr><th scope="row">Packaged FMCG and food</th><td data-label="Recommended vehicle">Closed container truck</td><td data-label="Why it works">Protected from rain and dust, and sealed.</td></tr>
            <tr><th scope="row">Machinery and bagged goods</th><td data-label="Recommended vehicle">Open body truck</td><td data-label="Why it works">Can be loaded from the top or the side.</td></tr>
            <tr><th scope="row">Ferro alloys and minerals</th><td data-label="Recommended vehicle">Trailer or heavy carrier</td><td data-label="Why it works">Carries very heavy loads.</td></tr>
            <tr><th scope="row">Express regional loads</th><td data-label="Recommended vehicle">Light commercial vehicle</td><td data-label="Why it works">Quick delivery on short routes.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section data-reveal class="band" id="request">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Request a vehicle on demand</h2>
        <p>Tell us the route and the load. Our team will check which vehicle is free and call you back.</p>
      </div>
{form("vehicle", "Vehicle Sourcing", "Request received. Our dispatch team is checking vehicle availability on your route.", "Request a vehicle", fields)}
    </div>
  </section>
""" + faq(VEHICLE_FAQ) + cta_band()

    return ("All-Vehicle Transport Sourcing via Verified Brokers | Haryana Road Link",
            "Source containers, open trucks, trailers, and commercial vehicles on demand across India &amp; Bhutan through Haryana Road Link's verified broker network.",
            "/vehicle-sourcing/", body, faq_schema(VEHICLE_FAQ))


# ====================================================== PACKERS & MOVERS ===
PACKERS_FAQ = [
    ("Do you provide warehouse storage if my new home or office is not ready?",
     "Yes. We can keep your goods safely in our 2,898 sq. ft. godown at Jaigaon or at our branch storage, for as long as you need."),
    ("Can I book car transport along with my household shifting?",
     "Yes. We can send the car on its own, or together with your household goods."),
    ("Which cities do you cover for packers and movers?",
     "Mumbai, Pune, Gurgaon, Delhi, West Bengal and Bhutan, and the routes connecting them across India."),
]


def packers():
    steps = [
        ("Free estimate before you shift", "Tell us what you are shifting, from where to where, and roughly which date. We give you a clear rate."),
        ("Careful packing and loading", "Our trained staff pack your household or office items properly and load them in order."),
        ("We track the vehicle", "The vehicle moves on a fixed route, and we keep you updated."),
        ("Safe unloading and handover", "Your goods reach your new home, office or storage on the agreed day."),
    ]
    cities = ["Mumbai", "Pune", "Gurgaon", "Delhi", "West Bengal", "Bhutan", "Other"]
    fields = [
        dict(name="name", label="Full name", type="text", required=True, placeholder="Your full name"),
        dict(name="phone", label="Phone number", type="tel", required=True, placeholder="10-digit mobile number"),
        dict(name="relocation_type", label="What are you shifting?", type="select", required=True,
             options=["Home shifting", "Office relocation", "Car transport", "Warehouse storage"]),
        dict(name="moving_date", label="Tentative moving date", type="date"),
        dict(name="moving_from", label="Moving from", type="select", required=True, options=cities),
        dict(name="moving_to", label="Moving to", type="select", required=True, options=cities),
    ]

    body = page_hero(
        "Packers and movers",
        "Safe, easy shifting for homes and offices",
        "Shifting your house, moving your office, sending your car, or need a safe place to keep your goods? We handle everything carefully and deliver on time in Mumbai, Pune, Gurgaon, Delhi, West Bengal and Bhutan.",
        '<a class="btn btn--primary" href="#estimate">Get a free estimate</a>'
    ) + f"""
  <section data-reveal class="band">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>What we can shift for you</h2></div>
      <div class="grid grid--2">
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M8 18 24 8l16 10v22H8z"/><path d="M18 40V26h12v14M18 26h12"/></svg></div>
          <h3>Home shifting</h3>
          <p class="mb-0">Full house shifting &mdash; careful packing, proper loading, safe travel to the new city, and unloading on time. Furniture, appliances, fragile items and personal belongings, all handled.</p>
        </article>
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M6 42V10h20v32M26 42V20h16v22"/><path d="M12 18h8M12 26h8M12 34h8M32 28h4M32 36h4"/></svg></div>
          <h3>Office relocation</h3>
          <p class="mb-0">Office shifting for desks, computers, files and furniture, planned so your work stops for as little time as possible.</p>
        </article>
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M8 32v-6l4-10h24l4 10v6"/><path d="M8 32h32v6h-6v-6M14 38v-6H8"/><circle cx="15" cy="27" r="2"/><circle cx="33" cy="27" r="2"/></svg></div>
          <h3>Car transportation</h3>
          <p class="mb-0">Your car is carried to the new city safely and on time, without being driven and adding kilometres.</p>
        </article>
        <article class="card">
          <div class="card-icon" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M6 20 24 10l18 10v20H6z"/><path d="M14 40V26h20v14M14 32h20"/></svg></div>
          <h3>Warehouse and storage</h3>
          <p class="mb-0">Clean, supervised storage for a few days or many months, at our 2,898 sq. ft. Raigaon (Jaigaon) godown and our branch storage.</p>
        </article>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--cream">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Cities we shift to and from</h2>
        <p>The routes we cover regularly, supported by our branch offices and storage.</p>
      </div>
      <div class="table-scroll">
        <table class="data stacking">
          <tbody>
            <tr><th scope="row">Gurgaon and Delhi (NCR)</th><td data-label="Gurgaon and Delhi (NCR)">Flats, office shifting and car transport, connecting Delhi-NCR with west, east and south India.</td></tr>
            <tr><th scope="row">Mumbai and Pune</th><td data-label="Mumbai and Pune">House, office and car shifting, handled by our Navi Mumbai (Kalamboli) and Pune (Wagholi) offices.</td></tr>
            <tr><th scope="row">West Bengal</th><td data-label="West Bengal">Complete shifting and storage in Jaigaon, Kolkata and nearby routes, handled from our head office and 2,898 sq. ft. godown.</td></tr>
            <tr><th scope="row">Bhutan</th><td data-label="Bhutan">Shifting and storage across the Bhutan border, which we have been handling for nearly twenty years.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--navy">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>How your shifting works</h2></div>
{milestones(steps)}
    </div>
  </section>

  <section data-reveal class="band">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>How we protect your things</h2></div>
      <div class="grid grid--2">
        <article class="card card--plain"><h3>Layered packing for safety</h3><p class="mb-0">Furniture, appliances, glassware and electronics are wrapped in layers so nothing gets scratched or damaged on the way.</p></article>
        <article class="card card--plain"><h3>Every carton labelled</h3><p class="mb-0">Every carton is labelled by room or department, so unpacking at the new place is quick and easy.</p></article>
        <article class="card card--plain"><h3>Careful car handling</h3><p class="mb-0">Your car is loaded carefully and secured properly for the journey.</p></article>
        <article class="card card--plain"><h3>Safe storage under our supervision</h3><p class="mb-0">Clean, organised storage at our 2,898 sq. ft. Jaigaon godown and branch storage.</p></article>
      </div>
    </div>
  </section>

  <section data-reveal class="band band--cream" id="estimate">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Get a free shifting estimate</h2>
        <p>No charge and no obligation. Tell us what you are shifting and where, and our coordinator will call you.</p>
      </div>
{form("packers", "Packers &amp; Movers", "Estimate request submitted. Our relocation coordinator will call you shortly.", "Get my free estimate", fields)}
    </div>
  </section>
""" + faq(PACKERS_FAQ) + cta_band()

    return ("Packers and Movers | Mumbai, Pune, Gurgaon, Delhi, West Bengal &amp; Bhutan &mdash; HRL",
            "Trusted home shifting, office relocation, car transport, and warehouse storage by Haryana Road Link across Mumbai, Pune, Gurgaon, Delhi, West Bengal &amp; Bhutan.",
            "/packers-and-movers/", body, faq_schema(PACKERS_FAQ))


# ================================================================ CONTACT ==
OFFICES = [
    ("Head office", "Jaigaon, West Bengal",
     "N.S. Road, Deokota Toll, Jaigaon, Dist. Alipurduar, West Bengal 736182",
     "N.S.+Road+Deokota+Toll+Jaigaon+Alipurduar+West+Bengal+736182"),
    ("Mumbai office", "Kalamboli, Navi Mumbai",
     "239, Riddhi Arcade, Steel Market, Kalamboli, Navi Mumbai 410218",
     "Riddhi+Arcade+Steel+Market+Kalamboli+Navi+Mumbai+410218"),
    ("Pune office", "Wagholi, Pune",
     "Flat No. 203, 2nd Floor, Jadhav Pride, Near TCI Express, BJS College, Pune&ndash;Ahmednagar Road, Wagholi, Pune 412207",
     "Jadhav+Pride+Wagholi+Pune+412207"),
    ("Bangalore office", "Madanayakanahalli, Bengaluru",
     "41, 18th Km, Tumkur Road, Near TCI Petrol Pump, Madanayakanahalli, Bengaluru 562123",
     "18th+Km+Tumkur+Road+Madanayakanahalli+Bengaluru+562123"),
]


def contact():
    cards = "\n".join(f"""        <article class="office">
          <div class="office-body">
            <h3>{name}</h3>
            <p class="where">{where}</p>
            <address>{addr}</address>
            <a class="btn btn--outline" href="https://www.google.com/maps/search/?api=1&amp;query={q}" rel="noopener">Open in Maps</a>
          </div>
          <iframe title="Map showing the {name} of Haryana Road Link" src="https://maps.google.com/maps?q={q}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        </article>""" for name, where, addr, q in OFFICES)

    fields = [
        dict(name="name", label="Your name", type="text", required=True, placeholder="Full name"),
        dict(name="phone", label="Phone number", type="tel", required=True, placeholder="10-digit mobile number"),
        dict(name="email", label="Email address", type="email", placeholder="name@example.com"),
        dict(name="inquiry_type", label="What is your enquiry about?", type="select", required=True,
             options=["Corporate contract", "Vehicle sourcing", "Packers and movers", "General enquiry"]),
        dict(name="message", label="Your message", type="textarea", required=True, full=True,
             placeholder="Tell us what you need to move, and from where to where."),
    ]

    body = page_hero(
        "Contact Haryana Road Link",
        "Four offices, one team",
        "Call us, email us, or fill the form and we will call you back. Our Jaigaon head office looks after all the branches."
    ) + f"""
  <section data-reveal class="band band--tight band--cream">
    <div class="wrap">
      <div class="grid grid--2">
        <div>
          <h2>Talk to us directly</h2>
          <div class="contact-line">
            <a href="tel:{PHONE1_TEL}">{PHONE1_HUMAN}</a>
            <a href="tel:{PHONE2_TEL}">{PHONE2_HUMAN}</a>
          </div>
          <p><a href="mailto:{EMAIL}">{EMAIL}</a><br>
             <a href="https://www.instagram.com/haryanaroadlink/" rel="noopener">Instagram @haryanaroadlink</a></p>
          <p class="note">GSTIN: {GSTIN}</p>
        </div>
        <div>
          <h2>Office hours</h2>
          <p>Our branch offices work through the week. If a load is urgent, our main numbers are always reachable.</p>
          <p class="note">If you need a vehicle urgently, please call. It is faster than the form.</p>
        </div>
      </div>
    </div>
  </section>

  <section data-reveal class="band">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head">
        <h2>Our branch network</h2>
        <p>Please use the numbers above for any branch.</p>
      </div>
      <div class="grid grid--2">
{cards}
      </div>
    </div>
  </section>

  <section data-reveal class="band band--cream" id="enquiry">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>Send us a message</h2></div>
{form("contact", "General Contact", "Message sent. You can also reach us directly at " + PHONE1_HUMAN + " or " + PHONE2_HUMAN + ".", "Send message", fields)}
    </div>
  </section>
"""
    return ("Contact Haryana Road Link | Offices in Jaigaon, Mumbai, Pune &amp; Bengaluru",
            "Contact Haryana Road Link. Four offices across Jaigaon, Navi Mumbai, Pune and Bengaluru. Call +91 92536 37020 or send us your transport enquiry.",
            "/contact/", body, "")


# ================================================================= LEGAL ===
def privacy():
    body = page_hero("", "Privacy policy",
                     "How Haryana Road Link handles the details you send us.") + f"""
  <section data-reveal class="band">
    <div class="wrap">
      <h2>What we collect</h2>
      <p>When you submit an enquiry through this website, we collect only the details you choose to enter: your name, company name, phone number, email address, the route or locations involved, and any notes you add.</p>

      <h2>Why we collect it</h2>
      <p>These details are used solely to prepare transport quotes and to coordinate logistics or relocation services for you. We do not sell, rent or trade your information to third parties.</p>

      <h2>Who sees it</h2>
      <p>Enquiry details reach our operations team at {EMAIL} and are recorded in our internal enquiry register so your request is not missed. Where fulfilling your request requires it, relevant details such as pickup and delivery locations are shared with the verified transport partner handling your consignment.</p>

      <h2>How long we keep it</h2>
      <p>Enquiry records are retained for the period needed to serve you and to meet statutory and tax obligations under Indian law.</p>

      <h2>Your choices</h2>
      <p>You may ask us to correct or delete your enquiry details at any time by writing to {EMAIL} or calling {PHONE1_HUMAN}.</p>

      <h2>Contact</h2>
      <p>Haryana Road Link, N.S. Road, Deokota Toll, Jaigaon, Dist. Alipurduar, West Bengal 736182. GSTIN: {GSTIN}.</p>
    </div>
  </section>
"""
    return ("Privacy Policy | Haryana Road Link", "How Haryana Road Link collects and uses the enquiry details you submit through this website.",
            "/privacy-policy/", body, "")


def terms():
    body = page_hero("", "Terms and conditions",
                     "The terms on which this website is made available.") + f"""
  <section data-reveal class="band">
    <div class="wrap">
      <h2>About this website</h2>
      <p>This website is operated by Haryana Road Link (GSTIN: {GSTIN}), with its head office at N.S. Road, Deokota Toll, Jaigaon, Dist. Alipurduar, West Bengal 736182.</p>

      <h2>Information on this site</h2>
      <p>Service descriptions, coverage areas and capabilities described here are provided for general information. They do not themselves constitute a binding offer. Rates, transit times and vehicle availability are confirmed in writing for each consignment or contract.</p>

      <h2>Quotes and enquiries</h2>
      <p>Submitting an enquiry does not create a contract. A booking is confirmed only once our team has acknowledged it and the commercial terms have been agreed between both parties.</p>

      <h2>Transport services</h2>
      <p>Transport services are arranged through our network of verified transport brokers and partners. The terms applicable to any individual consignment, including liability, are those recorded on the consignment note or lorry receipt and in any signed contract between you and Haryana Road Link.</p>

      <h2>Third-party links</h2>
      <p>This site links to third-party services such as Google Maps. We are not responsible for the content or practices of those services.</p>

      <h2>Governing law</h2>
      <p>These terms are governed by the laws of India, and the courts at Alipurduar, West Bengal shall have jurisdiction.</p>

      <h2>Contact</h2>
      <p>Questions about these terms may be sent to {EMAIL} or raised on {PHONE1_HUMAN}.</p>
    </div>
  </section>
"""
    return ("Terms &amp; Conditions | Haryana Road Link", "Terms and conditions for using the Haryana Road Link website.",
            "/terms/", body, "")


def notfound():
    body = page_hero("", "We could not find that page",
                     "The link may be out of date, or the address may have a typo.") + """
  <section data-reveal class="band">
    <div class="wrap">
      <h2>Try one of these instead</h2>
      <div class="grid grid--3">
        <a class="card-link" href="/corporate-contracts/"><article class="card"><h3>Corporate contracts</h3><p class="mb-0">Contract transport, Full Truck Load and bulk cargo for enterprises.</p></article></a>
        <a class="card-link" href="/vehicle-sourcing/"><article class="card"><h3>Vehicle sourcing</h3><p class="mb-0">Containers, open trucks, trailers and light commercial vehicles on demand.</p></article></a>
        <a class="card-link" href="/packers-and-movers/"><article class="card"><h3>Packers &amp; movers</h3><p class="mb-0">Home shifting, office relocation, car transport and storage.</p></article></a>
      </div>
    </div>
  </section>
"""
    return ("Page not found | Haryana Road Link", "The page you are looking for could not be found.",
            "/404.html", body, "")
