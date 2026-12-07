# Helpdesk: Ticketing System

A simple ticketing system built with Python and Django as an internship project.

## Features
- Login and logout (Django authentication)
- Create, view, and update tickets (title, description, status, priority, assignee)
- Dashboard with stats cards (total, open, in progress, resolved, closed, high priority). Clicking a card filters the list.
- Comments on tickets, with an "internal" option
- Search by keyword and filter by status
- Activity history: records who changed what, and when
- Admin panel for managing users and tickets

## Tech stack
- Python 3.15, Django 6.1
- SQLite database
- Bootstrap 5 for styling

## How to run
1. Open a terminal in the project folder.
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Create the database and an admin account:
   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Start the server:
   ```
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000 (the app) or http://127.0.0.1:8000/admin (admin panel).

## Project structure
- `tickets/models.py`: Ticket, Comment, and ActivityLog tables
- `tickets/views.py`: the logic behind each page
- `tickets/forms.py`: the forms users fill in
- `tickets/templates/`: the HTML pages

## Future improvements
- Email notifications when tickets are created or updated
- File attachments
- SLA timers and escalation rules
- REST API
- Role-based permissions (requesters can only see their own tickets)
- Colored status and priority badges