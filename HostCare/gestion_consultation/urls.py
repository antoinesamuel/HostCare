from django.urls import path

from . import views

app_name = "gestion_consultation"

urlpatterns = [
    path("", views.liste_consultations, name="liste_consultations"),
    path("domaine/<str:domaine_id>/", views.selectionner_domaine, name="selectionner_domaine"),
    path("generale/nouvelle/", views.creer_consultation_generale, name="creer_generale"),
    path("ophtalmologie/nouvelle/", views.creer_consultation_ophtalmologie, name="creer_ophtalmologie"),
    path("cardiologie/nouvelle/", views.creer_consultation_cardiologie, name="creer_cardiologie"),
    path("pediatrie/nouvelle/", views.creer_consultation_pediatrie, name="creer_pediatrie"),
    path("gynecologie/nouvelle/", views.creer_consultation_gynecologie, name="creer_gynecologie"),
    path("<int:pk>/modifier/", views.modifier_consultation, name="modifier_consultation"),
]
