from django.urls import path

from . import views

app_name = "gestion_users"

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("patients/", views.liste_patients, name="liste_patients"),
    path("patients/nouveau/", views.creer_patient_vue, name="creer_patient"),
    path("patients/<int:pk>/modifier/", views.modifier_patient, name="modifier_patient"),
    path("medecins/", views.liste_medecins, name="liste_medecins"),
    path("medecins/nouveau/", views.creer_medecin_vue, name="creer_medecin"),
    path("medecins/<int:pk>/modifier/", views.modifier_medecin, name="modifier_medecin"),
]
