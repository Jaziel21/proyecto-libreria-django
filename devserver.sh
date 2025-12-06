#!/bin/sh
lsof -t -i:$PORT | xargs -r kill -9
source .venv/bin/activate
export DJANGO_SETTINGS_MODULE=backend_Libreria.settings
python manage.py runserver --noreload $PORT
