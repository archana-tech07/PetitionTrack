# PetitionTrack — DuoSpark

Django prototype for KKH-41: Petition Upload & Status Tracking.

## Included
- Petition submission form and automatic unique ID
- Petition tracking by ID
- Dashboard of submitted petitions
- Django Admin to assign officials and update status
- SQLite database

## Run on Windows / VS Code
1. Extract this ZIP and open the `PetitionTrack` folder in VS Code.
2. Open **Terminal → New Terminal**.
3. Run: `py -m venv venv`
4. Run: `venv\\Scripts\\activate`
5. Run: `py -m pip install -r requirements.txt`
6. Run: `py manage.py migrate`
7. Run: `py manage.py createsuperuser` and follow the prompts.
8. Run: `py manage.py runserver`
9. Open `http://127.0.0.1:8000/`

Pages: `/submit/`, `/track/`, `/dashboard/`, `/admin/`.

In Admin, open Petitions to assign an official and change status.

## Important
This is a student demo prototype, not a production government system. Use fictional sample data only. Do not enter real citizen or sensitive personal information. Overdue alerts, SMS/email notifications, AI suggestions, and role-specific staff permissions are not implemented yet. Public tracking currently displays basic petition information and needs stronger privacy/access controls before real use. Do not deploy with the development settings unchanged.
