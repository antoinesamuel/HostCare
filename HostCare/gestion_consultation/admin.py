from django.contrib import admin

from .models import Medecine_generale, Ophtalmologie

# Register your models here.
from .models import Consultation # Importe ton modèle

admin.site.register(Consultation) # Enregistre-le
admin.site.register(Medecine_generale)
admin.site.register(Ophtalmologie)
