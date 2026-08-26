from django.urls import path

from . import views

app_name = "gestion_consultation"

urlpatterns = [
    path("", views.liste_consultations, name="liste_consultations"),
    path("generale/nouvelle/", views.creer_consultation_generale, name="creer_generale"),
    path("ophtalmologie/nouvelle/", views.creer_consultation_ophtalmologie, name="creer_ophtalmologie"),
    path("<int:pk>/modifier/", views.modifier_consultation, name="modifier_consultation"),
]
