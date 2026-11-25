from django.shortcuts import redirect
from django.urls import resolve

class ServiceObligatoireMiddleware:
    """
    Middleware qui vérifie que l'utilisateur est soit un médecin identifié par son code,
    soit l'administrateur en chef connecté.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        url_name = resolve(request.path_info).url_name
        
        # Chemins et routes autorisés sans être connecté
        chemins_exemptes = [
            "/admin/",
            "/static/",
        ]
        routes_exemptees = [
            "accueil",
            "connexion_medecin",
            "connexion_admin",
            "deconnexion_medecin",
        ]

        if any(request.path_info.startswith(chemin) for chemin in chemins_exemptes):
            return self.get_response(request)

        if url_name in routes_exemptees:
            return self.get_response(request)

        # Si c'est l'administrateur connecté, il a accès à tout
        if request.user.is_authenticated and request.user.is_staff:
            return self.get_response(request)

        # Si c'est un médecin connecté avec son code d'accès
        if request.session.get("medecin_id"):
            return self.get_response(request)

        # Sinon, redirection vers la page de sélection de profil
        return redirect("gestion_users:accueil")
