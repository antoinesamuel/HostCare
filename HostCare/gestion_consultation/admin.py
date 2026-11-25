from django.contrib import admin
from .models import Cardiologie, Consultation, Gynecologie, Medecine_generale, Ophtalmologie, Pediatrie

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ("patient", "medecin", "date_consultation", "motif_consultation")
    search_fields = ("patient__nom", "patient__prenom", "medecin__nom", "motif_consultation")
    list_filter = ("date_consultation",)

admin.site.register(Medecine_generale)
admin.site.register(Ophtalmologie)
admin.site.register(Cardiologie)
admin.site.register(Pediatrie)
admin.site.register(Gynecologie)
