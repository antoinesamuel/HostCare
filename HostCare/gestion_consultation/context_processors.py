from .domaines import DOMAINES_MEDICAUX, get_domaine_actif

def domaines_context(request):
    """Injecte le domaine actif, la liste des domaines et le médecin connecté."""
    domaine_actif = get_domaine_actif(request)
    return {
        "DOMAINES_MEDICAUX": DOMAINES_MEDICAUX,
        "domaine_actif": domaine_actif,
        "medecin_id": request.session.get("medecin_id"),
        "medecin_nom": request.session.get("medecin_nom"),
    }
