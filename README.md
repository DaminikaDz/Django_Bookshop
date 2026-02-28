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

## Jak uruchomić

1. Stwórz i aktywuj wirtualne środowisko:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. Zainstaluj zależności:

   ```bash
   pip install -r requirements.txt
   ```

3. Wykonaj migracje bazy danych:

   ```bash
   python manage.py migrate
   ```

4. Utwórz superusera (do panelu admina):

   ```bash
   python manage.py createsuperuser
   ```

5. Uruchom serwer deweloperski:

   ```bash
   python manage.py runserver
   ```

6. Wejdź na:
   - `http://127.0.0.1:8000/` – strona główna
   - `http://127.0.0.1:8000/admin/` – panel administracyjny
   - `http://127.0.0.1:8000/api/books/` – REST API listy książek

## Uwaga

- W projekcie użyto `EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"`,
  więc link do resetu hasła pojawia się w konsoli (terminalu), a nie jest faktycznie wysyłany e‑mailem.
