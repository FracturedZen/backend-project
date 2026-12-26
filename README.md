# backend-project

A small Flask app set up with the app factory pattern, Flask-SQLAlchemy and Flask-Migrate.

## Setup

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

On macOS or Linux use `source venv/bin/activate` and `cp .env.example .env` instead.

## Run

```
set FLASK_APP=wsgi.py
flask run
```

On macOS or Linux use `export FLASK_APP=wsgi.py`.

Then open http://127.0.0.1:5000/health. It should return `{"status": "ok"}`.

The config is picked from `APP_ENV` in `.env` (`development`, `testing` or `production`). If `DATABASE_URL` is not set, the app uses a SQLite file in the `instance` folder.
