from django.db import models
from django.conf import settings
# Create your models here.

class PerfilPersonal(models.Model):
    usuario = models .OneToOneField( 
        settings.AUTH_USER_MODEL,        
        on_delete=models.CASCADE,
        related_name="perfilx"
    )
    foto = models.ImageField(
        upload_to="perfiles/",
        blank=True,
        null=True
    )
    roles_laborales = models.ManyToManyField(  #Para poder asignar varios roles aun perfil
       "roles.RolLaboral" ,
       blank=True,
       related_name="personal"

    )

    def __str__(self):
        return self.usuario.username
    
    class Meta:
        verbose_name = "Perfil personal"
        verbose_name_plural = "Perfiles del personal"
