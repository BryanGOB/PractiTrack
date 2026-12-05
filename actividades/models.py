from django.db import models
from django.conf import settings
# Create your models here.

#tabla actividades
class Actividad(models.Model): #clase actividad
    class Estado(models.TextChoices):
    #estados de la actividad
        PENDIENTE = "pendiente", "Pendiente"
        EN_PROGRESO = "en_progreso", "En progreso"
        EN_REVISION = "en_revision", "En revision"
        COMPLETADA = "completada", "Completada"
    #Titulo de la actividad
    titulo = models.CharField(max_length=250)
    descripcion = models.TextField()


    responsables = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="actividades_asignadas",
    )

    creada_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="actividades_creadas",
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_limite = models.DateTimeField()
    estado =models.CharField(
        max_length= 20,
        choices=Estado.choices,
        default=Estado.PENDIENTE,
    )

 #Para que se muestre con el nombre de la actividad   
def __str__(self):
    return self.titulo

class Meta:
    verbose_name = "Actividad"
    verbose_name_plural = "Actividades"
    ordering = ["-fecha_creacion"]