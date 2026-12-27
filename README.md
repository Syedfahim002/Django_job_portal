# Django Job Portal · CareerNest

একটি সম্পূর্ণ Django class project। Responsive interface, job board, seeker এবং recruiter profile ও আলাদা dashboard রয়েছে।

## Features

- Job search এবং location ও job type দিয়ে filter
- Seeker / recruiter registration, login এবং logout
- Professional profile edit, bio ও skills
- Recruiter-এর job create, edit ও close
- Seeker-এর application এবং optional cover letter
- Recruiter-এর applicant profile ও application status management
- SQLite database, Django admin এবং automated workflow tests
- Local SVG illustration ও CSS, কোনো external CDN প্রয়োজন নেই

## Windows-এ চালানোর নিয়ম

Python 3.12 বা 3.13 এবং PowerShell ব্যবহার করুন। ZIP extract করে `Django_job_portal` folder-এ PowerShell খুলুন।

প্রথমবার নিচের command চালান।

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

PowerShell-এ activation চালু না হলে সরাসরি virtual environment-এর Python ব্যবহার করতে পারেন।

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver
```

পরেরবার project চালাতে folder-এ PowerShell খুলে চালান।

```powershell
.\.venv\Scripts\Activate.ps1
python manage.py runserver
```

## Linux-এ চালানোর নিয়ম

Python 3.12 বা 3.13 ব্যবহার করুন। ZIP extract করে `Django_job_portal` folder-এ terminal খুলুন।

প্রথমবার নিচের command চালান।

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

পরেরবার project চালাতে ব্যবহার করুন।

```bash
source .venv/bin/activate
python manage.py runserver
```

### Browser ও server

Windows বা Linux থেকে server চালু হলে http://127.0.0.1:8000/ খুলুন। Server বন্ধ করতে terminal-এ `Ctrl+C` চাপুন।

ZIP-এ sample data-সহ SQLite database দেওয়া আছে। `seed_demo` আবার চালালেও একই demo account ও job পুনরায় তৈরি হবে না।

## Demo accounts

| Role | Username | Password |
| --- | --- | --- |
| Seeker | `demo_seeker` | `CareerDemo2026!` |
| Recruiter | `demo_recruiter` | `CareerDemo2026!` |

এগুলো শুধুই local class demonstration-এর জন্য। নতুন account-ও তৈরি করা যায়।

## Demo workflow

1. Seeker হিসেবে login করে Explore jobs থেকে একটি role খুলুন।
2. Apply করে Dashboard-এ application দেখুন।
3. Logout করে recruiter হিসেবে login করুন।
4. Dashboard-এ applicant profile দেখুন এবং status update করুন।
5. Recruiter নতুন job post বা পুরোনো job edit করতে পারবেন। Is active বন্ধ করলে job board থেকে সরে যাবে।

## Admin

```bash
python manage.py createsuperuser
```

তারপর http://127.0.0.1:8000/admin/ খুলুন।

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
├── db.sqlite3
├── portal/                  # Django settings and root URLs
├── accounts/                # Profiles, registration and account views
│   └── migrations/
├── jobs/                    # Jobs, applications and dashboards
│   ├── migrations/
│   └── management/commands/  # seed_demo
├── templates/
│   ├── accounts/
│   └── jobs/
└── static/
    ├── css/
    ├── js/
    └── images/
```

এই configuration local development ও class presentation-এর জন্য তৈরি। Production deployment-এর জন্য আলাদা configuration ও উপযুক্ত deployment setup প্রয়োজন।

## Custom Admin Dashboard

Admin account না থাকলে তৈরি করুন।

```bash
python manage.py createsuperuser
python manage.py runserver
```

http://127.0.0.1:8000/admin/ থেকে admin হিসেবে login করুন। এরপর http://127.0.0.1:8000/management/ খুলুন অথবা Django Admin home থেকে **Open custom dashboard** চাপুন।

Dashboard-এ users, seekers, recruiters, jobs, applications-এর সংখ্যা, application status breakdown এবং recent activity দেখা যাবে। Management shortcuts থেকে Django Admin-এর সংশ্লিষ্ট তালিকায় যাওয়া যাবে। Dashboard শুধু staff account-এর জন্য উপলব্ধ। নতুন superuser এই সুবিধা পাবে।
