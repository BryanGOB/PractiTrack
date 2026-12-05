from django.contrib import admin
from .models import Actividad


@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ("titulo", "estado", "fecha_limite", "creada_por")
    list_filter = ("estado",)
    search_fields = ("titulo", "descripcion")
    filter_horizontal = ("responsables",)

    def save_model(self, request, obj, form, change):
        if not change:
            obj.creada_por = request.user
        super().save_model(request, obj, form, change)

    readonly_fields = ("creada_por", "fecha_creacion")