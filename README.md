# To-Do List Web App

A simple to-do list app with user accounts. Users sign up, create lists, add items, tick them off and delete them. Each user sees only their own data.

**Live app:** https://todo-app-p6ru.onrender.com/
**Repository:** <https://github.com/jbquaye/todo-app.git>

## Test account

- Username: `judge1`
- Password: `TodoJudge2026!`

It already has two lists with a mix of done and open items.

## What was built

- Sign up, log in and log out, with clear error messages for wrong credentials, duplicate usernames and empty fields
- Sessions persist across page refreshes
- Signed-out visitors are redirected to the login page
- Create, rename and delete lists (delete asks for confirmation)
- Add, edit, delete items; mark items done and not done
- Done items are struck through and moved to the bottom
- Each list shows how many items are still open
- Data is stored on the server, so it is the same on every device
- Users cannot see or change each other's data, even by editing URLs (other users' pages return "Not Found")
- Works on phones and desktops, with automatic dark mode

## Stack and hosting

- Python 3 and Django 5.2
- Django's built-in authentication (passwords are hashed, never stored in plain text)
- SQLite for local development, PostgreSQL on the live site
- WhiteNoise for static files, Gunicorn as the web server
- Hosted on Render (free web service and free Postgres database), served over HTTPS

## Run it locally

1. Clone the repository and go into the folder:
   ```
   git clone <repository link>
   cd todo-app
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   # Mac/Linux:  source venv/bin/activate
   # Windows:    venv\Scripts\activate
   ```
3. Install the requirements:
   ```
   pip install -r requirements.txt
   ```
4. Create the database tables:
   ```
   python manage.py migrate
   ```
5. Start the app and open http://127.0.0.1:8000/:
   ```
   python manage.py runserver
   ```

No secret keys or environment variables are needed locally.

## Known issues

- The live app runs on a free Render plan. If nobody has visited for 15 minutes it falls asleep, so the first page load can take about a minute.
- The free Render database expires 30 days after it was created.
- No password reset yet.