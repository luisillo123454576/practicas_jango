from django.contrib import admin
from .models import profesor, estudiante, curso, matricula
# Register your models here.
admin.site.register(profesor)
admin.site.register(estudiante)
admin.site.register(curso)
admin.site.register(matricula)
