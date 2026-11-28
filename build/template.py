"""Shared chrome for every Haryana Road Link page."""

PHONE1_HUMAN = "+91 92536 37020"
PHONE2_HUMAN = "+91 97334 46629"
PHONE1_TEL = "+919253637020"
PHONE2_TEL = "+919733446629"
EMAIL = "haryanaroadlink@gmail.com"
GSTIN = "19BFSPS6342K1ZJ"
SITE = "https://haryanaroadlink.com"

# Decides light/dark before the first paint, so there is no flash of the
# wrong theme. Kept as a constant because its braces would break an f-string.
BOOT = (
    '<script>(function(){document.documentElement.className+=" js";'
    'var m=null;try{m=localStorage.getItem("hrl-mode");}catch(e){}'
    'if(!m)m=window.matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";'
    'document.documentElement.setAttribute("data-mode",m);})();</script>'
)


NAV = [
    ("/",                     "Home"),
    ("/about/",               "About Us"),
    ("/corporate-contracts/", "Corporate Bulk"),
    ("/vehicle-sourcing/",    "Vehicle Sourcing"),
    ("/packers-and-movers/",  "Packers &amp; Movers"),
    ("/contact/",             "Contact Us"),
]

SCHEMA = """{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Haryana Road Link",
  "alternateName": "HRL",
  "foundingDate": "2007",
  "email": "haryanaroadlink@gmail.com",
  "telephone": "+91-9253637020",
  "sameAs": ["https://www.instagram.com/haryanaroadlink/"],
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "N.S. Road, Deokota Toll, Jaigaon",
    "addressLocality": "Alipurduar",
    "addressRegion": "West Bengal",
    "postalCode": "736182",
    "addressCountry": "IN"
  }
}"""


def head(title, description, path, extra_schema=""):
    canonical = SITE + path
    schema_blocks = f'<script type="application/ld+json">\n{SCHEMA}\n</script>'
    if extra_schema:
        schema_blocks += f'\n<script type="application/ld+json">\n{extra_schema}\n</script>'
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0D1B2A">
<meta name="format-detection" content="telephone=no">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/assets/favicon-64.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/favicon-64.png">

<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og-image-1200x630.jpg">
<meta name="twitter:card" content="summary_large_image">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@500;600;700&family=Mukta:wght@400;500;600;700&display=swap" rel="stylesheet">
{BOOT}
<link rel="stylesheet" href="/styles.css">
<style>@media (max-width: 760px){{ .hero::before {{ background-image: url("/assets/hrl-emblem-360.webp"); }} }}</style>

{schema_blocks}
</head>
<body class="is-loading">
<div id="loader" role="status" aria-live="polite">
  <img class="loader-mark" src="/assets/hrl-emblem-360.webp" alt="" width="116" height="116">
  <div class="loader-road" aria-hidden="true">
    <span class="loader-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span>
  </div>
  <p class="loader-text">Driving trust across every mile</p>
  <span class="vh">Loading Haryana Road Link</span>
</div>
<a class="skip-link" href="#main">Skip to main content</a>
"""


def header(current):
    links = "\n".join(
        f'      <a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/">
      <img src="/assets/hrl-logo.webp" alt="Haryana Road Link logo" width="66" height="44" decoding="async">
      <span class="brand-name">Haryana Road Link<span>Driving trust across every mile</span></span>
    </a>
    <nav class="nav" id="primary-nav" aria-label="Main">
{links}
      <a class="nav-call" href="tel:{PHONE1_TEL}">Call {PHONE1_HUMAN}</a>
    </nav>
    <button class="mode-toggle" type="button" aria-pressed="false" aria-label="Switch to dark mode">
      <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M2.5 12h2M19.5 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/></svg>
      <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8.2 8.2 0 0 1 9.5 4a8.3 8.3 0 1 0 10.5 10.5z"/></svg>
    </button>
    <a class="btn btn--primary header-cta" href="/contact/">Get a quote</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      Menu
    </button>
  </div>
</header>

<main id="main">
"""



PHONE_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true">'
              '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>')


def footer():
    return f"""
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="/assets/hrl-logo.webp" alt="Haryana Road Link logo" width="86" height="58">
        <p class="tagline">Driving trust across every mile</p>
        <p class="footer-gst">GSTIN: {GSTIN}</p>
      </div>
      <div>
        <h3>Services</h3>
        <ul>
          <li><a href="/corporate-contracts/">Corporate contracts</a></li>
          <li><a href="/vehicle-sourcing/">Vehicle sourcing</a></li>
          <li><a href="/packers-and-movers/">Packers &amp; movers</a></li>
        </ul>
      </div>
      <div>
        <h3>Company</h3>
        <ul>
          <li><a href="/about/">About us</a></li>
          <li><a href="/about/#clients">Major clientele</a></li>
          <li><a href="/contact/">Branch network</a></li>
          <li><a href="/privacy-policy/">Privacy policy</a></li>
          <li><a href="/terms/">Terms &amp; conditions</a></li>
        </ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="tel:{PHONE1_TEL}">{PHONE1_HUMAN}</a></li>
          <li><a href="tel:{PHONE2_TEL}">{PHONE2_HUMAN}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="https://www.instagram.com/haryanaroadlink/" rel="noopener">Instagram @haryanaroadlink</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 Haryana Road Link. All rights reserved.</span>
      <span>Head office: N.S. Road, Deokota Toll, Jaigaon, Dist. Alipurduar, West Bengal 736182</span>
    </div>
  </div>
</footer>

<div class="mobile-bar">
  <a class="call" href="tel:{PHONE1_TEL}">{PHONE_ICON} Call {PHONE1_HUMAN}</a>
</div>

<script src="/script.js"></script>
</body>
</html>
"""


def cta_band(heading="Need to move goods or shift your home?",
             text="Call us directly, or send your details and we will call you back."):
    return f"""
  <section data-reveal class="band cta-band">
    <div class="wrap">
      <h2>{heading}</h2>
      <p>{text}</p>
      <div class="btn-row">
        <a class="btn btn--primary" href="tel:{PHONE1_TEL}">Call {PHONE1_HUMAN}</a>
        <a class="btn btn--outline" href="/contact/">Contact our team</a>
      </div>
    </div>
  </section>
"""


def page_hero(eyebrow, h1, lead, buttons=""):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    btns = f'<div class="btn-row">{buttons}</div>' if buttons else ""
    return f"""
  <section data-reveal class="page-hero">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      {eb}
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      {btns}
    </div>
  </section>
"""


def faq(items):
    rows = "\n".join(
        f"""      <details>
        <summary>{q}</summary>
        <div class="faq-body"><p>{a}</p></div>
      </details>""" for q, a in items)
    return f"""
  <section data-reveal class="band band--tight">
    <div class="wrap">
      <div class="corridor" aria-hidden="true"><span class="corridor-truck"><svg viewBox="0 0 64 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 22V6h30v16"/><path d="M32 11h12l8 8v3h-6"/><circle cx="14" cy="23" r="4" fill="currentColor" stroke="none"/><circle cx="44" cy="23" r="4" fill="currentColor" stroke="none"/><path d="M18 23h22"/></svg></span></div>
      <div class="section-head"><h2>Common questions</h2></div>
      <div class="faq">
{rows}
      </div>
    </div>
  </section>
"""


def faq_schema(items):
    import json
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q.replace("&amp;", "&"),
             "acceptedAnswer": {"@type": "Answer", "text": a.replace("&amp;", "&")}}
            for q, a in items
        ]
    }, indent=2)


def milestones(steps):
    rows = "\n".join(
        f"""        <li class="milestone">
          <b>{i:02d}</b>
          <h3>{title}</h3>
          <p>{body}</p>
        </li>""" for i, (title, body) in enumerate(steps, 1))
    return f"""      <ol class="milestones">
{rows}
      </ol>"""


def form(form_id, label, thanks, submit_label, fields, intro=""):
    """fields: list of dicts with name,label,type,required,options,placeholder,full"""
    out = []
    for f in fields:
        fid = f"{form_id}-{f['name']}"
        req = ' required' if f.get("required") else ""
        star = ' <span class="req" aria-hidden="true">*</span>' if f.get("required") else ""
        full = " field--full" if f.get("full") else ""
        ph = f' placeholder="{f["placeholder"]}"' if f.get("placeholder") else ""
        if f["type"] == "select":
            opts = "\n".join(f'            <option value="{o}">{o}</option>' for o in f["options"])
            control = (f'<select id="{fid}" name="{f["name"]}"{req}>\n'
                       f'            <option value="">Please choose…</option>\n{opts}\n          </select>')
        elif f["type"] == "textarea":
            control = f'<textarea id="{fid}" name="{f["name"]}"{req}{ph}></textarea>'
        else:
            control = f'<input id="{fid}" name="{f["name"]}" type="{f["type"]}"{req}{ph}>'
        out.append(f"""        <div class="field{full}">
          <label for="{fid}">{f["label"]}{star}</label>
          {control}
          <span class="error" role="alert" aria-live="polite"></span>
        </div>""")
    body = "\n".join(out)
    intro_html = f"<p>{intro}</p>" if intro else ""
    return f"""      <div class="form-shell">
        {intro_html}
        <form data-form="{form_id}" data-label="{label}" data-thanks="{thanks}" novalidate>
          <div class="hp" aria-hidden="true">
            <label for="{form_id}-company-url">Leave this empty</label>
            <input class="hp-input" id="{form_id}-company-url" name="company_url" type="text" tabindex="-1" autocomplete="off">
          </div>
          <div class="form-grid">
{body}
          </div>
          <div class="form-actions">
            <button class="btn btn--primary" type="submit">{submit_label}</button>
          </div>
          <div class="form-status" role="status" aria-live="polite"></div>
          <div class="form-alt">
            <p>Do not want to fill the form? The email button carries whatever you have typed above, so nothing is lost.</p>
            <div class="btn-row">
              <a class="btn btn--primary" data-mail href="mailto:{EMAIL}">Send by email instead</a>
              <a class="btn btn--outline" href="tel:{PHONE1_TEL}">{PHONE_ICON} Call {PHONE1_HUMAN}</a>
            </div>
          </div>
        </form>
      </div>"""
