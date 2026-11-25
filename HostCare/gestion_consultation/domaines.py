DOMAINES_MEDICAUX = {
    "generale": {
        "id": "generale",
        "nom": "Médecine Générale",
        "icon": "🩺",
        "description": "Consultations généralistes, constantes, diagnostics courants et bilans de santé.",
        "url_nouvelle": "gestion_consultation:creer_generale",
        "model_attr": "medecine_generale",
    },
    "ophtalmologie": {
        "id": "ophtalmologie",
        "nom": "Ophtalmologie",
        "icon": "👁️",
        "description": "Examen de la vue, acuité visuelle, réfraction et tension oculaire.",
        "url_nouvelle": "gestion_consultation:creer_ophtalmologie",
        "model_attr": "ophtalmologie",
    },
    "cardiologie": {
        "id": "cardiologie",
        "nom": "Cardiologie",
        "icon": "❤️",
        "description": "Suivi cardiovasculaire, électrocardiogramme (ECG), tension artérielle et facteurs de risque.",
        "url_nouvelle": "gestion_consultation:creer_cardiologie",
        "model_attr": "cardiologie",
    },
    "pediatrie": {
        "id": "pediatrie",
        "nom": "Pédiatrie",
        "icon": "👶",
        "description": "Suivi des nourrissons et enfants, croissance, développement et calendrier vaccinal.",
        "url_nouvelle": "gestion_consultation:creer_pediatrie",
        "model_attr": "pediatrie",
    },
    "gynecologie": {
        "id": "gynecologie",
        "nom": "Gynécologie",
        "icon": "🌸",
        "description": "Santé féminine, suivi obstétrique, grossesses, frottis et contraception.",
        "url_nouvelle": "gestion_consultation:creer_gynecologie",
        "model_attr": "gynecologie",
    },
}

def get_domaine_actif(request):
    """Retourne le domaine actif stocké en session, ou None."""
    domaine_id = request.session.get("domaine_actif")
    return DOMAINES_MEDICAUX.get(domaine_id)
