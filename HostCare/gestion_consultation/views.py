from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ConsultationGeneraleForm, ConsultationOphtalmologieForm
from .models import Consultation, Ophtalmologie
from .services import create_Consultation


def creer_consultation_generale(request):
    form = ConsultationGeneraleForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        donnees = {**form.cleaned_data, "type_consultation": "generale"}
        create_Consultation(donnees)
        messages.success(request, "La consultation générale a été créée.")
        return redirect("gestion_consultation:creer_generale")
    return render(request, "gestion_consultation/formulaire.html", {"form": form, "titre": "Créer une consultation générale"})


def creer_consultation_ophtalmologie(request):
    form = ConsultationOphtalmologieForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        donnees = {**form.cleaned_data, "type_consultation": "ophtalmologie"}
        create_Consultation(donnees)
        messages.success(request, "La consultation d’ophtalmologie a été créée.")
        return redirect("gestion_consultation:creer_ophtalmologie")
    return render(request, "gestion_consultation/formulaire.html", {"form": form, "titre": "Créer une consultation d’ophtalmologie"})


def liste_consultations(request):
    recherche = request.GET.get("q", "").strip()
    consultations = Consultation.objects.select_related("patient", "medecin").order_by("-date_consultation")
    if recherche:
        consultations = consultations.filter(
            Q(patient__nom__icontains=recherche) | Q(patient__prenom__icontains=recherche) |
            Q(medecin__nom__icontains=recherche) | Q(medecin__prenom__icontains=recherche) |
            Q(motif_consultation__icontains=recherche)
        )
    return render(request, "gestion_consultation/liste.html", {"consultations": consultations, "recherche": recherche})


def modifier_consultation(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    if hasattr(consultation, "medecine_generale"):
        instance = consultation.medecine_generale
        form_class = ConsultationGeneraleForm
        titre = "Modifier une consultation générale"
    else:
        instance = get_object_or_404(Ophtalmologie, pk=pk)
        form_class = ConsultationOphtalmologieForm
        titre = "Modifier une consultation d’ophtalmologie"

    form = form_class(request.POST or None, instance=instance)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "La consultation a été mise à jour.")
        return redirect("gestion_consultation:liste_consultations")
    return render(request, "gestion_consultation/formulaire.html", {"form": form, "titre": titre, "retour": "gestion_consultation:liste_consultations"})
