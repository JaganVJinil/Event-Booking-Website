# Event Booking Website

A Django-based Event Booking System where users can browse and book events, while admins can manage events. The system supports user authentication, role-based access, and booking confirmation emails.

# Features
## User Features

### Signup and login.

### View a list of available events.

### Book events with available seats.

### View personal bookings and status.

### Booking confirmation email (optional).

## Admin Features

### Login as admin.

### Create, edit, and delete events.

### Manage total seats and availability.

### View all bookings.

## Shared Features

### Role-based access control (user/admin).

### Responsive UI with styled forms and event cards.

### Navigation bar with context-sensitive links.

### Asynchronous email notifications for bookings (optional).

## Technology Stack

### Frontend: HTML, CSS, Django Templates

### Backend: Django 4.2, Python 3.11

### Database: MySQL

### Email: Django SMTP (Gmail)

### Asynchronous tasks: Python threading (basic) or Celery/RabbitMQ (advanced)

## Setup Instructions
### Prerequisites

### Python 3.11+

### Django 4.2+

### MySQL database

### Git


# Project Structure
`````
event_booking/
│
├─ core/ # Django app for users, events, bookings
│ ├─ migrations/
│ ├─ templates/
│ ├─ static/
│ ├─ models.py
│ ├─ views.py
│ └─ urls.py
│
├─ event_booking/ # Project configuration
│ ├─ settings.py
│ ├─ urls.py
│ └─ wsgi.py
│
├─ manage.py
└─ requirements.txt
└─ requirements.txt
`````

# ER Diagram / Schema
`````
User
- id (PK)
- name
- email
- password
- role (user/admin)

Event
- id (PK)
- title
- location
- date
- total_seats
- available_seats

Booking
- id (PK)
- user_id (FK -> User)
- event_id (FK -> Event)
- seats_booked
- status (confirmed/pending)
`````
