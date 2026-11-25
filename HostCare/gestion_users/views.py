from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import MedecinForm, PatientForm
from .models import Medecin, Patient
from .services import creer_medecin, creer_patient


def accueil(request):
    is_admin = request.user.is_authenticated and request.user.is_staff
    medecin_id = request.session.get("medecin_id")
    medecin = None
    if medecin_id:
        medecin = Medecin.objects.filter(pk=medecin_id).first()

    # Si c'est l'administrateur, calcul des indicateurs de l'établissement
    total_medecins = 0
    total_patients = 0
    total_consultations = 0
    if is_admin:
        from gestion_consultation.models import Consultation
        total_medecins = Medecin.objects.count()
        total_patients = Patient.objects.count()
        total_consultations = Consultation.objects.count()

    mode = request.GET.get("mode") # "medecin" ou "admin"

    return render(request, "gestion_users/accueil.html", {
        "medecin_connecte": medecin,
        "is_admin": is_admin,
        "mode": mode,
        "total_medecins": total_medecins,
        "total_patients": total_patients,
        "total_consultations": total_consultations,
    })


def connexion_admin(request):
    """Permet à l'Administrateur en chef de se connecter."""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            request.session.pop("medecin_id", None)
            request.session.pop("medecin_nom", None)
            request.session["is_admin"] = True
            request.session["domaine_actif"] = "generale"
            messages.success(request, f"Session Administrateur ouverte avec succès ({user.username}).")
            return redirect("gestion_users:accueil")
        else:
            messages.error(request, "Identifiant ou mot de passe incorrect.")
            return redirect(f"{reverse('gestion_users:accueil')}?mode=admin")

    return redirect(f"{reverse('gestion_users:accueil')}?mode=admin")


def connexion_medecin(request):
    """Permet à un médecin de se connecter avec son code d'accès unique."""
    if request.method == "POST":
        code = request.POST.get("code_acces", "").strip().upper()
        if not code.startswith("MED-") and len(code) == 4 and code.isdigit():
            code = f"MED-{code}"

        medecin = Medecin.objects.filter(code_acces=code).first()
        if medecin:
            if not medecin.est_actif:
                messages.error(request, f"L'accès pour le Dr. {medecin.prenom} {medecin.nom} a été suspendu par l'administrateur.")
                return redirect(f"{reverse('gestion_users:accueil')}?mode=medecin")

            request.session["medecin_id"] = medecin.pk
            request.session["medecin_nom"] = f"Dr. {medecin.prenom} {medecin.nom}"
            request.session["domaine_actif"] = medecin.service or "generale"
            request.session["is_admin"] = False

            from gestion_consultation.domaines import DOMAINES_MEDICAUX
            nom_service = DOMAINES_MEDICAUX.get(medecin.service, {}).get("nom", medecin.service)

            messages.success(request, f"Bienvenue {request.session['medecin_nom']} ! Service actif : {nom_service}.")
            return redirect("gestion_users:accueil")
        else:
            messages.error(request, f"Code d'accès « {code} » introuvable. Veuillez vérifier votre code.")
            return redirect(f"{reverse('gestion_users:accueil')}?mode=medecin")

    return redirect(f"{reverse('gestion_users:accueil')}?mode=medecin")


def deconnexion_medecin(request):
    """Déconnecte le praticien ou l'administrateur et réaffiche la sélection de profil."""
    nom = request.session.get("medecin_nom")
    if request.user.is_authenticated:
        logout(request)
    request.session.flush()
    if nom:
        messages.info(request, f"Session de {nom} fermée.")
    else:
        messages.info(request, "Session fermée avec succès.")
    return redirect("gestion_users:accueil")


def creer_patient_vue(request):
    form = PatientForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        domaine_id = request.session.get("domaine_actif", "")
        patient = creer_patient(**form.cleaned_data, service_origine=domaine_id)
        messages.success(request, f"Le patient {patient.prenom} {patient.nom} a été créé avec succès.")
        if "enregistrer_et_consulter" in request.POST:
            from gestion_consultation.domaines import DOMAINES_MEDICAUX
            domaine_info = DOMAINES_MEDICAUX.get(domaine_id, DOMAINES_MEDICAUX["generale"])
            url = reverse(domaine_info["url_nouvelle"])
            return redirect(f"{url}?patient={patient.pk}")
        return redirect("gestion_users:liste_patients")
    return render(request, "gestion_users/formulaire.html", {"form": form, "titre": "Créer un patient", "retour": "gestion_users:liste_patients"})


def creer_medecin_vue(request):
    form = MedecinForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        medecin = creer_medecin(**form.cleaned_data)
        messages.success(request, f"Le médecin Dr. {medecin.prenom} {medecin.nom} a été créé avec le code d'accès : {medecin.code_acces}")
        return redirect("gestion_users:liste_medecins")
    return render(request, "gestion_users/formulaire.html", {"form": form, "titre": "Créer un médecin", "retour": "gestion_users:liste_medecins"})


def liste_patients(request):
    recherche = request.GET.get("q", "").strip()
    is_admin = request.user.is_authenticated and request.user.is_staff
    vue_globale = (request.GET.get("tous") == "1") or is_admin
    domaine_id = request.session.get("domaine_actif")

    patients = Patient.objects.all().order_by("nom", "prenom")

    # Si c'est un médecin connecté dans un service et qu'il ne demande pas la vue globale
    if not is_admin and domaine_id and not vue_globale:
        from gestion_consultation.domaines import DOMAINES_MEDICAUX
        domaine_info = DOMAINES_MEDICAUX.get(domaine_id)
        if domaine_info:
            attr = domaine_info["model_attr"]
            patients = patients.filter(
                Q(service_origine=domaine_id) |
                Q(**{f"consultation__{attr}__isnull": False})
            ).distinct()

    if recherche:
        patients = patients.filter(
            Q(nom__icontains=recherche) | Q(prenom__icontains=recherche) |
            Q(numero_telephone__icontains=recherche)
        )
    return render(request, "gestion_users/liste.html", {
        "titre": "Patients",
        "objets": patients,
        "recherche": recherche,
        "type": "patient",
        "vue_globale": vue_globale,
    })


def modifier_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    form = PatientForm(request.POST or None, instance=patient)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Le patient a été mis à jour.")
        return redirect("gestion_users:liste_patients")
    return render(request, "gestion_users/formulaire.html", {
        "form": form,
        "titre": "Modifier un patient",
        "retour": "gestion_users:liste_patients",
        "supprimer_url": "gestion_users:supprimer_patient",
        "objet": patient
    })


def supprimer_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        nom_complet = f"{patient.prenom} {patient.nom}"
        patient.delete()
        messages.success(request, f"Le patient {nom_complet} a été supprimé.")
        return redirect("gestion_users:liste_patients")
    return render(request, "gestion_users/confirmer_suppression.html", {
        "titre": "Supprimer un patient",
        "objet": patient,
        "retour": "gestion_users:liste_patients"
    })


def liste_medecins(request):
    recherche = request.GET.get("q", "").strip()
    medecins = Medecin.objects.all().order_by("nom", "prenom")
    if recherche:
        medecins = medecins.filter(
            Q(nom__icontains=recherche) | Q(prenom__icontains=recherche) |
            Q(specialite__icontains=recherche) | Q(email__icontains=recherche) |
            Q(code_acces__icontains=recherche)
        )
    return render(request, "gestion_users/liste.html", {
        "titre": "Médecins & Codes d'accès",
        "objets": medecins,
        "recherche": recherche,
        "type": "medecin",
    })


def modifier_medecin(request, pk):
    medecin = get_object_or_404(Medecin, pk=pk)
    form = MedecinForm(request.POST or None, instance=medecin)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Le médecin a été mis à jour.")
        return redirect("gestion_users:liste_medecins")
    return render(request, "gestion_users/formulaire.html", {
        "form": form,
        "titre": "Modifier un médecin",
        "retour": "gestion_users:liste_medecins",
        "supprimer_url": "gestion_users:supprimer_medecin",
        "objet": medecin,
    })


def toggle_actif_medecin(request, pk):
    """Permet à l'Administrateur de bloquer ou débloquer l'activité d'un médecin."""
    if request.method == "POST":
        medecin = get_object_or_404(Medecin, pk=pk)
        medecin.est_actif = not medecin.est_actif
        medecin.save()
        action = "activé" if medecin.est_actif else "bloqué"
        messages.success(request, f"L'accès du Dr. {medecin.prenom} {medecin.nom} a été {action}.")
    return redirect("gestion_users:liste_medecins")


def supprimer_medecin(request, pk):
    """Permet à l'Administrateur de supprimer définitivement un médecin."""
    medecin = get_object_or_404(Medecin, pk=pk)
    if request.method == "POST":
        nom_complet = f"Dr. {medecin.prenom} {medecin.nom}"
        medecin.delete()
        messages.success(request, f"Le médecin {nom_complet} a été supprimé.")
        return redirect("gestion_users:liste_medecins")
    return render(request, "gestion_users/confirmer_suppression.html", {
        "titre": "Supprimer un médecin",
        "objet": medecin,
        "retour": "gestion_users:liste_medecins"
    })
