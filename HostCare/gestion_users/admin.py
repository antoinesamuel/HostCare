from django.contrib import admin

from .models import Patient

# Register your models here.
from .models import Medecin # Importe ton modèle
from .services import creer_patient
admin.site.register(Medecin)# Enregistre-lez
admin.site.register(Patient)
