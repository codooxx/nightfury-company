@echo off
cd /d %~dp0
if not exist .venv py -m venv .venv
call .venv\Scripts\activate
python -m pip install --no-index --find-links vendor/wheels -r requirements.txt
python manage.py makemigrations core --noinput
python manage.py migrate --noinput
python manage.py seed_initial
python manage.py collectstatic --noinput
echo Nightfury is running at http://127.0.0.1:8080
python -m waitress --listen=127.0.0.1:8080 nightfury.wsgi:application
pause

