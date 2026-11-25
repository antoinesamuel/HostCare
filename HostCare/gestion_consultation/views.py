from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .domaines import DOMAINES_MEDICAUX, get_domaine_actif
from .forms import (
    ConsultationCardiologieForm,
    ConsultationGeneraleForm,
    ConsultationGynecologieForm,
    ConsultationOphtalmologieForm,
    ConsultationPediatrieForm,
)
from .models import (
    Cardiologie,
    Consultation,
    Gynecologie,
    Medecine_generale,
    Ophtalmologie,
    Pediatrie,
)
from .services import create_Consultation


def selectionner_domaine(request, domaine_id=None):
    """Permet de basculer sur un domaine médical spécifique ou de réinitialiser le choix."""
    if domaine_id in DOMAINES_MEDICAUX:
        request.session["domaine_actif"] = domaine_id
        messages.success(request, f"Service actif : {DOMAINES_MEDICAUX[domaine_id]['nom']}.")
        return redirect("gestion_users:accueil")
    elif domaine_id == "tous" or domaine_id is None:
        if "domaine_actif" in request.session:
            del request.session["domaine_actif"]
        messages.info(request, "Veuillez sélectionner un service.")
        return redirect("gestion_users:accueil")
    return redirect("gestion_users:accueil")


def _form_avec_patient(form_class, request):
    initial_data = {}
    patient_id = request.GET.get("patient")
    if patient_id:
        initial_data["patient"] = patient_id

    # Si un médecin est connecté, on pré-sélectionne son identifiant
    medecin_id = request.session.get("medecin_id")
    if medecin_id:
        initial_data["medecin"] = medecin_id

    return form_class(request.POST or None, initial=initial_data)


def creer_consultation_generale(request):
    form = _form_avec_patient(ConsultationGeneraleForm, request)
    if request.method == "POST" and form.is_valid():
        donnees = {**form.cleaned_data, "type_consultation": "generale"}
        create_Consultation(donnees)
        messages.success(request, "La consultation générale a été créée.")
        return redirect("gestion_consultation:liste_consultations")
    return render(request, "gestion_consultation/formulaire.html", {
        "form": form,
        "titre": "Créer une consultation générale",
        "retour": "gestion_consultation:liste_consultations"
    })


def creer_consultation_ophtalmologie(request):
    form = _form_avec_patient(ConsultationOphtalmologieForm, request)
    if request.method == "POST" and form.is_valid():
        donnees = {**form.cleaned_data, "type_consultation": "ophtalmologie"}
        create_Consultation(donnees)
        messages.success(request, "La consultation d’ophtalmologie a été créée.")
        return redirect("gestion_consultation:liste_consultations")
    return render(request, "gestion_consultation/formulaire.html", {
        "form": form,
        "titre": "Créer une consultation d’ophtalmologie",
        "retour": "gestion_consultation:liste_consultations"
    })


def creer_consultation_cardiologie(request):
    form = _form_avec_patient(ConsultationCardiologieForm, request)
    if request.method == "POST" and form.is_valid():
        donnees = {**form.cleaned_data, "type_consultation": "cardiologie"}
        create_Consultation(donnees)
        messages.success(request, "La consultation de cardiologie a été créée.")
        return redirect("gestion_consultation:liste_consultations")
    return render(request, "gestion_consultation/formulaire.html", {
        "form": form,
        "titre": "Créer une consultation de cardiologie",
        "retour": "gestion_consultation:liste_consultations"
    })


def creer_consultation_pediatrie(request):
    form = _form_avec_patient(ConsultationPediatrieForm, request)
    if request.method == "POST" and form.is_valid():
        donnees = {**form.cleaned_data, "type_consultation": "pediatrie"}
        create_Consultation(donnees)
        messages.success(request, "La consultation pédiatrique a été créée.")
        return redirect("gestion_consultation:liste_consultations")
    return render(request, "gestion_consultation/formulaire.html", {
        "form": form,
        "titre": "Créer une consultation pédiatrique",
        "retour": "gestion_consultation:liste_consultations"
    })


def creer_consultation_gynecologie(request):
    form = _form_avec_patient(ConsultationGynecologieForm, request)
    if request.method == "POST" and form.is_valid():
        donnees = {**form.cleaned_data, "type_consultation": "gynecologie"}
        create_Consultation(donnees)
        messages.success(request, "La consultation gynécologique a été créée.")
        return redirect("gestion_consultation:liste_consultations")
    return render(request, "gestion_consultation/formulaire.html", {
        "form": form,
        "titre": "Créer une consultation gynécologique",
        "retour": "gestion_consultation:liste_consultations"
    })


def liste_consultations(request):
    recherche = request.GET.get("q", "").strip()
    domaine_filtre = request.GET.get("domaine")

    # Si pas de filtre GET explicite, on utilise le domaine en session
    if not domaine_filtre:
        domaine_actif = get_domaine_actif(request)
        if domaine_actif:
            domaine_filtre = domaine_actif["id"]

    consultations = Consultation.objects.select_related("patient", "medecin").order_by("-date_consultation")

    if domaine_filtre and domaine_filtre in DOMAINES_MEDICAUX:
        attr = DOMAINES_MEDICAUX[domaine_filtre]["model_attr"]
        consultations = consultations.filter(**{f"{attr}__isnull": False})

    if recherche:
        consultations = consultations.filter(
            Q(patient__nom__icontains=recherche) | Q(patient__prenom__icontains=recherche) |
            Q(medecin__nom__icontains=recherche) | Q(medecin__prenom__icontains=recherche) |
            Q(motif_consultation__icontains=recherche)
        )

    # Déterminer l'URL du bouton "+ Nouvelle consultation"
    if domaine_filtre and domaine_filtre in DOMAINES_MEDICAUX:
        url_nouvelle = DOMAINES_MEDICAUX[domaine_filtre]["url_nouvelle"]
    else:
        url_nouvelle = "gestion_consultation:creer_generale"

    return render(request, "gestion_consultation/liste.html", {
        "consultations": consultations,
        "recherche": recherche,
        "domaine_filtre": domaine_filtre,
        "url_nouvelle": url_nouvelle,
    })


def modifier_consultation(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)

    if hasattr(consultation, "medecine_generale"):
        instance = consultation.medecine_generale
        form_class = ConsultationGeneraleForm
        titre = "Modifier une consultation générale"
    elif hasattr(consultation, "ophtalmologie"):
        instance = consultation.ophtalmologie
        form_class = ConsultationOphtalmologieForm
        titre = "Modifier une consultation d’ophtalmologie"
    elif hasattr(consultation, "cardiologie"):
        instance = consultation.cardiologie
        form_class = ConsultationCardiologieForm
        titre = "Modifier une consultation de cardiologie"
    elif hasattr(consultation, "pediatrie"):
        instance = consultation.pediatrie
        form_class = ConsultationPediatrieForm
        titre = "Modifier une consultation pédiatrique"
    elif hasattr(consultation, "gynecologie"):
        instance = consultation.gynecologie
        form_class = ConsultationGynecologieForm
        titre = "Modifier une consultation gynécologique"
    else:
        instance = consultation
        form_class = ConsultationGeneraleForm
        titre = "Modifier une consultation"

    form = form_class(request.POST or None, instance=instance)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "La consultation a été mise à jour.")
        return redirect("gestion_consultation:liste_consultations")
    return render(request, "gestion_consultation/formulaire.html", {
        "form": form,
        "titre": titre,
        "retour": "gestion_consultation:liste_consultations"
    })
