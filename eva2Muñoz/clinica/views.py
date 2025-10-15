from django.shortcuts import render
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Especialidad, Paciente, Medico, ConsultaMedica, Tratamiento, Medicamento, RecetaMedica, Seguro
from .serializers import (EspecialidadSerializer, PacienteSerializer, MedicoSerializer, 
                          ConsultaMedicaSerializer, TratamientoSerializer, MedicamentoSerializer,
                          RecetaMedicaSerializer, SeguroSerializer)
from .filters import ConsultaFilter
from django.views import View  # Importa la clase View

# --- VISTAS TRADICIONALES --- 

class HomeView(View):
    """
    Vista para la página principal (base).
    Renderiza la plantilla home.html.
    """
    def get(self, request):
        # Retorna la plantilla base.html (página principal)
        return render(request, 'base.html')


class ContactoView(View):
    """
    Vista para la página de contacto.
    Renderiza la plantilla contacto.html.
    """
    def get(self, request):
        return render(request, 'contacto.html')


# --- ViewSets PARA CRUD DE CONSULTAS Y MODELOS ---

class ConsultaMedicaViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo ConsultaMedica.
    Permite la búsqueda y filtrado de consultas médicas por motivo, médico, paciente y estado.
    """
    queryset = ConsultaMedica.objects.all()
    serializer_class = ConsultaMedicaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = ConsultaFilter  # Aquí haces referencia al filtro personalizado
    search_fields = ['motivo', 'paciente__nombre', 'medico__nombre']  # Búsqueda por nombre de paciente y médico
    filterset_fields = ['estado', 'fecha']  # Filtrado por estado de consulta y fecha

# --- ViewSets PARA CRUD DE ESPECIALIDADES --- 

class EspecialidadViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo Especialidad.
    Permite la búsqueda de especialidades por nombre.
    """
    queryset = Especialidad.objects.all()
    serializer_class = EspecialidadSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']  # Filtro por nombre de especialidad

# --- ViewSets PARA CRUD DE PACIENTES --- 

class PacienteViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo Paciente.
    Permite el filtrado de pacientes por seguro y búsqueda por nombre y rut.
    """
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['seguro__nombre']  # Filtrar pacientes por seguro
    search_fields = ['nombre', 'rut']  # Búsqueda por nombre y rut del paciente

# --- ViewSets PARA CRUD DE MÉDICOS --- 

class MedicoViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo Medico.
    Permite el filtrado de médicos por especialidad y búsqueda por nombre.
    """
    queryset = Medico.objects.all()
    serializer_class = MedicoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['especialidad__nombre']  # Filtrar médicos por especialidad
    search_fields = ['nombre']  # Búsqueda por nombre del médico

# --- ViewSets PARA CRUD DE TRATAMIENTOS --- 

class TratamientoViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo Tratamiento.
    """
    queryset = Tratamiento.objects.all()
    serializer_class = TratamientoSerializer

# --- ViewSets PARA CRUD DE MEDICAMENTOS --- 

class MedicamentoViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo Medicamento.
    """
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer

# --- ViewSets PARA CRUD DE RECETAS MÉDICAS --- 

class RecetaMedicaViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo RecetaMedica.
    """
    queryset = RecetaMedica.objects.all()
    serializer_class = RecetaMedicaSerializer

# --- ViewSets PARA CRUD DE SEGUROS --- 

class SeguroViewSet(viewsets.ModelViewSet):
    """
    Exponer el CRUD para el modelo Seguro.
    """
    queryset = Seguro.objects.all()
    serializer_class = SeguroSerializer
