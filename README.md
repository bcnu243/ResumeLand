# ResumeLand

Welcome to ResumeLand! This is an app designed for easily creating simple, yet elegant resumes just by filling out details. Once you've filled out your information in the database, it's stored forward and you can always update it and print it out.

A Django-based web application for creating and managing professional one-page resumes.

## Features

- Create multiple resumes through Django Admin
- Clean, professional design using Tailwind CSS 4
- Print-optimized layout with narrow margins
- Responsive design
- Sections for Summary, Skills, and Experience

## Setup

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # Mac/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Update `SECRET_KEY` in `ResumeLand/settings.py`

5. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

7. Run the development server:
   ```bash
   python manage.py runserver
   ```

8. Access the admin panel at `http://127.0.0.1:8000/admin/` to create resumes

## Usage

- Homepage (`/`) displays a list of all resumes
- Individual resumes are accessible at `/<slug>/`
- Use the Django Admin to add/edit resumes, skills, and experience
- Print resumes directly from the browser (Ctrl+P / Cmd+P)
