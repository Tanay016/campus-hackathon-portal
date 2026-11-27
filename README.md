# CAMPUS//HACK — Smart Campus Event & Hackathon Portal

A full-stack web application built for the **8-Week AICTE – EduSkills Python Fullstack Developer Virtual Internship** at **JIS College of Engineering**.

## Features

- **Live Event Dashboard:** Browse hackathons, workshops, and coding contests with real-time AJAX keyword search and category filtering.
- **Open Student Registration & Auth:** Self-service student signup, login, and logout flows.
- **Team Creation & Invite Codes:** Authenticated users can create teams and generate unique 8-character invite codes.
- **Dynamic Leaderboards:** Per-event live leaderboard modals sorted by team scores.
- **Coordinator Admin Panel:** Full CRUD control over events, teams, registrations, and point scoring via `/admin/`.

## Tech Stack

| Layer    | Technologies                                           |
| -------- | ------------------------------------------------------ |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript (ES6+), jQuery (AJAX) |
| Backend  | Python, Django 5.2                                     |
| Database | MySQL 8.0 (via `PyMySQL`)                              |

## Prerequisites

- Python 3.10+
- MySQL Server 8.0
- Git

## Local Setup

### 1. Clone the repository and install dependencies

```bash
git clone https://github.com/phenroav/campus-hackathon-portal.git
cd campus-hackathon-portal
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Then install the requirements:

```bash
pip install -r requirements.txt
```

### 2. Configure the database

Create a MySQL database named `campus_portal_db`:

```sql
CREATE DATABASE campus_portal_db;
```

Set your MySQL password as an environment variable:

```powershell
# Windows (PowerShell)
$env:MYSQL_PASSWORD="your_mysql_password"
```

```bash
# macOS / Linux
export MYSQL_PASSWORD="your_mysql_password"
```

### 3. Run migrations and start the server

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The app will be available at <http://127.0.0.1:8000/>.

## Usage

- **Students:** Sign up, browse and search events, create or join a team using an invite code, and view leaderboards.
- **Coordinators:** Log in at <http://127.0.0.1:8000/admin/> with the superuser account to manage events, teams, registrations, and scores.

## Project Context

Developed as part of the **AICTE – EduSkills Python Fullstack Developer Virtual Internship** (8 weeks) at **JIS College of Engineering**.