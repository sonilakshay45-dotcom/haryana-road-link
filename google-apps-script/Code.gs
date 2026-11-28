/**
 * Haryana Road Link — website enquiry handler
 * ---------------------------------------------------------------------------
 * Receives form submissions from the website, writes each one as a row in this
 * spreadsheet (one tab per form type), and emails the operations team.
 *
 * SETUP — about five minutes, once:
 *   1. Go to sheets.new and create a blank spreadsheet.
 *      Name it something like "HRL Website Enquiries".
 *   2. In that spreadsheet: Extensions -> Apps Script.
 *   3. Delete whatever is in the editor and paste this entire file in.
 *   4. Add any extra addresses to NOTIFY_EMAILS below.
 *   5. Click Deploy -> New deployment.
 *        Type:          Web app
 *        Description:   HRL website forms
 *        Execute as:    Me
 *        Who has access: Anyone            <-- important, must be "Anyone"
 *   6. Click Deploy. Google will ask you to authorise it; approve.
 *      (You will see "Google hasn't verified this app" — click Advanced,
 *       then "Go to ... (unsafe)". It is your own script.)
 *   7. Copy the Web app URL it gives you. It ends in /exec.
 *   8. Open script.js on the website and paste that URL into
 *      HRL.sheetEndpoint at the top of the file.
 *
 * Afterwards: File -> Download -> Microsoft Excel (.xlsx) gives the admin a
 * spreadsheet any time. Nothing else needs maintaining.
 * ---------------------------------------------------------------------------
 */

/* Everyone who should be emailed when an enquiry arrives.
   Add or remove addresses here — separate them with commas.
   Worth having at least two, so no enquiry depends on one inbox. */
var NOTIFY_EMAILS = [
  "haryanaroadlink@gmail.com"
  // , "second.person@example.com"
];

/* Which tab each form writes to, and the columns it keeps, in order. */
var FORMS = {
  corporate: {
    tab: "Corporate Quotes",
    subject: "[Corporate Quote]",
    columns: ["company", "contact_person", "phone", "email", "route",
              "cargo", "contract_type", "notes"],
    headings: ["Company", "Contact person", "Phone", "Email",
               "Origin & destination", "Cargo type", "Contract type", "Notes"]
  },
  vehicle: {
    tab: "Vehicle Requests",
    subject: "[Vehicle Sourcing]",
    columns: ["name", "phone", "route", "vehicle_type", "weight_date"],
    headings: ["Name / company", "Phone", "Pickup & drop", "Vehicle type",
               "Weight & date"]
  },
  packers: {
    tab: "Shifting Estimates",
    subject: "[Packers & Movers]",
    columns: ["name", "phone", "relocation_type", "moving_from", "moving_to",
              "moving_date"],
    headings: ["Name", "Phone", "Relocation type", "Moving from", "Moving to",
               "Moving date"]
  },
  contact: {
    tab: "General Enquiries",
    subject: "[General Contact]",
    columns: ["name", "phone", "email", "inquiry_type", "message"],
    headings: ["Name", "Phone", "Email", "Enquiry type", "Message"]
  }
};


function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);

    /* Spam guard: the website's hidden field must be empty. */
    if (data.company_url) {
      return respond({ status: "ignored" });
    }

    var config = FORMS[data.formType];
    if (!config) {
      return respond({ status: "error", message: "Unknown form type." });
    }

    var sheet = getSheet(config);
    var timestamp = new Date();

    var row = [timestamp];
    config.columns.forEach(function (key) {
      row.push(data[key] || "");
    });
    row.push(data.page || "");
    sheet.appendRow(row);

    sendNotification(config, data, timestamp);

    return respond({ status: "ok" });

  } catch (err) {
    /* Never lose an enquiry silently — tell the team something arrived. */
    try {
      MailApp.sendEmail(NOTIFY_EMAILS.join(","),
        "[Website] An enquiry could not be recorded",
        "An enquiry reached the website but could not be written to the sheet.\n\n" +
        "Error: " + err + "\n\nRaw submission:\n" +
        (e && e.postData ? e.postData.contents : "(empty)"));
    } catch (ignored) {}
    return respond({ status: "error" });
  }
}


function doGet() {
  return respond({ status: "ok", message: "Haryana Road Link enquiry endpoint." });
}


/* Returns the tab for this form, creating it with headings the first time. */
function getSheet(config) {
  var book = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = book.getSheetByName(config.tab);

  if (!sheet) {
    sheet = book.insertSheet(config.tab);
    var headings = ["Received"].concat(config.headings).concat(["Page"]);
    sheet.appendRow(headings);

    var header = sheet.getRange(1, 1, 1, headings.length);
    header.setFontWeight("bold")
          .setBackground("#0D1B2A")
          .setFontColor("#FFFFFF");
    sheet.setFrozenRows(1);
    sheet.setColumnWidth(1, 150);
    for (var i = 2; i <= headings.length; i++) {
      sheet.setColumnWidth(i, 190);
    }
  }
  return sheet;
}


/* Emails the operations team with the subject prefix the brief specifies. */
function sendNotification(config, data, timestamp) {
  var lines = [];
  config.columns.forEach(function (key, i) {
    if (data[key]) {
      lines.push(config.headings[i] + ": " + data[key]);
    }
  });

  var phone = data.phone || "";
  var body =
    "A new enquiry arrived through the Haryana Road Link website.\n\n" +
    lines.join("\n") + "\n\n" +
    "Received: " + Utilities.formatDate(timestamp, "Asia/Kolkata",
                                        "d MMM yyyy, h:mm a") + "\n" +
    "Page: " + (data.page || "—") + "\n\n" +
    (phone ? "Call back: " + phone + "\n\n" : "") +
    "This enquiry has also been saved to the \"" + config.tab + "\" tab of the " +
    "enquiries spreadsheet.";

  MailApp.sendEmail({
    to: NOTIFY_EMAILS.join(","),
    subject: config.subject + " " + (data.company || data.name || "New enquiry"),
    body: body,
    replyTo: data.email || undefined
  });
}


function respond(payload) {
  return ContentService
    .createTextOutput(JSON.stringify(payload))
    .setMimeType(ContentService.MimeType.JSON);
}
