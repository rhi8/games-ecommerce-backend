# AGENTS

## Cursor Cloud specific instructions

Standard commands live in `README.md`. Notes below are the non-obvious bits for
this environment.

### Services

- **PostgreSQL 16** is installed system-wide but is **NOT auto-started on boot**.
  Start it before running the backend or tests:
  `sudo pg_ctlcluster 16 main start`
  The dev database `crm_db` and role `crm` (password `crm`) already exist and are
  persisted in the VM snapshot — no need to recreate them.
- **Backend (Django)** — a virtualenv already exists at `.venv`. Activate it
  (`source .venv/bin/activate`) before running `manage.py`. Default settings
  target the local Postgres above (host `127.0.0.1`, db `crm_db`, user/pass
  `crm`), so no `.env` file is required for local dev.

### Run / migrate / test

- Run dev server: `python manage.py runserver 0.0.0.0:8000` (API under `/api/`,
  health at `/api/health/`, admin at `/admin/`, superuser `admin` / `admin123`).
- Apply migrations after model changes: `python manage.py migrate`.
- Seed demo data: `python manage.py seed_demo`.
- Tests: `python manage.py test` (uses a throwaway test database, so Postgres
  must be running).

### Gotchas

- The `.venv` and Postgres data persist via the snapshot; the startup update
  script only refreshes `pip install -r requirements.txt`. If Postgres appears
  down (`connection refused`), start the cluster with the command above.
- CORS is preconfigured for the frontend at `http://localhost:3000`.
