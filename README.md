# Lost & Found Portal (Flask + MySQL)

## What this is
A simple Lost & Found portal built with Flask (Python), HTML/CSS and MySQL.
Allows users to add lost/found items, list items, view details, and mark items as resolved.

## Tech stack required
- Python 3.8+
- MySQL server
- pip

## Setup steps (quick)
1. Install Python 3 and MySQL server.
2. Create a MySQL database and user, or use `root` for local testing.

Example SQL (run in MySQL shell):
```sql
CREATE DATABASE lost_found_db;
CREATE USER 'lf_user'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON lost_found_db.* TO 'lf_user'@'localhost';
FLUSH PRIVILEGES;
```

3. Update `config.py` with your MySQL credentials.
4. Create the table by running the SQL file:
   `mysql -u lf_user -p lost_found_db < init_db.sql`
5. Install Python dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate    # Linux / macOS
   venv\Scripts\activate     # Windows PowerShell
   pip install -r requirements.txt
   ```
6. Run the app:
   ```bash
   python app.py
   ```
7. Open http://127.0.0.1:5000 in your browser.

## Project structure
- app.py                -- main Flask app
- config.py             -- edit DB credentials here
- init_db.sql           -- SQL to create table
- requirements.txt
- templates/            -- HTML templates
- static/css/style.css  -- styling

## Notes
- This is intentionally simple and meant for learning. For production, use migrations, user auth, input validation, CSRF protection, and secure secrets handling.
