# Dockerfile para la aplicación Django
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# dependencias del sistema (si necesita librerías adicionales, agregarlas aquí)
RUN apt-get update && apt-get install -y build-essential libpq-dev --no-install-recommends && rm -rf /var/lib/apt/lists/*

# copiar requirements primero para cachear pip install
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip
RUN pip install -r /app/requirements.txt

# copiar el resto del proyecto
COPY . /app

# Crear carpeta para archivos media
RUN mkdir -p /app/media

# Exponer puerto
EXPOSE 8000

# Comando por defecto (migrate y runserver; en producción usar gunicorn)
CMD ["sh", "-c", "python manage.py migrate --noinput && gunicorn backend.wsgi:application --bind 0.0.0.0:8000 --workers 2"]
