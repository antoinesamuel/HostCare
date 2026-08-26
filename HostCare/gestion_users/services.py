
from .models import Patient, Medecin

# --- Creer pour Patient ---

def creer_patient(nom, prenom, date_naissance, adresse, numero_telephone):
    """Crée un nouveau patient."""
    patient = Patient.objects.create(
        nom=nom,
        prenom=prenom,
        date_naissance=date_naissance,
        adresse=adresse,
        numero_telephone=numero_telephone
    )
    return patient







# --- Creer pour Medecin ---

"""Crée un nouveau médecin."""
def creer_medecin(nom, prenom, specialite, numero_telephone, adresse, email):
    
    medecin = Medecin.objects.create(
        nom=nom,
        prenom=prenom,
        specialite=specialite,
        numero_telephone=numero_telephone,
        adresse=adresse,
        email=email
    )
    return medecin



