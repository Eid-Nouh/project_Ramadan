#  Tournament Management System

A sports tournament management platform built with Django REST Framework + React. Manage teams, groups, matches, standings, player stats, and news for Ramadan tournaments.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Django](https://img.shields.io/badge/Django-5.2-green?logo=django)
![DRF](https://img.shields.io/badge/DRF-3.16-red?logo=django)
![React](https://img.shields.io/badge/React-18-blue?logo=react)
<img width="1776" height="902" alt="image" src="https://github.com/user-attachments/assets/5c0f0c8c-20aa-4509-b81a-24e612b9aa7d" />

---

## Features

| Feature | Description |
|---------|-------------|
| Groups & Standings | Group stage tables with points, W/D/L, goal difference |
| Match Management | Full match scheduling with scores, stages, and filtering |
| Knockout Bracket | Visual bracket view for Round of 16 → Final |
| Player Stats | Top scorers and assists leaderboards |
| News & Announcements | CRUD for match news and important announcements |
| Admin Panel | Django admin for full data management |
| Arabic UI | Full Arabic interface with proper RTL support |


<img width="1725" height="639" alt="image" src="https://github.com/user-attachments/assets/43cf0d0c-a6cc-41ae-a180-3aefc39f475b" />

<img width="1712" height="845" alt="image" src="https://github.com/user-attachments/assets/9a9527bd-e0bc-4a27-9795-068b908eff1e" />
<img width="1886" height="948" alt="image" src="https://github.com/user-attachments/assets/ac0241c4-6e40-48d7-bdcc-8a079b1a97dd" />

<img width="1892" height="941" alt="image" src="https://github.com/user-attachments/assets/b3b97c98-0604-4842-932f-0fee136e5e1f" />



## Tech Stack

```
Backend:  Django 5.2, Django REST Framework 3.16, SQLite
Frontend: React 18, Vite, Tailwind CSS, React Router
Auth:     SimpleJWT
Infra:    WhiteNoise (static files), CORS Headers
```

## Screenshots

*(Add your screenshots to a `screenshots/` folder and reference them here)*

| Home | Schedule | Groups |
|------|----------|--------|
| `screenshots/home.png` | `screenshots/schedule.png` | `screenshots/groups.png` |

| Bracket | Scorers | News |
|---------|---------|------|
| `screenshots/bracket.png` | `screenshots/scorers.png` | `screenshots/news.png` |

## Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/Eid-Nouh/project_Ramadan.git
cd project_Ramadan

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Migrations

```bash
python manage.py migrate
```

### 3. Create Admin User

```bash
python manage.py createsuperuser
```

### 4. Run Server

```bash
python manage.py runserver
```

Visit **http://localhost:8000** for the frontend, or **http://localhost:8000/admin** for the admin panel.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/` | All groups with standings |
| GET | `/matches/` | All matches (optional `?stage=` filter) |
| GET | `/matches/?stage=group` | Group stage matches only |
| GET | `/matches/?stage=round16` | Round of 16 matches |
| GET | `/matches/?stage=quarter` | Quarter-final matches |
| GET | `/matches/?stage=semi` | Semi-final matches |
| GET | `/matches/?stage=final` | Final match |
| GET | `/players/top/` | Top 10 goal scorers |
| GET | `/news/` | All news articles |
| GET | `/admin/` | Django admin interface |

## Project Structure

```
project_Ramadan/
├── Core/                 # Project settings (Django config)
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── app/                  # Main application
│   ├── models.py         # Team, Group, Match, Player, News
│   ├── serializers.py    # DRF serializers
│   ├── views.py          # API views
│   ├── urls.py           # Route definitions
│   ├── admin.py          # Admin registration
│   └── tests.py
├── frontend/             # React SPA (Vite build output)
│   ├── index.html
│   └── assets/
├── static/               # Custom static files
├── staticfiles/          # Collected static (via collectstatic)
├── manage.py
├── requirements.txt
└── .gitignore
```

## Data Models

- **Team** - name, short_name, logo
- **Group** - name (A, B, C, D)
- **GroupStanding** - team standings within a group (W/D/L/GF/GA/Pts)
- **Match** - fixture between two teams with score, date, stage
- **Player** - player with team, goals, assists
- **News** - announcements with importance flag

## Deployment

```bash
# Collect static files
python manage.py collectstatic

# Set DEBUG=False and configure ALLOWED_HOSTS
# in Core/settings.py before deploying
```

## License

MIT
