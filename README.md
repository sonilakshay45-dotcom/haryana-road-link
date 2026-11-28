# Haryana Road Link — website

Static site. No build step needed to deploy; the HTML is already generated.

## Structure

```
index.html                  Home
about/                      About & 22-client directory
corporate-contracts/        B2B contracts + quote form
vehicle-sourcing/           Broker network + vehicle request form
packers-and-movers/         Relocation + free estimate form
contact/                    4 offices, maps, general enquiry form
privacy-policy/  terms/     Legal
404.html  robots.txt  sitemap.xml
styles.css                  Design system (all tokens at the top)
script.js                   Nav, validation, form submission, WhatsApp/mailto
assets/                     Logo, emblem, director photo, OG image
build/                      Page generator (see below)
google-apps-script/Code.gs  The Google Sheets backend
```

## Connecting the enquiry forms

Follow the setup comment at the top of `google-apps-script/Code.gs`.
It takes about five minutes. When you have the Web app URL, paste it into
`script.js`:

```js
var HRL = {
  sheetEndpoint: "https://script.google.com/macros/s/.../exec",
  ...
```

Until that is filled in, the forms tell visitors to use the WhatsApp or email
buttons instead — those work with no setup at all.

Enquiries land in four tabs of one spreadsheet, and the team is emailed with
the subject prefixes from the brief. To get an Excel file at any time:
**File → Download → Microsoft Excel (.xlsx)**.

## Editing content

Small text changes: edit the HTML directly.

Changes to the header, footer, or anything repeated across pages: edit
`build/template.py` or `build/pages.py`, then run:

```bash
cd build && python3 build.py
```

That regenerates every page except the home page, keeping the chrome identical.

## Deploying

Any static host works. The folder-per-page structure gives clean URLs
(`/about/` rather than `/about.html`) with no server config.

- **Vercel** — drag the folder onto vercel.com/new, or `vercel --prod`
- **Netlify** — drag the folder onto app.netlify.com/drop
- **GitHub Pages** — push and enable Pages on the repo

## Still to do

- Real HRL photographs (trucks, Jaigaon warehouse, packing crew, branch
  offices). Drop them into `assets/` and place them using the `.photo-slot`
  class as a guide.
- Client logos, once the clients give written permission.
- A tagline-free logo file. The current logo reads "Fleet Owner & Transport
  Contractor", which contradicts the brief's rule against implying an owned
  fleet. It has been softened out of the hero watermark only; the header and
  footer still show it.
