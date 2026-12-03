# NEEDS OF NERDS

**Think. Code. Create. Conquer.**

A gamified programming learning platform built with **only Django, HTML5 and CSS3**.
No JavaScript, no frontend frameworks, no CSS frameworks. Every interaction is a normal
HTML form and a Django POST request.

## Run it

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_platform
python manage.py runserver 127.0.0.1:8000
```

Open <http://127.0.0.1:8000/>.

Create an administrator for the content CMS:

```bash
python manage.py createsuperuser
```

Then visit `/admin/` for full content management and `/dashboard/manage/` for the
custom administration overview.

## What is included

- 20 courses: Python (34 chapters), C, C++, Java, C#, HTML, CSS, JavaScript, TypeScript,
  PHP, Go, Rust, Kotlin, Swift, Ruby, Dart, SQL, R, Bash, and Data Structures & Algorithms.
- Every chapter has objectives, an explanation, definitions, syntax, a code example,
  expected output, a real-world note, common mistakes, notes, a summary, 5 practice tasks
  and 4 quiz questions (2 authored + 1 output prediction + 1 definition, all generated
  from authored content).
- 5–10 question banks per chapter across basic, intermediate and advanced difficulty.
- Dedicated playground per language with save, submit-for-review, reset and (for HTML/CSS)
  a sandboxed markup preview.
- Quiz gating at 60%, server-side grading, attempt history and weak-concept feedback.
- XP, seven levels, streaks, badges and weekly/monthly leaderboards with one-time XP awards.
- Projects library (beginner → advanced) with completion tracking.
- Handbook with syntax, definitions, commands/errors, revision notes and interview
  questions, searchable and bookmarkable.
- Student dashboard and staff administration overview.

## Architecture

```
needs_of_nerds/      settings, root URLs
core/                landing page, announcements, context processor
accounts/            profile, registration, login, profile editing
courses/             categories, languages, chapters, enrollment, progress, content/
quizzes/             quiz questions and attempts
practice/            problem bank and submissions
playgrounds/         per-language editors and saved snippets
gamification/        XP engine, achievements, leaderboards
projects_app/        project library and completion
handbook/            reference entries and bookmarks
dashboard/           student dashboard and staff overview
templates/           base layout, app shell, page templates
static/css/          design system, landing, auth
courses/content/     authored course data (one module per language)
```

Progress, XP, streaks and unlocking are stored in SQLite through the ORM — never in cookies.
Every XP award uses a unique event key, so repeating a quiz or resubmitting a task cannot farm
points.

## Code execution

The platform **stores** submissions and never fabricates results. Automatic execution is
disabled (`CODE_EXECUTION_ENABLED = False`). Running C, C++, Java, Go, Rust or any other
language requires its compiler/interpreter inside a sandboxed worker, which is intentionally
outside this deployment. Python execution is not enabled either; it would need the same
sandbox review first.

## Design system

| Token | Value |
| --- | --- |
| Background | `#070817` |
| Secondary background | `#0D1025` |
| Card | `#111630` |
| Primary purple | `#762EFF` |
| Secondary purple | `#9B5CFF` |
| Cyan | `#36D9FF` |
| Primary text | `#FFFFFF` |
| Secondary text | `#A9B0CC` |

Animations, 3D transforms and glow effects are pure CSS. The sidebar collapses to a compact
scrollable navigation strip under 900px, and all tables scroll horizontally on small screens.
