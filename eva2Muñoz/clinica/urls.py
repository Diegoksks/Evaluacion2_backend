"""
Configuración de las URLs para la API, utilizando el router de Django REST Framework.
Cada ViewSet se registra en el router para ser accesible mediante las rutas correspondientes.
"""

from django.urls import path, include
from rest_framework import routers
from . import views  # Cambia de views_api a views


# --- INICIALIZACIÓN DEL ROUTER ---
# Se utiliza un DefaultRouter para registrar los ViewSets de la API.
router = routers.DefaultRouter()

# --- REGISTRO DE RUTAS DE LOS VIEWSETS ---
router.register(r'especialidades', views.EspecialidadViewSet)
router.register(r'seguros', views.SeguroViewSet)
router.register(r'pacientes', views.PacienteViewSet)
router.register(r'medicos', views.MedicoViewSet)
router.register(r'consultas', views.ConsultaMedicaViewSet)
router.register(r'tratamientos', views.TratamientoViewSet)
router.register(r'medicamentos', views.MedicamentoViewSet)
router.register(r'recetas', views.RecetaMedicaViewSet)

# --- CONFIGURACIÓN DE LAS URLS ---
# Se incluyen todas las URLs generadas por el router en las rutas de la API.
urlpatterns = [
    path('', include(router.urls)),
]
