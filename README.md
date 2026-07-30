# games-ecommerce-backend

Django + Django REST Framework backend for a games e-commerce platform, organized
with a CRM-style domain architecture. PostgreSQL is the datastore.

## Domain (apps)

- `catalog` — `Product` (games available for sale).
- `crm` — `Customer`, `Lead` (sales pipeline), `Activity` (logged interactions).
- `orders` — `Order` and `OrderItem` (customer purchases).

## Tech stack

- Python 3.12, Django 5.1, Django REST Framework
- PostgreSQL 16
- Configuration via environment variables (`django-environ`)

## Local development

Requires Python 3.12 and a running PostgreSQL instance.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure (defaults already target a local Postgres named crm_db / user crm)
cp .env.example .env

python manage.py migrate
python manage.py seed_demo          # optional demo data
python manage.py runserver 0.0.0.0:8000
```

Key URLs:

- `GET /api/health/` — health check
- `/api/` — DRF browsable API root (products, customers, leads, activities, orders)
- `/admin/` — Django admin

## Docker

```bash
docker compose up --build
```

This starts PostgreSQL and the backend (migrations run automatically via
`entrypoint.sh`). The API is served on `http://localhost:8000`.

## Tests

```bash
python manage.py test
```
