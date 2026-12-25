 PetitionTrack – Smart Government Petition Management System

 PetitionTrack is a Django-based prototype. It aims to simplify petition submission, tracking, and administrative management through a digital platform.

 Features

- Online petition submission form
- Automatic unique petition ID generation
- Petition status tracking using the ID
- Dashboard to view submitted petitions
- Django Admin panel for petition management
- Ability to assign officials and update petition status
- SQLite database integration
- Responsive user interface

 Technology Stack

- Frontend: HTML, CSS
- Backend: Python, Django
- Database: SQLite

 Project Setup

Requirements
- Python 3
- pip

### Installation

1. Clone the repository:

   `git clone https://github.com/archana-tech07/PetitionTrack.git`

2. Open the project folder in VS Code or another code editor.

3. Install the required packages:

   `py -m pip install -r requirements.txt`

4. Apply database migrations:

   `py manage.py migrate`

5. Start the development server:

   `py manage.py runserver`

6. Open the application in your browser:

   `http://127.0.0.1:8000/`

## Admin Panel

Access the Django Admin panel at:

`http://127.0.0.1:8000/admin/`

Create an administrator account using:

`py manage.py createsuperuser`

 Petition Status Workflow

1. Received
2. Allocated
3. Under Enquiry
4. Action Taken
5. Disposed

Prototype Note

This project is a working prototype developed for demonstration purposes using sample data. Government database integration, automated notifications, and production-level deployment are not included in the current version.
