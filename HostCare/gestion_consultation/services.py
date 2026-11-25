from gestion_consultation.models import (
    Cardiologie,
    Consultation,
    Gynecologie,
    Medecine_generale,
    Ophtalmologie,
    Pediatrie,
)

def create_Consultation(donnees):
    """
    Crée une consultation en fonction de son type.
    'donnees' est un dictionnaire qui contient les champs.
    """
    type_consultation = donnees.get('type_consultation')
    
    donnees_communes = {
        'patient': donnees.get('patient'),
        'medecin': donnees.get('medecin'),
        'date_consultation': donnees.get('date_consultation'),
        'antecedents': donnees.get('antecedents', ''),
        'motif_consultation': donnees.get('motif_consultation', ''),
    }
    if donnees_communes['patient'] is None:
        donnees_communes['patient_id'] = donnees.get('patient_id')
        del donnees_communes['patient']
    if donnees_communes['medecin'] is None:
        donnees_communes['medecin_id'] = donnees.get('medecin_id')
        del donnees_communes['medecin']

    if type_consultation == 'generale':
        return Medecine_generale.objects.create(
            **donnees_communes,
            poids=donnees.get('poids'),
            taille=donnees.get('taille'),
            temperature=donnees.get('temperature'),
            IMC=donnees.get('IMC'),
            diagnostic=donnees.get('diagnostic', ''),
            traitement_en_cours=donnees.get('traitement_en_cours', '')
        )

    elif type_consultation == 'ophtalmologie':
        return Ophtalmologie.objects.create(
            **donnees_communes,
            vision_OG=donnees.get('vision_OG', ''),
            vision_OD=donnees.get('vision_OD', ''),
            tension=donnees.get('tension', ''),
            refraction=donnees.get('refraction', '')
        )

    elif type_consultation == 'cardiologie':
        return Cardiologie.objects.create(
            **donnees_communes,
            frequence_cardiaque=donnees.get('frequence_cardiaque'),
            tension_arterielle=donnees.get('tension_arterielle', ''),
            ecg_resultat=donnees.get('ecg_resultat', ''),
            facteurs_risque=donnees.get('facteurs_risque', ''),
            diagnostic=donnees.get('diagnostic', ''),
            traitement_prescrit=donnees.get('traitement_prescrit', '')
        )

    elif type_consultation == 'pediatrie':
        return Pediatrie.objects.create(
            **donnees_communes,
            poids=donnees.get('poids'),
            taille=donnees.get('taille'),
            perimetre_cranien=donnees.get('perimetre_cranien'),
            statut_vaccinal=donnees.get('statut_vaccinal', ''),
            developpement_psychomoteur=donnees.get('developpement_psychomoteur', ''),
            diagnostic=donnees.get('diagnostic', ''),
            traitement=donnees.get('traitement', '')
        )

    elif type_consultation == 'gynecologie':
        return Gynecologie.objects.create(
            **donnees_communes,
            date_dernieres_regles=donnees.get('date_dernieres_regles'),
            gestite_parite=donnees.get('gestite_parite', ''),
            motif_gyneco=donnees.get('motif_gyneco', ''),
            echographie=donnees.get('echographie', ''),
            diagnostic=donnees.get('diagnostic', ''),
            traitement=donnees.get('traitement', '')
        )

    else:
        raise ValueError(f"Type de consultation inconnu: {type_consultation}")
