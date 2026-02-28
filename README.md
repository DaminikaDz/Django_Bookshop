# Book Shop

This project is a full-stack web application of an online bookshop developed with Django and Django REST Framework.

The application allows users to browse books, create accounts, manage book data, and interact with the system through both web interface and REST API.

## Features

- User registration, login, and password reset (Django authentication)
- Book management (create, edit, view, list)
- Server-side and client-side form validation
- Responsive UI with custom CSS
- REST API endpoints returning JSON
- Admin panel for managing data

## Tech Stack

- Django
- Django REST Framework
- HTML, CSS, JavaScript

## How to run

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

4. Create a superuser (for the admin panel):

   ```bash
   python manage.py createsuperuser
   ```

5. Run the development server:

   ```bash
   python manage.py runserver
   ```

6. Open in your browser:
   - `http://127.0.0.1:8000/` – homepage  
   - `http://127.0.0.1:8000/admin/` – admin panel 
   - `http://127.0.0.1:8000/api/books/` – books list REST API 

## Note

- The project uses `EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"`,
so the password reset link appears in the console (terminal) instead of being actually sent by email.
