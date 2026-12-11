/**
 * Solar Assist – Lead Register (Google Apps Script)
 *
 * Receives form submissions from solarassist.in and saves each one as a row
 * in this Google Sheet:
 *   - "Service Leads"   ← Book a Service form (Contact page)
 *   - "Installer Leads" ← Partner enquiry form (For Installers page)
 *
 * Setup (once): see README.md in this folder.
 */

// Email address that gets an alert for every new lead. Leave '' for no emails.
const NOTIFY_EMAIL = 'solarassist25@gmail.com';

const STATUS_OPTIONS = ['New', 'Contacted', 'Visit Scheduled', 'Done', 'Not Interested'];

const SHEETS = {
  service: {
    name: 'Service Leads',
    headers: ['Received', 'Status', 'Name', 'Phone', 'Customer Type', 'District', 'Town / Area',
              'Service', 'Inverter Brand', 'System Size (kW)', 'Details', 'Page', 'Notes'],
    row: d => [d.name, d.phone, d.customerType, d.district, d.town,
               d.service, d.brand, d.size, d.message, d.page, ''],
    subject: d => 'New service lead: ' + (d.name || '') + ' – ' + (d.town || '') + ', ' + (d.district || ''),
  },
  installer: {
    name: 'Installer Leads',
    headers: ['Received', 'Status', 'Company', 'Contact Name', 'Phone', 'Districts', 'Approx. Sites',
              'Inverter Brands', 'Preferred Arrangement', 'Needs', 'Page', 'Notes'],
    row: d => [d.company, d.contactName, d.phone, d.districts, d.siteCount,
               d.brands, d.arrangement, d.message, d.page, ''],
    subject: d => 'New installer enquiry: ' + (d.company || '') + ' (' + (d.districts || '') + ')',
  },
};

/** Run this once from the editor (Run ▶ setup) to create the tabs and approve access. */
function setup() {
  Object.keys(SHEETS).forEach(key => getSheet_(key));
  const first = SpreadsheetApp.getActive().getSheets()[0];
  if (first.getName() === 'Sheet1' && first.getLastRow() === 0) {
    SpreadsheetApp.getActive().deleteSheet(first);
  }
}

/** Website posts here. */
function doPost(e) {
  let data;
  try {
    data = JSON.parse((e && e.postData && e.postData.contents) || '{}');
  } catch (err) {
    return reply_('bad json');
  }

  const cfg = SHEETS[data.type];
  if (!cfg) return reply_('unknown type');
  if (data.website) return reply_('ok');          // spam trap filled in by a bot
  if (!data.phone) return reply_('missing phone');

  // Trim and limit the length of every field
  Object.keys(data).forEach(k => {
    data[k] = String(data[k] == null ? '' : data[k]).trim().slice(0, 1000);
  });
  const values = cfg.row(data).map(v => (v == null ? '' : v));
  // In the sheet, stop anything being read as a formula (also keeps +91 numbers as text)
  const cells = values.map(v => (/^[=+\-@]/.test(v) ? "'" + v : v));

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sheet = getSheet_(data.type);
    sheet.appendRow([new Date(), 'New'].concat(cells));
  } finally {
    lock.releaseLock();
  }

  if (NOTIFY_EMAIL) {
    try {
      const body = cfg.headers.slice(2, -1)
        .map((h, i) => h + ': ' + (values[i] || '-'))
        .join('\n');
      MailApp.sendEmail(NOTIFY_EMAIL, cfg.subject(data),
        body + '\n\nOpen the lead register: ' + SpreadsheetApp.getActive().getUrl());
    } catch (err) {
      console.error('Email failed: ' + err);
    }
  }

  return reply_('ok');
}

/** Opening the web-app link in a browser shows this – handy to check it is live. */
function doGet() {
  return reply_('Solar Assist lead register is running.');
}

function getSheet_(key) {
  const cfg = SHEETS[key];
  const ss = SpreadsheetApp.getActive();
  let sheet = ss.getSheetByName(cfg.name);
  if (!sheet) {
    sheet = ss.insertSheet(cfg.name);
    sheet.appendRow(cfg.headers);
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, cfg.headers.length)
      .setFontWeight('bold').setBackground('#1B5E20').setFontColor('#FFFFFF');
    sheet.getRange('A:A').setNumberFormat('dd-mmm-yyyy hh:mm');
    sheet.getRange('B2:B').setDataValidation(
      SpreadsheetApp.newDataValidation().requireValueInList(STATUS_OPTIONS, true).build());
    sheet.setColumnWidth(1, 140);
  }
  return sheet;
}

function reply_(text) {
  return ContentService.createTextOutput(text).setMimeType(ContentService.MimeType.TEXT);
}
