from django.db import models

# Create your models here.



#modelo de django

class RolLaboral(models.Model):
   #Nombre del rol laboral 
    nombre = models.CharField(
        max_length=100, 
        unique=True         #para que no se pueda repetir el rol mas de una vez
    )

    descripcion = models.TextField( #Descripcion del rol, No es obligatoria
        blank=True
    )
    activo = models.BooleanField( #desactivar roles sin borrar
        default=True
    )
    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = 'Rol laboral'
        verbose_name_plural = 'Rol laborales'
        ordering = ["nombre"]
