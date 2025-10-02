Instrucciones: crea virtualenv, instala requirements, migrate, runserver

---

## Nota sobre rutas de archivos (Static & Media)

- Durante desarrollo (DEBUG=True), las rutas para archivos estáticos y media están servidas
  automáticamente por Django gracias a la configuración en `backend/urls.py`.

- Asegúrate de que:
  - Tus assets (CSS/JS/IMÁGENES) estén en `static/` (p. ej. `static/images/logo.png`).
  - Tus archivos subidos por admin (imagenes de arepas) se guarden en `media/`.

- Para producción:
  1. Ajusta `DEBUG = False` en `backend/settings.py`.
  2. Establece `ALLOWED_HOSTS` adecuadamente.
  3. Ejecuta `python manage.py collectstatic` para recopilar los archivos estáticos en `STATIC_ROOT`.
  4. Configura tu servidor web (nginx, apache) para servir `/static/` y `/media/` directamente.


## Extras añadidos automáticamente

### 1) run_dev.sh
- Script para crear un virtualenv, instalar dependencias, crear superuser y ejecutar runserver.
  Ejecutar: `bash run_dev.sh` (POSIX). En Windows usa los comandos manualmente o adapta el script.

### 2) API REST (Django REST Framework)
- Endpoint: `/api/arepas/` (retorna JSON con arepas activas). Usa `arepas/serializers.py` y `arepas/api_views.py`.

### 3) Docker
- `Dockerfile` y `docker-compose.yml` incluidos. Construye y levanta con `docker-compose up --build`.
- Por defecto Gunicorn sirve la app en el puerto 8000.
