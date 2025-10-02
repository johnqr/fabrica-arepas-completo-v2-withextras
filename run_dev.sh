#!/usr/bin/env bash
set -e

VENV_DIR=".venv"

if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
fi

# Activate venv (POSIX)
source "$VENV_DIR/bin/activate"

pip install --upgrade pip
pip install -r requirements.txt

echo "Aplicando migraciones..."
python manage.py migrate

echo "Creando superusuario interactivo si es necesario..."
echo "Si no deseas crear uno, presiona Ctrl+C"
python manage.py createsuperuser || true

echo "Iniciando servidor de desarrollo en http://127.0.0.1:8000/"
python manage.py runserver
