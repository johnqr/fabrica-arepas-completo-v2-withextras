from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistroUsuarioForm
from .models import Arepa


# Página principal
def home(request):
    arepas = Arepa.objects.filter(is_active=True)[:12]  # primeras 12 arepas activas
    return render(request, 'index.html', {'arepas': arepas})


# Registro de usuario
def registro(request):
    if request.method == 'POST':
        registro_form = RegistroUsuarioForm(request.POST)
        if registro_form.is_valid():
            registro_form.save()
            messages.success(request, "¡Tu cuenta ha sido creada con éxito!")
            return redirect('login')  # redirige al login después de registrarse
        else:
            messages.error(request, "Por favor corrige los errores en el formulario.")
    else:
        registro_form = RegistroUsuarioForm()
    
    return render(request, 'registro.html', {'form': registro_form})


# Login de usuario
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')  # usuario ingresado
        password = request.POST.get('password')  # contraseña ingresada
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  # inicia sesión
            messages.success(request, "¡Has iniciado sesión con éxito!")
            return redirect('home')
        else:
            messages.error(request, "Usuario o contraseña incorrectos")
    
    return render(request, 'login.html')


# Logout de usuario
def logout_view(request):
    logout(request)  # cierra la sesión
    messages.info(request, "Has cerrado sesión correctamente.")
    return redirect('login')
