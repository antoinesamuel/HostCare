from django.contrib import admin
from .models import Medecin, Patient

@admin.register(Medecin)
class MedecinAdmin(admin.ModelAdmin):
    list_display = ("code_acces", "nom", "prenom", "specialite", "service", "numero_telephone", "email")
    search_fields = ("nom", "prenom", "code_acces", "specialite")
    list_filter = ("service", "specialite")
    readonly_fields = ("code_acces",)

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("nom", "prenom", "date_naissance", "service_origine", "numero_telephone")
    search_fields = ("nom", "prenom", "numero_telephone")
    list_filter = ("service_origine",)
