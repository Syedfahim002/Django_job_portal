# Django Job Portal · CareerNest

A Django class project with a responsive interface, a job board, job seeker and recruiter profiles, and separate dashboards.

## Features

- Job search with location and job type filters
- Seeker and recruiter registration, login and logout
- Profile editing with bio and skills
- Recruiters can create, edit and close jobs
- Seekers can apply with an optional cover letter
- Recruiters can view applicants and update application status
- Custom admin dashboard, Django admin and automated tests
- SQLite database, local CSS and SVG (no external CDN)

## Setup

Requires Python 3.12 or 3.13. Open a terminal in the `Django_job_portal` folder.

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY='your-own-random-key'
export DJANGO_DEBUG="1"   # local development only
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DJANGO_SECRET_KEY="your-own-random-key"
$env:DJANGO_DEBUG="1"
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ and press `Ctrl+C` to stop the server. Set the two variables again in every new terminal.

Generate a secret key with:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Demo accounts (local use only)

| Role | Username | Password |
| --- | --- | --- |
| Seeker | `demo_seeker` | `CareerDemo2026!` |
| Recruiter | `demo_recruiter` | `CareerDemo2026!` |

Do not run `seed_demo` on a live server, because these passwords are public.

## Demo workflow

1. Log in as the seeker and open a job from Explore jobs.
2. Apply and check the application on the Dashboard.
3. Log out and log in as the recruiter.
4. View the applicant profile and update the status.
5. Post a new job or edit one. Turning off "Is active" removes it from the job board.

## Admin

```bash
python manage.py createsuperuser
```

Log in at http://127.0.0.1:8000/admin/, then open http://127.0.0.1:8000/management/ for the custom dashboard (staff only). It shows user, job and application counts, status breakdown and recent activity.

## Tests

```bash
python manage.py check
python manage.py test
```

## Folder structure

```text
Django_job_portal/
├── manage.py
├── requirements.txt
├── portal/       # settings and root URLs
├── accounts/     # profiles and registration
├── jobs/         # jobs, applications, dashboards, seed_demo
├── templates/
└── static/
```

This configuration is for local development and class presentation. Production deployment needs additional settings.