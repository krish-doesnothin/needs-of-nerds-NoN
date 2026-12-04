# Needs of Nerds (NoN) — VIT Pune EDI Project

A focused, distraction-free programming language study hub, topic-wise quiz platform, and engineering resource directory built with Django for VIT Pune students.

## Features
- **Zero Login Required:** Works immediately in the current browser session.
- **Programming Language Hub:** Structured lessons, key takeaways, and copyable code examples for **C++**, **C Programming**, **Python**, **Java**, **JavaScript**, and **SQL** (`21` topics).
- **Topic-Wise Quizzes:** `85` topic-specific questions with instant feedback, explanations, and score summaries (e.g., C++ → *Functions & Overloading*).
- **Floating Study Timer Bubble:** Toggleable, draggable corner timer with *25m Focus*, *15m Sprint*, *45m Deep*, and *Stopwatch* modes.
- **3 Study Themes:** Switch cleanly between **Midnight**, **Light**, and **Sepia** modes.
- **Session-Only Progress & Leave Warning:** Tracks studied topics, quiz scores, bookmarks, and quick notes in-session and warns before leaving or closing the page.
- **Curated Engineering & Language Resources:** `38` resources across `10` categories and `5` domains (`Software & Code`, `Electronics & IoT`, `Mechanical & CAD`, `Math & Simulation`, `General Engineering`), plus instant resource publishing (`POST /api/resources/`).

## Quick Setup for Team Members
```bash
git clone https://github.com/krish-doesnothin/needs-of-nerds-NoN.git
cd needs-of-nerds-NoN

python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# macOS / Linux:
# source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser. The database auto-seeds all languages, topics, quiz questions, categories, and resources on first load (or run `python manage.py seed_non --force` anytime).

## Run Tests
```bash
python manage.py test base
```
