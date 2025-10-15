from django.db import models

# Opciones para el género
GENERO_CHOICES = (
    ('M', 'Masculino'),
    ('F', 'Femenino'),
    ('O', 'Otro'),
)

# Estados posibles para una consulta médica
ESTADO_CONSULTA = (
    ('P', 'Pendiente'),
    ('R', 'Realizada'),
    ('C', 'Cancelada'),
)

class Especialidad(models.Model):
    """
    Clase que define las especialidades médicas.
    Ejemplos: Medicina General, Pediatría, Cardiología.
    """
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Seguro(models.Model):
    """
    Información relacionada a los seguros médicos de los pacientes.
    """
    nombre = models.CharField(max_length=150)
    empresa = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.nombre

class Paciente(models.Model):
    """
    Representa los datos básicos de un paciente, como el RUT, nombre, género y seguro asociado.
    """
    rut = models.CharField(max_length=12, unique=True)  # RUT o identificador único
    nombre = models.CharField(max_length=200)
    fecha_nacimiento = models.DateField()
    genero = models.CharField(max_length=1, choices=GENERO_CHOICES)
    telefono = models.CharField(max_length=50, blank=True)
    direccion = models.CharField(max_length=300, blank=True)
    seguro = models.ForeignKey(Seguro, on_delete=models.SET_NULL, null=True, blank=True, related_name='pacientes')

    def __str__(self):
        return f"{self.nombre} ({self.rut})"

class Medico(models.Model):
    """
    Información básica de los médicos, incluyendo su especialidad.
    """
    nombre = models.CharField(max_length=200)
    especialidad = models.ForeignKey(Especialidad, on_delete=models.SET_NULL, null=True, related_name='medicos')
    telefono = models.CharField(max_length=50, blank=True)
    correo = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.nombre} - {self.especialidad.nombre if self.especialidad else 'Sin especialidad'}"

class Tratamiento(models.Model):
    """
    Definición de los tratamientos disponibles, incluyendo nombre, descripción y duración estimada.
    """
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    duracion_dias = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.nombre

class Medicamento(models.Model):
    """
    Información sobre los medicamentos disponibles, incluyendo su nombre, presentación y recomendaciones.
    """
    nombre = models.CharField(max_length=200)
    presentacion = models.CharField(max_length=200, blank=True)
    indicaciones = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class ConsultaMedica(models.Model):
    """
    Registro de las consultas médicas realizadas a los pacientes, donde se guarda el médico, el paciente y el estado de la consulta.
    """
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='consultas')
    medico = models.ForeignKey(Medico, on_delete=models.SET_NULL, null=True, related_name='consultas')
    fecha = models.DateTimeField()
    motivo = models.TextField()
    estado = models.CharField(max_length=1, choices=ESTADO_CONSULTA, default='P')  # Estado de la consulta (Pendiente, Realizada, Cancelada)

    def __str__(self):
        return f"Consulta {self.id} - {self.paciente.nombre} / {self.medico.nombre if self.medico else 'Sin médico'}"

class RecetaMedica(models.Model):
    """
    Receta asociada a una consulta médica, que puede incluir varios medicamentos.
    """
    consulta = models.ForeignKey(ConsultaMedica, on_delete=models.CASCADE, related_name='recetas')
    fecha_emision = models.DateField(auto_now_add=True)
    observaciones = models.TextField(blank=True)
    medicamentos = models.ManyToManyField(Medicamento, related_name='recetas', blank=True)

    def __str__(self):
        return f"Receta {self.id} - Consulta {self.consulta.id}"
