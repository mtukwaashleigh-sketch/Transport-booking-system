Transport Booking System

A Django-based transport booking system developed as an academic software project. It provides a way for users to request vehicles and for authorised staff to manage booking requests.

Project Overview

The system is designed to support the management of vehicle bookings. Users can submit requests by selecting a vehicle, providing a date and explaining the purpose of the trip. Staff members can review requests and approve or reject them.

Main Features

- Submit vehicle booking requests.
- View booking records.
- View upcoming approved bookings.
- Approve or reject booking requests through staff-authorised actions.
- Manage vehicle, driver and booking records.

Technology Stack

- Language: Python
- Framework: Django
- Database: SQLite
- Frontend: Django templates, HTML and CSS

Project Structure

- "Transport/" – Main application containing models, views, forms, URLs and templates.
- "myproject/" – Django project configuration.
- "manage.py" – Django management utility.
- The database is created locally when migrations are applied. The demonstration database is not included in the repository.
Running the Project

1. Clone the repository.

2. Create a Python virtual environment:
   
   python -m venv venv

3. Activate the environment:
   
   # Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

4. Install the required dependencies:
   
   pip install -r requirements.txt

5. Apply database migrations:
   
   python manage.py migrate

6. Start the development server:
   
   python manage.py runserver

7. Open "http://127.0.0.1:8000/" in your browser.

Project Status

This is an academic project and should be treated as a development prototype rather than a production-ready transport management system.

Author

Ashleigh Mutukwa
Computer Science Student, Great Zimbabwe University