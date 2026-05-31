# Task Manager — Django

A multi-user task management web app built with Django. Each user has their own tasks; staff can browse tasks of all users; superusers can edit anything. Tasks have priority, due dates, categories, and a "done" flag. The whole CRUD flow runs from the rendered frontend — the admin panel is optional.

The project was built as a learning exercise covering Django's model layer, migrations, ORM, the auth system, permissions, custom admin, and server-side templates.

## Features

- **User accounts** — signup, login, logout, with Django's built-in auth views and `UserCreationForm`
- **Per-user task ownership** — regular users see only their own tasks
- **Three roles**:
  - **Regular user** — sees and edits only their own tasks
  - **Staff** — sees tasks of all users via a users-list dashboard; can edit only their own
  - **Superuser** — full read/write on everything, including tasks without an owner
- **CRUD from the frontend** — add (collapsible form), edit, delete, and toggle done without leaving the task list
- **Sorting** — open tasks first (sorted by due date with NULLs last, then priority desc), done tasks at the bottom
- **Orphan tasks** — tasks left without an owner after a nullable-FK migration remain visible to staff/admin under a dedicated view
- **Custom admin** — `User` admin has a `Task` inline (one click → see all of a user's tasks); flat `Task` admin has list filters, search, and autocomplete for `owner`
- **Security basics** — CSRF on every state-changing form, POST-only views for toggle/delete, `url_has_allowed_host_and_scheme` to guard `?next=` redirects

## Tech stack

- Django 6.0.5 (Python web framework)
- Django ORM with `F()` expressions, `annotate()`, `Count()`, `Q()` filters
- SQLite (local dev database)
- Django templates (server-side rendering, template inheritance via a shared `base.html`)
- Django auth (`User`, `is_staff`, `is_superuser`, `@login_required`)

## Data model

- `Category(name)` — simple tag-like container
- `Task(title, description, done, priority, due_date, created_at, category, owner)`
  - `category` — FK to `Category`, `on_delete=SET_NULL` (deleting a category leaves its tasks orphaned of the category, not deleted)
  - `owner` — FK to `settings.AUTH_USER_MODEL`, `on_delete=CASCADE`, **nullable** (a deliberate choice so that tasks that existed before the `owner` field was added survive as "orphan" rows visible to staff)
  - `priority` — string-keyed choices with Polish display labels (`low`/`medium`/`high` → `Niski`/`Średni`/`Wysoki`)

## Authorization model

Authorization lives in views, not in `permissions`, because it's row-level (per-task) rather than per-action:

```python
def _can_edit(user, task):
    return user.is_superuser or task.owner_id == user.id
```

The list view branches on `request.user.is_staff` and renders a different template (users-list dashboard for staff, plain task list for regular users). The edit/toggle/delete views call `_can_edit` and return `HttpResponseForbidden` on failure.

## Project structure

```
config/                  Django project package (settings, root urls)
tasks/
├── models.py            Category, Task
├── forms.py             TaskForm (ModelForm)
├── views.py             task_list, user_tasks, orphan_tasks, edit/toggle/delete, signup
├── urls.py              app routes
├── admin.py             Custom User admin with Task inline, TaskAdmin, CategoryAdmin
├── migrations/
└── templates/
    ├── tasks/           base, task_list, task_edit, users_list, user_tasks
    └── registration/    login, signup
```

## Getting started

### Prerequisites

- Python 3.10 or newer

### Setup

1. Clone the repository:

   ```
   git clone https://github.com/AmeRonka/DjangoAPI.git
   cd DjangoAPI
   ```

2. Create and activate a virtual environment:

   ```
   python -m venv .venv
   .venv\Scripts\activate          # Windows
   source .venv/bin/activate       # macOS / Linux
   ```

3. Install Django:

   ```
   pip install django
   ```

4. Apply migrations:

   ```
   python manage.py migrate
   ```

5. Create a superuser (gives you full access in both the admin panel and the frontend):

   ```
   python manage.py createsuperuser
   ```

6. Run the dev server:

   ```
   python manage.py runserver
   ```

7. Open the app:

   - Task list / dashboard: `http://127.0.0.1:8000`
   - Login: `http://127.0.0.1:8000/login/`
   - Signup: `http://127.0.0.1:8000/signup/`
   - Admin: `http://127.0.0.1:8000/admin/`

### Trying out the roles

1. As the superuser you created, go to `/admin/` and create two more users.
2. Mark one of them as `is_staff=True` (but not superuser).
3. Log in as each in turn:
   - The regular user lands on a personal task list.
   - The staff user lands on a users-list dashboard and can drill into anyone, but only edits their own.
   - The superuser sees the same dashboard but can edit any task.

## What I learned

- Defining models, foreign keys, and choosing `on_delete` semantics (`CASCADE` vs `SET_NULL`) based on what "deletion" should mean for related rows
- Schema evolution with migrations, including adding a nullable FK to a populated table without losing data
- Querying with the ORM: `annotate(Count(..., filter=Q(...)))` for per-user counts, `F("due_date").asc(nulls_last=True)` for predictable NULL ordering
- Django's auth system (`User`, `is_staff`, `is_superuser`), the difference between authentication and authorization, and where row-level permissions belong (views, not the permissions framework)
- The `settings.AUTH_USER_MODEL` indirection and why hardcoding `User` is discouraged
- Building forms with `ModelForm`, including widget overrides (e.g. `forms.DateInput(attrs={"type": "date"})`)
- Template inheritance via `{% extends %}` / `{% block %}` and the app-namespaced template directory convention (`tasks/templates/tasks/...`)
- Web security basics in Django: CSRF, POST-only state changes with `@require_POST`, and open-redirect mitigation with `url_has_allowed_host_and_scheme`
- Customizing the admin: `TabularInline`, `list_filter`, `autocomplete_fields` (and the `search_fields` requirement on the linked admin)
