# SEPE Django — Library Web Application

A progressive Python & Django 5.2 training project developed following real-world software engineering practices (GitHub Flow, Conventional Commits, Kanban Project management, and Pull Request reviews).

## Tech Stack
- **Python 3.14+**
- **Django 5.2 LTS**
- **SQLite** (development database)
- **Vanilla JavaScript (DOM, Events, localStorage)**

## Local Setup
```bash
# 1. Clone the repository
git clone git@github.com:dnyrivera/sepe_django.git
cd sepe_django

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create the database and load the sample data
python3 manage.py migrate
python3 manage.py loaddata authors books

# 5. Run system check and development server
python3 manage.py check
python3 manage.py runserver
```

## Engineering Workflow
- **Branching:** GitHub Flow (`main` stays deployable; all work happens on short-lived branches like `feat/issue-N-short-name`).
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`).
- **Pull Requests:** Every PR links its issue using `Closes #N` and goes through Code Review before squash-merging into `main`.
- **Tracking:** Milestones (`M1`–`M7`) + GitHub Project Kanban Board.
