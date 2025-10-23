from django.db import models

# Create your models here.

# clase para profesores 
class profesor(models.Model):
    cedula = models.IntegerField(unique=True)
    nombre= models.CharField(max_length=128)
    apellido= models.CharField(max_length=128)
    correo= models.EmailField(unique=True)
    def __str__(self):
        return f"{self.nombre} {self.apellido}"
class estudiante(models.Model):
    cedula = models.IntegerField(unique=True)
    codigo = models.IntegerField(unique=True)
    nombre= models.CharField(max_length=128)
    apellido= models.CharField(max_length=128)
    correo= models.EmailField(unique=True)
    estado = models.CharField(max_length=20)
    def __str__(self):
        return f"{self.nombre} {self.apellido}"
class curso(models.Model):
    codigo = models.CharField(max_length=5, unique=True)
    nombre= models.CharField(max_length=128)
    creditos = models.IntegerField(null=False, default=0)
    profesor = models.ForeignKey(profesor, on_delete=models.CASCADE, null=True)
    def __str__(self):
        return f"{self.nombre}"
class matricula(models.Model):
    estudiante = models.ForeignKey(estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(curso, on_delete=models.CASCADE)
    fecha_matricula = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('estudiante', 'curso')
        def __str__(self):
            return f"{self.estudiante} - {self.curso}"