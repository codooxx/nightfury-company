#!/bin/bash
set -e
cd "$(dirname "$0")"
if [ ! -d .venv ]; then python3 -m venv .venv; fi
source .venv/bin/activate
python -m pip install --no-index --find-links vendor/wheels -r requirements.txt
python manage.py makemigrations core --noinput
python manage.py migrate --noinput
python manage.py seed_initial
python manage.py collectstatic --noinput
echo "Nightfury is running at http://127.0.0.1:8080"
python -m waitress --listen=127.0.0.1:8080 nightfury.wsgi:application

