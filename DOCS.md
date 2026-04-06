Project: Django Todo

Description

This repository contains a simple Todo web application built with Django. It provides basic CRUD operations for todos (create, read/list, update, delete) and includes a minimal admin interface configured via Django's admin.

Quick project structure

- manage.py - Django management script
- todoApp/ - Django project settings and global views
  - settings.py - project configuration
  - urls.py - project-level URL routes
  - views.py - a simple view mapping to the landing page
- todos/ - Django app that implements the todo functionality
  - models.py - Todo model definition
  - views.py - add, delete, update handlers and a ListView for the index
  - templates/todos/ - HTML templates (index and base)
  - urls.py - app-level URL routes
  - tests.py - tests (currently empty)
- staticfiles/ - CSS and image assets

Request handling flow

1. Incoming HTTP request is dispatched using Django's URL resolver (todoApp/urls.py and todos/urls.py).
2. For the todos list page, IndexView (todos/views.py) is used: it queries the Todo model ordered by created timestamp and renders todos/index.html.
3. Creating a new todo: the add view reads POST['title'], creates a Todo and redirects back to the index.
4. Updating a todo: the update view reads POST['isCompleted'], converts it to a boolean, saves the model then redirects to the index.
5. Deleting a todo: the delete view fetches the Todo by id, deletes it and redirects to index.

Model

- Todo
  - title: CharField
  - created_at: DateTimeField (auto_now_add)
  - update_at: DateTimeField (auto_now)
  - isCompleted: BooleanField

How to run locally

1. Install dependencies (Django) in your environment.
2. Run migrations:
   python manage.py makemigrations
   python manage.py migrate
3. (Optional) Create a superuser to access the admin:
   python manage.py createsuperuser
4. Start the development server:
   python manage.py runserver
5. Open http://127.0.0.1:8000/todos

Running tests

Execute:

    python manage.py test

Notes

- The tests file is currently empty; add tests in todos/tests.py.
- The repository includes several migration files under todos/migrations.

