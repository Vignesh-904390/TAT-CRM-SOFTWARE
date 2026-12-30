# Travel Anchor CRM — Complete Employee/Admin Upgrade

## Project structure
- `app.py` — consolidated Python application. All 44 Python modules are included as readable multiline source in this one file. There are no separate `.py` files.
- `templates/` — one HTML/Jinja file per page, including `dashboard.html`, `employee_dashboard.html`, `notification.html`, `team_message.html`, `packages.html`, `package_form.html`, `customers.html`, `leads_phase2.html`, `visas.html`, and document pages.
- `static/logo.png` — central Travel Anchor logo.
- `static/uploads/` — package images, brochures and uploaded CRM assets.
- `travel_crm.db` — existing SQLite database.
- `reference_templates/` — supplied quotation and service-voucher references.

## Employee workspace
- Employee dashboard separates today's activity from overall pipeline figures.
- Dashboard filters: all time, today, last 7 days and this month; plus lead stage.
- Counts for New, Contacted, Follow-ups, Quotation Sent and Confirmed.
- Trend line and doughnut chart.
- Top-right Logout action remains available.
- Employees can add customers one at a time or upload an Excel file. Each new customer is also added to Lead Management.
- Employee-created customer uploads create a single count summary notification for administrators.
- Employees cannot access billing, invoice, supplier, payment or expense administration routes.

## Administrator workspace
- Admin dashboard includes today and overall counts, period/status filters, lead charts, employee performance and pending Excel batches.
- Excel lead upload creates a pending batch only. No lead is assigned at upload time.
- Leads are assigned only when the administrator presses `Distribute Leads`.
- Each employee receives one summary notification with their assigned count; the administrator receives a distribution-completed notification.
- Customer records added by employees are visible in Lead Management.

## Notifications and messages
- Dedicated `notification.html` page for CRM alerts.
- Dedicated `team_message.html` page for messages to one employee, one administrator, or the entire team.
- Message recipients can mark messages as read and reply by sending a new message.
- Timestamps use Asia/Kolkata local time.

## Tour packages and visas
- Admin can add, edit and delete tour packages.
- Each package accepts up to three images and PDF/image brochure uploads.
- Package cards include image viewing, brochure opening and download links.
- Admin can add, edit and delete visa records with country, adult/child price, required documents and processing time.

## Visual design and scrolling
- Updated premium midnight-navy, antique-gold and warm-ivory palette.
- Improved card, button, form and chart styling with subtle animations.
- Sidebar navigation has its own vertical scroll when the list is longer than the viewport.
- Main page uses normal document scrolling; tables have independent horizontal scrolling.

## Existing functions retained
- Existing lead management, customer workflows, employee access controls, PDF document generation, centered Travel Anchor PDF headers, logo path, PDF-only document downloads, and existing database records are retained.

## Installation
1. Stop the running server with `CTRL+C`.
2. Back up your existing `travel_crm.db`.
3. Extract this ZIP into a new folder.
4. Run `pip install -r requirements.txt`.
5. Run `python app.py`.
6. Open `http://127.0.0.1:5000`.

Do not copy only `app.py`; keep `templates/`, `static/`, `requirements.txt`, and the database alongside it.

## December 2026 CRM workflow update

This build adds the requested lead pipeline and reminder workflow while retaining the existing SQLite database and CRM modules.

### Lead stages

`New` → `Contacted` → `Quotation Need` → `Quotation Sent` → `Follow-up 1` → `Follow-up 2` → `Confirmed` / `Lost`.

- Employee and admin lead tables include a Country field. Excel lead import accepts `Country`, `Country Name`, or `Destination Country` as a column heading.
- Admin dashboard displays every stage count overall and per employee, plus confirmed-lead counts grouped by country and employee.
- Confirming a lead records the confirmation date (defaults to today if not supplied) and creates an admin notification containing employee name/ID and lead details.
- Follow-up 1 and Follow-up 2 require their respective dates and create dated follow-up records. The due date generates an employee in-app reminder. Moving to a later stage closes earlier pending follow-up records.
- Leads in `Quotation Need` receive an in-app reminder every 3 hours. The notification provides **Quotation Sent** and **Not Now** actions. `Not Now` restarts the 3-hour reminder interval.
- Leads in `Quotation Sent` receive one in-app response reminder after 24 hours.
- The employee navigation no longer displays Bookings; the admin navigation retains it.
- Quotation Hotel Details are rendered one entered line per row/paragraph in generated Word/PDF documents.

### Setup / upgrade

1. Back up `travel_crm.db` before upgrading.
2. Install dependencies: `pip install -r requirements.txt` (includes APScheduler for background reminders).
3. Start the application using the existing deployment command (`python app.py`).
4. On startup, the application creates the added columns in the existing SQLite database without dropping existing tables or records.

**Reminder process note:** the in-process reminder scheduler is intended to run with one application process/worker. The reminders are in-app notifications; WhatsApp/email delivery still requires a separately configured messaging/email provider.

## December 10, 2026 — confirmed leads and live desktop alerts

- Added a dedicated **Confirmed** sidebar section. Admin users see all confirmed leads; employees see only their own assigned confirmed leads. The list includes lead reference, customer, mobile, destination, country, employee and confirmation date.
- Added CRM-wide notification polling while an authenticated CRM page is open. New alerts appear as floating in-app popups regardless of which CRM page is currently open.
- Added the **Enable alerts** control. After the user clicks it, the browser can request desktop notification permission and enable a two-tone alert sound using the browser audio engine.
- Browser desktop notifications and sound require the user to enable them and keep the CRM open in a supported browser. This is not a server push service worker, so alerts are not guaranteed after the browser is fully closed or the computer is asleep. HTTPS (or localhost) is required by browsers for desktop notification permission.

## Rich text formatting in travel documents

The quotation, service voucher and invoice editor now provides Word-style formatting controls for multiline content fields: bold, italic, underline, strikethrough, font size, text color, highlight color, bulleted/numbered lists, uppercase/lowercase for selected text, and clear formatting. Formatting is saved with the document and carried into the generated PDF and public share preview. Rich text is sanitized before it is stored/rendered; install the updated dependencies with `pip install -r requirements.txt` (includes Bleach for safe formatting support).


## Google Drive live synchronisation (December 2026)

- After every successful SQLAlchemy database commit, changed CRM records are mirrored to individual JSON files in the matching Google Drive category folder. This includes lead status changes, customers, bookings, quotations, service vouchers, invoices, payments, expenses, suppliers, visas, packages, employees, messages and activity records.
- A saved or edited TravelDocument (quotation, voucher or invoice document) also uploads its generated branded PDF to the same category folder.
- Package image and brochure files are copied to the package/brochure Drive folder on package save/edit.
- Existing Drive record files are updated by stable CRM model + record ID filenames, rather than creating a new JSON file for each edit.
- The Admin sidebar includes **Google Drive Sync**. **Back up all CRM data now** refreshes record files and uploads a consistent SQLite database snapshot.
- A daily full backup is scheduled for 11:30 PM Asia/Kolkata while the application process is running.
- If Google Drive is temporarily unavailable, the CRM database save remains successful; the Drive error is logged. Check Render Logs and use the manual full backup after the connection is restored.

### Google Drive setup (recommended: OAuth for your Google account)

1. Open [Google Cloud Console](https://console.cloud.google.com/) and create a project named `Travel Anchor CRM Backup`.
2. Open **APIs & Services → Library**, search for **Google Drive API**, and enable it.
3. Configure the OAuth consent screen / Google Auth Platform. Add your Google account as a test user if the app is in Testing mode.
4. Open **Credentials → Create Credentials → OAuth client ID**. Choose **Desktop app** and download the JSON file.
5. Rename the downloaded file to `client_secret.json` and place it in the CRM project folder on your computer. Do not upload it to GitHub or Render.
6. Create a Google Drive folder named `TRAVEL ANCHOR CRM BACKUP` in the Google account where you want backups stored.
7. Copy the folder ID from its URL. For a URL like `https://drive.google.com/drive/folders/ABC123`, the folder ID is `ABC123`.
8. On your computer, run `pip install -r requirements.txt`, then run `python google_drive_auth.py`. A browser opens. Sign in to the Google account that owns the backup folder and approve Drive access.
9. The script creates `google_drive_token.json`. Open it and copy its complete contents.
10. In Render → Web Service → **Environment**, add:
    - `GOOGLE_DRIVE_BACKUP_ENABLED=true`
    - `GOOGLE_DRIVE_BACKUP_FOLDER_ID=<your folder ID>`
    - `GOOGLE_OAUTH_TOKEN_JSON=<complete contents of google_drive_token.json>`
11. Save the environment changes and deploy the updated project.
12. Sign in to CRM as Admin, open **Google Drive Sync**, and click **Back up all CRM data now** for the first full sync.
13. Verify the category folders, JSON records, generated document PDFs and SQLite snapshot in Google Drive.

The OAuth token is a secret with access to the Google Drive account. Keep it private. If the token is revoked, generate a new one with `google_drive_auth.py` and replace the Render environment variable.

### Google Drive folder structure

The application creates these subfolders automatically inside your main folder on the first successful sync:

- `01_DATABASE_BACKUP`
- `02_LEAD_MANAGEMENT`
- `03_QUOTATIONS`
- `04_SERVICE_VOUCHERS`
- `05_BILLING_INVOICES`
- `06_EXPENSES`
- `07_BOOKINGS`
- `08_CUSTOMERS`
- `09_PACKAGES_AND_BROCHURES`
- `10_VISA_DETAILS`
- `11_CRM_MESSAGES_AND_ALERTS`
- `12_EMPLOYEES_AND_ACTIVITY`
- `13_OTHER_CRM_DOCUMENTS`

### Important SQLite / Render storage warning

The automatic Drive sync is a secondary copy, not a replacement for persistent live storage. SQLite's live database file and uploaded package assets must live on a Render Persistent Disk. Before deploying, confirm the service has a disk mounted and that `DATABASE_URL` points to a SQLite file under that disk's mount path (for example `/var/data/travel_crm.db`). Do not change the production database path until you have copied the current live `travel_crm.db` and verified it. A source ZIP does not contain the live production database. A SQLite service without a persistent disk can lose its live database on redeploy/restart even if the Drive backup code is present.


## Shared automatic document numbering

The document workspace reserves numbers from the CRM database so Admin and all employees
share one sequence per document type. `DOCUMENT_NUMBER_YEAR` defaults to 2027.

- Quotations: `TAT202701101`, `TAT202701102`, ...
- Service vouchers: `TAT202702101`, `TAT202702102`, ...
- Billing invoices: `TAT202703101`, `TAT202703102`, ...

Each document type has its own sequence beginning at 101. The sequence is database-backed
and incremented atomically. Opening a new-document form reserves a number; an abandoned
form can leave a gap, but numbers are never intentionally reused. Existing saved documents
are not renumbered. The sequence table is created additively; existing CRM tables and data
are preserved.
