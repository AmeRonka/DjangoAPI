# Task Manager — Django

A task management web application built with Django. Tasks can be organized by category and priority, marked as done, and given due dates. The project uses Django's built-in admin panel for managing data and a server-rendered template to display tasks to users.

This project was built to learn the Django framework, including its model system, database migrations, model relationships, the auto-generated admin interface, and server-side template rendering.

## Features

- **Task management** — tasks with title, description, priority, due date, and completion status
- **Categories** — each task can belong to a category (a one-to-many relationship)
- **Admin panel** — Django's built-in admin provides a full management interface with no extra code
- **Migrations** — the database schema is generated and versioned from the models
- **Server-rendered pages** — a template displays the task list, rendered on the server

## Tech stack

- Django (Python web framework)
- Django ORM (built-in, maps models to database tables)
- SQLite (database)
- Django templates (server-side HTML rendering)

## Data model

- `Category` — a simple category with a name
- `Task` — title, description, done (boolean), priority (low / medium / high), due date, created date, and a foreign key to `Category`

The `Task` to `Category` link is a one-to-many relationship: one category can have many tasks. Deleting a category sets the tasks' category to empty rather than deleting the tasks.

## Getting started

### Prerequisites

- Python 3.10 or newer

### Setup

1. Clone the repository and enter the folder:

   ```
   git clone https://github.com/AmeRonka/DjangoAPI.git
   cd DjangoAPI
   ```

2. Create and activate a virtual environment:

   ```
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate      # macOS / Linux
   ```

3. Install Django:

   ```
   pip install django
   ```

4. Apply the database migrations:

   ```
   python manage.py migrate
   ```

5. Create an admin account (so you can log into the admin panel):

   ```
   python manage.py createsuperuser
   ```

6. Run the server:

   ```
   python manage.py runserver
   ```

7. Open the app in your browser:

   - Task list: `http://127.0.0.1:8000`
   - Admin panel: `http://127.0.0.1:8000/admin`

## What I learned

- Defining data models and letting Django generate database tables from them
- How migrations plan and apply changes to the database schema over time
- Modeling relationships between tables with a foreign key, and choosing what happens on delete
- Using Django's built-in admin panel to manage data without writing a frontend
- Rendering HTML on the server with Django templates, and how this differs from a JavaScript frontend that calls an API
- The difference between a Django project and an app, and how URLs map to views and templates