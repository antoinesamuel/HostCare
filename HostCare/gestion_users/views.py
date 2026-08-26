from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MedecinForm, PatientForm
from .services import creer_medecin, creer_patient

# Create your views here.

def accueil(request):
    return render(request, "gestion_users/accueil.html")


def creer_patient_vue(request):
    form = PatientForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        creer_patient(**form.cleaned_data)
        messages.success(request, "Le patient a été créé.")
        return redirect("gestion_users:creer_patient")
    return render(request, "gestion_users/formulaire.html", {"form": form, "titre": "Créer un patient"})


def creer_medecin_vue(request):
    form = MedecinForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        creer_medecin(**form.cleaned_data)
        messages.success(request, "Le médecin a été créé.")
        return redirect("gestion_users:creer_medecin")
    return render(request, "gestion_users/formulaire.html", {"form": form, "titre": "Créer un médecin"})


def liste_patients(request):
    recherche = request.GET.get("q", "").strip()
    patients = PatientForm.Meta.model.objects.all().order_by("nom", "prenom")
    if recherche:
        patients = patients.filter(
            Q(nom__icontains=recherche) | Q(prenom__icontains=recherche) |
            Q(numero_telephone__icontains=recherche)
        )
    return render(request, "gestion_users/liste.html", {"titre": "Patients", "objets": patients, "recherche": recherche, "type": "patient"})


def modifier_patient(request, pk):
    patient = get_object_or_404(PatientForm.Meta.model, pk=pk)
    form = PatientForm(request.POST or None, instance=patient)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Le patient a été mis à jour.")
        return redirect("gestion_users:liste_patients")
    return render(request, "gestion_users/formulaire.html", {"form": form, "titre": "Modifier un patient", "retour": "gestion_users:liste_patients"})


def liste_medecins(request):
    recherche = request.GET.get("q", "").strip()
    medecins = MedecinForm.Meta.model.objects.all().order_by("nom", "prenom")
    if recherche:
        medecins = medecins.filter(
            Q(nom__icontains=recherche) | Q(prenom__icontains=recherche) |
            Q(specialite__icontains=recherche) | Q(email__icontains=recherche)
        )
    return render(request, "gestion_users/liste.html", {"titre": "Médecins", "objets": medecins, "recherche": recherche, "type": "medecin"})


def modifier_medecin(request, pk):
    medecin = get_object_or_404(MedecinForm.Meta.model, pk=pk)
    form = MedecinForm(request.POST or None, instance=medecin)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Le médecin a été mis à jour.")
        return redirect("gestion_users:liste_medecins")
    return render(request, "gestion_users/formulaire.html", {"form": form, "titre": "Modifier un médecin", "retour": "gestion_users:liste_medecins"})
