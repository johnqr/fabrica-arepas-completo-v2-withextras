from django.urls import path, include
from . import views
from django.contrib import admin

urlpatterns = [
    path('', views.home, name='home'),
    path('api/', include('arepas.api_urls')),
    path('registro/', views.registro, name='registro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),  # 👈 añadida la ruta logout
    path('admin/', admin.site.urls),
]
