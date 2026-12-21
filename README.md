# Campus Computer Lab Help Desk

CS-117 Introduction to ICT open-ended lab project.

## Project contents

- `index.html` and `style.css` — one-page help-desk website.
- `devices_raw.csv` — original fictional starter records.
- `devices_clean.csv` — cleaned device records.
- `campus_helpdesk.db` — create this database in DB Browser for SQLite by importing `devices_clean.csv` as a table named `devices`.
- `queries.sql` — three staff queries for the `devices` table.
- `backup_estimator.py` — validated backup size and time estimator. Add the low-space warning on the feature branch as described in `feature_low_space_warning.md`.
- `report.md` — report template; replace every instruction in square brackets with your actual work and evidence.
- `sharing_demo.txt` — fictional file for the cloud view-only sharing and access-removal demonstration.
- `evidence/` — save your own screenshots here.

## Run the web page

Open PowerShell in this folder and run:

```powershell
py -m http.server 8000
```

Open `http://localhost:8000` in a browser. Keep the PowerShell server window open while testing. Stop the server with `Ctrl+C` when finished.

## Run the Python program

```powershell
py backup_estimator.py
```

## Database

In DB Browser for SQLite, create and save `campus_helpdesk.db` in this folder. Import `devices_clean.csv` as a table named `devices`, with the first row treated as column names. Open `queries.sql` in the Execute SQL tab and run each query.

## Evidence

Save genuine screenshots in `evidence/` and embed the required network screenshot in `report.md`. Do not use sample or edited screenshots in place of your own results.
