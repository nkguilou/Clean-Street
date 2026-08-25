# CleanStreets

**Community clean-up organiser & waste-collection scheduler**

Future Coders Bootcamp 2026 Capstone Project  
**NKEFOR GUILLO** · Environment / ClimateTech

---

## What it does

CleanStreets helps neighbourhoods organise clean-up events, mobilise volunteers, divide the area into zones, and track what has been cleared. Volunteers earn points and appear on a public leaderboard.

### Key features

- Register as **Volunteer** or **Organiser**
- Create & manage cleanup events
- Volunteer sign-up / cancel
- Zone tracking (Pending → In Progress → Cleared)
- **Points system & Leaderboard**
  - +10 pts for signing up
  - +25 pts for clearing a zone
  - +15 pts bonus when the event is completed
- **English / French language switcher** (EN ↔ FR)
- Dashboard for both roles

---

## Tech stack

- Python 3 + Flask
- Flask-SQLAlchemy (SQLite)
- Flask-Login + Flask-WTF
- Bootstrap 5

---

## Quick start

```bash
# 1. Create virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run
python app.py
```

Open **http://127.0.0.1:5000**

### Optional: seed demo data

```bash
flask --app app seed
```

| Role       | Email                          | Password     |
|------------|--------------------------------|--------------|
| Organiser  | organiser@cleanstreets.local   | password123  |
| Volunteer  | volunteer@cleanstreets.local   | password123  |

---

## Project structure

```
CleanStreets/
├── app.py              # Main application & routes
├── models.py           # User, CleanupEvent, VolunteerSignup, Zone + POINTS
├── forms.py            # WTForms
├── translations.py     # English / French strings
├── requirements.txt
├── README.md
├── static/
│   └── style.css
└── templates/
    ├── base.html
    ├── index.html
    ├── login.html / register.html
    ├── dashboard.html
    ├── events.html / create_event.html / event_detail.html
    ├── zones.html
    └── leaderboard.html
```

---

## How to demo

1. Switch language (EN / FR) using the flag menu in the navbar.
2. Register two accounts (or use the demo ones).
3. Log in as Organiser → Create Event → Add Zones.
4. Log in as Volunteer → Sign up → Clear zones → earn points.
5. Visit **Leaderboard** to see rankings.
6. Organiser marks the event **Completed** → volunteers get bonus points.

---

## Real problem solved

Coordinating street clean-ups by WhatsApp or paper lists is messy. Progress is hard to show. CleanStreets gives organisers one simple tool to announce events, collect commitments, divide the area into zones and record what has been cleaned — creating accountability and visible impact.

---

## Author

**NKEFOR GUILLO**  
Future Coders Bootcamp 2026 – Capstone Project  
Environment / ClimateTech · CleanStreets

---

## License

MIT – free to use and modify for educational purposes.
