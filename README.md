# TaskFlow – Django Task Manager

TaskFlow is a web-based task management application built using Django. It helps users organize tasks, manage categories, track progress and view reports.

## Features

- User registration, login and logout
- Dashboard with task statistics
- Create, view, update and delete tasks
- Category management
- Task priorities: Low, Medium and High
- Task statuses: Pending, In Progress and Completed
- Task search and filters
- Calendar view
- Reports and progress statistics
- User profile management
- Password change
- Responsive interface
- User-specific task and category access

## Technology Stack

- Python
- Django
- HTML, CSS and JavaScript
- Bootstrap 5
- SQLite
- Bootstrap Icons
- python-dotenv

## Requirements

- Python 3.14.5
- Django 6.1.4
- pip

## Installation

1. Clone the repository.
2. Open the project folder.
3. Create a virtual environment:

   py -m venv venv

4. Activate it:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   pip install -r requirements.txt

6. Create your environment file:

   Copy-Item .env.example .env

7. Generate a new Django secret key:

   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

8. Add the generated key to your local .env file.

9. Apply migrations:

   python manage.py migrate

10. Create an administrator account (optional):

    python manage.py createsuperuser

11. Start the development server:

    python manage.py runserver

12. Open http://127.0.0.1:8000/ in your browser.

## Running Tests

Run the automated tests:

    python manage.py test

## Security

- Secret keys are stored in environment variables.
- The .env file is excluded from Git.
- Users can access only their own tasks and categories.
- Authentication is required for protected pages.

## Database

TaskFlow uses SQLite as its default database.

## Project Status

This project demonstrates Django authentication, database models, CRUD operations, task management and automated testing.
