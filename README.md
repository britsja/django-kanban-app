 Django HTMX Kanban Board

Simple Kanban-style task board built with:
- Django
- HTMX
- Vanilla JS (HTML5 drag & drop)

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver