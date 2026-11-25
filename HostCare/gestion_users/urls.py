from django.urls import path

from . import views

app_name = "gestion_users"

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("connexion-medecin/", views.connexion_medecin, name="connexion_medecin"),
    path("connexion-admin/", views.connexion_admin, name="connexion_admin"),
    path("deconnexion/", views.deconnexion_medecin, name="deconnexion_medecin"),
    path("patients/", views.liste_patients, name="liste_patients"),
    path("patients/nouveau/", views.creer_patient_vue, name="creer_patient"),
    path("patients/<int:pk>/modifier/", views.modifier_patient, name="modifier_patient"),
    path("patients/<int:pk>/supprimer/", views.supprimer_patient, name="supprimer_patient"),
    path("medecins/", views.liste_medecins, name="liste_medecins"),
    path("medecins/nouveau/", views.creer_medecin_vue, name="creer_medecin"),
    path("medecins/<int:pk>/modifier/", views.modifier_medecin, name="modifier_medecin"),
    path("medecins/<int:pk>/toggle-actif/", views.toggle_actif_medecin, name="toggle_actif_medecin"),
    path("medecins/<int:pk>/supprimer/", views.supprimer_medecin, name="supprimer_medecin"),
]
