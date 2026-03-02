from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import RedirectView
from django.urls import path, include
from .views import (
    landing,
    register,
    dashboard,
    vista_protegida_permiso,
    DashboardMixinView,
    VistaPermisoMixinView,
)

urlpatterns = [
    path("", landing, name="landing"),

    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="landing.html"), name="logout"),
    path("register/", register, name="register"),

    path("dashboard/", dashboard, name="dashboard"),
    path("permiso/", vista_protegida_permiso, name="vista_permiso"),

    path("dashboard-mixin/", DashboardMixinView.as_view(), name="dashboard_mixin"),
    path("permiso-mixin/", VistaPermisoMixinView.as_view(), name="permiso_mixin"),
    #opcion1
    path("<path:anything>", RedirectView.as_view(url="/", permanent=False)),
    #opcion2
    path('<path:unused_path>', RedirectView.as_view(url='/', permanent=False)),
    path('contacto/', include('contacto.urls')),
]
