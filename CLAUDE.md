# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

All commands assume the virtualenv is activated (`.venv\Scripts\activate` on Windows, `source .venv/bin/activate` elsewhere) and are run from the repo root.

- Run dev server: `python manage.py runserver` (task list at `/`, admin at `/admin`)
- Apply migrations: `python manage.py migrate`
- Generate migrations after model changes: `python manage.py makemigrations tasks`
- Create an admin user: `python manage.py createsuperuser`
- Run tests: `python manage.py test` (single app: `python manage.py test tasks`; single case: `python manage.py test tasks.tests.ClassName.method_name`)
- Django shell: `python manage.py shell`

Dependencies are not pinned in a requirements file — install Django directly (`pip install django`). The project was generated with Django 6.0.5.

## Architecture

Standard Django project layout with one app:

- `config/` — project package (note: not named after the project). `settings.py`, root `urls.py`, WSGI/ASGI entrypoints live here. Root `urls.py` mounts the admin at `/admin/` and `include`s `tasks.urls` at `/`.
- `tasks/` — the only app. Models, views, admin, URL routes, templates, and migrations.
- `main.py` — leftover PyCharm scaffold; unrelated to the Django app and can be ignored.
- `db.sqlite3` — local SQLite database (gitignored).

### Data model (`tasks/models.py`)

- `Category(name)` and `Task(title, description, done, priority, due_date, created_at, category)`.
- `Task.category` is a `ForeignKey` with `on_delete=SET_NULL` and `related_name="tasks"` — deleting a category leaves its tasks orphaned, not deleted. Preserve this behavior unless explicitly changing the delete semantics.
- `Task.PRIORITY_CHOICES` uses Polish display labels (`Niski`/`Średni`/`Wysoki`) keyed by English values (`low`/`medium`/`high`). Stored values are English; only the human-facing label is Polish.

### Admin

`tasks/admin.py` registers `Task`, `Category`, and a customized `UserAdmin`. The User admin has a `TaskInline` — opening any user's detail page shows their tasks inline. The flat `Task` list uses `list_filter` on `owner` so admins can also drill down from the task side. `autocomplete_fields = ["owner"]` requires `search_fields` on the related admin (`CategoryAdmin` and the default `UserAdmin` both provide it).

### Templates

Templates are discovered via `APP_DIRS=True` (no project-level `DIRS`). App templates live at `tasks/templates/tasks/<name>.html` — the double-`tasks` nesting is required for unambiguous namespacing across apps.
