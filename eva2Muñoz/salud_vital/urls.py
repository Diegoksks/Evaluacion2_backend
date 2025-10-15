from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from clinica import views as clinic_views
from django.conf import settings
from django.conf.urls.static import static

# --- RUTAS DEL SITIO ---
urlpatterns = [
    # Página principal
  path('', clinic_views.HomeView.as_view(), name='home'),

    
    # API del proyecto
    path('api/', include('clinica.urls')),
    
    # Panel de administración
    path('admin/', admin.site.urls),
    
    # Documentación de la API
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

# Configuración para archivos estáticos en modo DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
