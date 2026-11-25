
from .models import Patient, Medecin

# --- Creer pour Patient ---

def creer_patient(nom, prenom, date_naissance, adresse, numero_telephone, service_origine=''):
    """Crée un nouveau patient."""
    patient = Patient.objects.create(
        nom=nom,
        prenom=prenom,
        date_naissance=date_naissance,
        adresse=adresse,
        numero_telephone=numero_telephone,
        service_origine=service_origine
    )
    return patient







# --- Creer pour Medecin ---

"""Crée un nouveau médecin."""
def creer_medecin(nom, prenom, specialite, numero_telephone, adresse, email, service='generale'):
    """Crée un nouveau médecin avec code d'accès généré automatiquement."""
    medecin = Medecin.objects.create(
        nom=nom,
        prenom=prenom,
        specialite=specialite,
        service=service,
        numero_telephone=numero_telephone,
        adresse=adresse,
        email=email
    )
    return medecin



