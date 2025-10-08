from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('arepas.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # 👈 agrega login/logout/password_reset
]

# Servir archivos media y static durante desarrollo (DEBUG=True).
# En producción, configura tu servidor (nginx, apache, CDN) y ejecuta collectstatic.
if settings.DEBUG:
    # Serve media files
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Serve static files from the first STATICFILES_DIRS entry
    # (use STATIC_ROOT after running collectstatic in production)
    if getattr(settings, 'STATICFILES_DIRS', None):
        static_root = settings.STATICFILES_DIRS[0]
        urlpatterns += static(settings.STATIC_URL, document_root=static_root)
