# Campus Event Management Platform  

## What This Project Does

This project makes managing campus events super simple. Instead of juggling spreadsheets, emails, and WhatsApp messages, everything is in one place:

Admin Phase: Create events, monitor registrations, mark attendance, and see reports.

Student Phase: Browse events, register, mark attendance, and give feedback.

All data is stored in a database, so nothing gets lost. The system tracks registrations, attendance, and feedback, and generates reports for event popularity, student participation, and overall analytics.

## Tech Stack

Backend: Python, Flask, SQLAlchemy ORM

Database: SQLite (auto-created)

Frontend: React.js, Tailwind CSS

Dependencies: requirements.txt for Python, npm for frontend

## Running Locally
1. Clone the Repository
```bash
git clone https://github.com/YeshasABNaik-2004/event-management.git
```
```bash
cd event-management
```

2. Backend Setup
```bash
pip install -r requirements.txt
```
```bash
python app.py
```

## How It Works

Admin logs in → creates events → monitors registrations.

Students browse events → register → mark attendance on event day → submit feedback.

Reports show event popularity, student participation, attendance rates, and feedback.

## Database Structure

College → college info

Student → students linked to colleges

AdminUser → admin accounts linked to colleges

Event → events linked to colleges and created by admin

Registration → links students to events

Attendance → tracks student attendance

Feedback → stores student feedback

## My Understanding

The tricky part was designing the database for multi-college use cases and unique event IDs.

I used Flask with SQLAlchemy ORM to simplify queries and prevent SQL injection.

Reports are generated from the database efficiently using SQL joins and counts.

Right now, it’s a prototype, but it’s designed to scale later (PostgreSQL, better frontend, extra features).

## Demo Credentials

Admin:

username: admin

Password: admin123

Contact

Author: Yeshas AB Naik
Email: [ynaiky0207@gmail.com]
GitHub: [https://github.com/YeshasABNaik-2004]

