# Lead register setup (Google Sheet)

Every form submission on solarassist.in is saved as a row in a Google Sheet you own,
then WhatsApp opens as before. Takes about 10 minutes, once.

## 1. Create the sheet and paste the script

1. Go to <https://sheets.new> (signed in to the Google account that should own the leads).
2. Name the sheet **Solar Assist – Lead Register**.
3. Menu **Extensions → Apps Script**.
4. Delete everything in `Code.gs`, paste the whole contents of `tools/lead-register/Code.gs`, click **Save** (disk icon).
5. Optional: change `NOTIFY_EMAIL` at the top (or set it to `''` for no email alerts).

## 2. Create the tabs and approve access

1. In the toolbar, choose the function **setup** and click **Run**.
2. Google asks for permission → **Review permissions** → choose your account →
   "Google hasn't verified this app" → **Advanced** → **Go to … (unsafe)** → **Allow**.
   (This is your own script; the warning appears for every personal script.)
3. Back in the sheet you'll see two tabs: **Service Leads** and **Installer Leads**.

## 3. Publish it as a web app

1. **Deploy → New deployment** → gear icon → **Web app**.
2. Description: `Lead register`.
   Execute as: **Me**. Who has access: **Anyone**.
3. Click **Deploy**, then copy the **Web app URL** (ends in `/exec`).
4. Send that URL to Claude, which adds it to `js/script.js` (`LEAD_ENDPOINT`).

"Anyone" only means the website can send new rows to it. Nobody can read the sheet
through this link; the sheet itself stays private to you.

## Using the register

- **Status** column: New → Contacted → Visit Scheduled → Done / Not Interested (dropdown).
- **Notes** column: anything you like (quote given, technician, etc.).
- Filter or sort with **Data → Create a filter**.

## If you change the script later

**Deploy → Manage deployments → Edit (pencil) → Version: New version → Deploy.**
The URL stays the same, so the website needs no change.
