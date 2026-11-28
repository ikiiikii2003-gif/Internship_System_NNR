# Smart Internship Management System (DTI412 Lab 05)

## Quick start
```bash
python -m venv venv                 # macOS/Linux: python3 -m venv venv
venv\Scripts\activate               # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
cp .env .env                # Windows: copy .env .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py setup_groups       # creates Student / Lecturer / Admin groups
python manage.py runserver
```
After installing, run `pip freeze > requirements.txt` to record exact versions (Part 2).

## URLs
- /login/  /logout/  /dashboard/  /lecturer/  /admin/

## Screenshots to take
1. Server running  2. Admin > Custom users  3. Login + dashboard
4. /lecturer/ as a non-lecturer (403)  5. GitHub repo with commits

## Before pushing
Run `git status` - `.env` and `venv/` must NOT appear.
