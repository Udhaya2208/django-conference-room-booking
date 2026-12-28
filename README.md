# Conference Room Booking System

A web-based conference room booking application built with **Python, Django, and MySQL**. It allows users to view conference rooms, check availability, and book rooms for specific dates and time slots.

## Features

* Conference room management
* User authentication
* Room availability checking
* Date-based room booking
* 30-minute time slot selection
* Booking validation to prevent overlapping reservations
* Responsive user interface

## Technologies Used

* **Backend:** Python, Django
* **Frontend:** HTML, CSS, JavaScript, Bootstrap
* **Database:** MySQL
* **Tools:** Git, GitHub

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Udhaya2208/django-conference-room-booking.git
```

2. Navigate to the project folder:
```bash
cd django-conference-room-booking
```

3. Create and activate a virtual environment:
```bash
python -m venv venv
```
Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

4. Install the dependencies:
```bash
pip install -r requirements.txt
```

5. Create your environment file:
```powershell
Copy-Item .env.example .env
```

6. Update `.env` with your own Django secret key, MySQL database credentials, and email configuration.

7. Apply database migrations:
```bash
python manage.py migrate
```

8. Create an admin superuser account:
```bash
python manage.py createsuperuser
```

9. *(Optional)* Load sample conference room data:
```bash
python manage.py seed_rooms
```

10. Start the development server:
```bash
python manage.py runserver
```

11. Open the application:
* Main app: http://127.0.0.1:8000/
* Admin panel: http://127.0.0

## Environment Variables

Configure the following values in your local `.env` file:

* `SECRET_KEY`
* `DEBUG`
* `DB_NAME`
* `DB_USER`
* `DB_PASSWORD`
* `DB_HOST`
* `DB_PORT`
* `EMAIL_HOST`
* `EMAIL_PORT`
* `EMAIL_USE_TLS`
* `EMAIL_HOST_USER`
* `EMAIL_HOST_PASSWORD`
* `DEFAULT_FROM_EMAIL`

**Note:** Never upload your `.env` file or real credentials to GitHub.

## Author

**Udhaya P.**
* GitHub: [Udhaya2208](https://github.com/Udhaya2208)

## Sample data and admin

```bash
python manage.py seed_rooms        # adds 4 rooms if there are none
python manage.py createsuperuser   # create admin user to access /admin/
```

Without `DB_NAME` set, the app uses a local SQLite file.

## Deploy on Vercel

1. Create a hosted MySQL database (for example Aiven or TiDB Cloud).
2. On your computer, put its details in `.env` (`DB_SSL=True`), then run `migrate`, `seed_rooms` and `createsuperuser`.
3. Push to GitHub and import the repository in Vercel.
4. In Vercel, add the variables from `.env.example`, with `DEBUG=False` and a new `SECRET_KEY`.
5. Deploy.

Images uploaded in the admin panel do not persist on Vercel. Add them to `roomBooking/static/media/roomImages/`, commit, then select by path.
