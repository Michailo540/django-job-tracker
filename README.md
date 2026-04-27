```bash
# JobTracker

A simple Django-based web application for tracking job applications. Users can register, log in, and manage their job listings with full CRUD functionality.

---

## Features

- User registration and authentication
- Login / Logout system
- Create job postings
- View job list
- View job details
- Edit job posts
- Delete job posts (with confirmation)
- User-specific dashboard
- Protected routes (login required)
- Bootstrap 5 UI

---

## Tech Stack

- Python 3.x
- Django 5.x
- Bootstrap 5
- SQLite (default database)

---

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/jobtracker.git
cd jobtracker
Create virtual environment:
python -m venv venv
Activate virtual environment:

Windows:
venv\Scripts\activate

macOS/Linux:
source venv/bin/activate

Install dependencies:
pip install -r requirements.txt

Run migrations:
python manage.py migrate

Create superuser:
python manage.py createsuperuser

Run server:
python manage.py runserver

Environment Variables

Create .env file:

SECRET_KEY=your-secret-key
DEBUG=True

Screenshots

Home Page
Job List
Job Details
Create Job
Author

Name: Michailo
GitHub: https://github.com/Michailo540
