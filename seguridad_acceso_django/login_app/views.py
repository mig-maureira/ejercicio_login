from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import TemplateView
from contacto.forms import ContactoForm
from django.shortcuts import render
from contacto.models import Contacto 

def landing(request):
    return render(request, "landing.html")

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})
# En login_app/views.py

# 1. Asegúrate de importar el modelo de Contacto arriba de todo
from contacto.models import Contacto 
from contacto.forms import ContactoForm
from django.shortcuts import render, redirect
# ... tus otros imports ...

@login_required
def dashboard(request):
    form_contacto = ContactoForm()
    modal = None  
    data = None   

    if request.method == "POST":
        # Verificamos si se presionó el botón de contacto
        if "contacto_submit" in request.POST:
            form_contacto = ContactoForm(request.POST)
            
            if form_contacto.is_valid():
                # Obtenemos los datos limpios
                data = form_contacto.cleaned_data
                
                # ¡LA CORRECCIÓN!: Guardamos usando el modelo, igual que en el landing
                Contacto.objects.create(
                    nombre=data["nombre"],
                    correo=data["correo"],
                    mensaje=data["mensaje"]
                )
                
                # Le decimos al template que todo salió bien
                modal = "contacto_ok"
                
    # Enviamos form_contacto, modal y data al HTML
    return render(request, "dashboard.html", {
        "form_contacto": form_contacto,
        "modal": modal,
        "data": data
    })
    
@permission_required("auth.view_user", raise_exception=True)
def vista_protegida_permiso(request):
    return HttpResponse("Acceso permitido por permiso")

class DashboardMixinView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard.html"

class VistaPermisoMixinView(PermissionRequiredMixin, TemplateView):
    permission_required = "auth.view_user"
    template_name = "permiso.html"

def landing(request):
    form_contacto = ContactoForm()
    modal = None  
    data = None   

    if request.method == "POST":
        if "contacto_submit" in request.POST:
            form_contacto = ContactoForm(request.POST)
            
            if form_contacto.is_valid():
                # Obtenemos los datos limpios
                data = form_contacto.cleaned_data
                
                # Guardamos usando el modelo de Contacto
                Contacto.objects.create(
                    nombre=data["nombre"],
                    correo=data["correo"],
                    mensaje=data["mensaje"]
                )
                
                # Activamos la señal para abrir el modal de éxito en el HTML
                modal = "contacto_ok"

    # Enviamos el formulario y las variables al landing.html
    return render(request, "landing.html", {
        "form_contacto": form_contacto,
        "modal": modal,
        "data": data
    })
    
