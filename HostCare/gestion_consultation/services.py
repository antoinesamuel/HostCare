

from gestion_consultation.models import Consultation, Medecine_generale, Ophtalmologie

def create_Consultation(donnees):
    """
    Crée une consultation en fonction de son type.
    'donnees' est un dictionnaire (ex: request.POST) qui contient les champs.
    """
    # 1. On récupère le type de consultation depuis les données du formulaire
    type_consultation = donnees.get('type_consultation')
    
    # 2. On prépare les données communes (de la classe mère)
    # On suppose que les ID des patients et médecins sont envoyés dans les données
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

    # 3. On crée l'objet enfant directement avec les données communes + ses données spécifiques
    if type_consultation == 'generale':
        consultation = Medecine_generale.objects.create(
            **donnees_communes, # On injecte les données du parent
            poids=donnees.get('poids'),
            taille=donnees.get('taille'),
            temperature=donnees.get('temperature'),
            IMC=donnees.get('IMC'),
            diagnostic=donnees.get('diagnostic', ''),
            traitement_en_cours=donnees.get('traitement_en_cours', '')
        )
        return consultation

    elif type_consultation == 'ophtalmologie':
        consultation = Ophtalmologie.objects.create(
            **donnees_communes, # On injecte les données du parent
            vision_OG=donnees.get('vision_OG', ''),
            vision_OD=donnees.get('vision_OD', ''),
            tension=donnees.get('tension', ''),
            refraction=donnees.get('refraction', '')
        )
        return consultation

    else:
        raise ValueError("Type de consultation inconnu")




