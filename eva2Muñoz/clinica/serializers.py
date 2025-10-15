from rest_framework import serializers
from .models import Especialidad, Paciente, Medico, ConsultaMedica, Tratamiento, Medicamento, RecetaMedica, Seguro

# --- Serializador para Especialidad ---
class EspecialidadSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de Especialidad.
    Convierte instancias del modelo Especialidad en formatos JSON y viceversa.
    """
    class Meta:
        model = Especialidad
        fields = '__all__'  # Incluye todos los campos del modelo

# --- Serializador para Seguro ---
class SeguroSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de Seguro.
    Permite convertir las instancias de los seguros en datos JSON y viceversa.
    """
    class Meta:
        model = Seguro
        fields = '__all__'  # Incluye todos los campos del modelo

# --- Serializador para Paciente ---
class PacienteSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de Paciente.
    Convierte los datos de los pacientes entre JSON y el modelo de Django.
    """
    class Meta:
        model = Paciente
        fields = '__all__'  # Incluye todos los campos del modelo

# --- Serializador para Medico ---
class MedicoSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de Medico.
    Convierte los datos de los médicos a JSON y los convierte de nuevo en instancias de Medico.
    """
    class Meta:
        model = Medico
        fields = '__all__'  # Incluye todos los campos del modelo

# --- Serializador para Tratamiento ---
class TratamientoSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de Tratamiento.
    Convierte los datos de los tratamientos en JSON y viceversa.
    """
    class Meta:
        model = Tratamiento
        fields = '__all__'  # Incluye todos los campos del modelo

# --- Serializador para Medicamento ---
class MedicamentoSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de Medicamento.
    Convierte los datos de los medicamentos en formato JSON y viceversa.
    """
    class Meta:
        model = Medicamento
        fields = '__all__'  # Incluye todos los campos del modelo

# --- Serializador para ConsultaMedica ---
class ConsultaMedicaSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de ConsultaMedica.
    Convierte los datos de las consultas médicas en JSON y viceversa.
    """
    class Meta:
        model = ConsultaMedica
        fields = '__all__'  # Incluye todos los campos del modelo

# --- Serializador para RecetaMedica ---
class RecetaMedicaSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo de RecetaMedica.
    Convierte los datos de las recetas médicas entre JSON y objetos del modelo.
    """
    class Meta:
        model = RecetaMedica
        fields = '__all__'  # Incluye todos los campos del modelo
