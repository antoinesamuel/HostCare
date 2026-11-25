from django.db import models

# Create your models here.

class Patient(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    adresse = models.CharField(max_length=255)
    numero_telephone = models.CharField(max_length=20)
    service_origine = models.CharField(max_length=50, blank=True, default='')

    def __str__(self):
        return f"{self.prenom} {self.nom}"
    
import secrets
import string

class Medecin(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    specialite = models.CharField(max_length=100)
    service = models.CharField(max_length=50, blank=True, default='generale', help_text="Identifiant du service (ex: generale, ophtalmologie, cardiologie...)")
    code_acces = models.CharField(max_length=20, unique=True, blank=True, null=True, help_text="Code d'accès unique généré pour le médecin")
    numero_telephone = models.CharField(max_length=20)
    adresse = models.CharField(max_length=255)
    email = models.EmailField()
    est_actif = models.BooleanField(default=True, help_text="Détermine si le médecin a le droit de se connecter ou s'il est bloqué.")
    date_creation = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    @staticmethod
    def generer_code_unique():
        """Génère un code d'accès aléatoire unique du style HC-MED-7492."""
        caracteres = string.digits
        while True:
            suffixe = "".join(secrets.choice(caracteres) for _ in range(4))
            code = f"MED-{suffixe}"
            if not Medecin.objects.filter(code_acces=code).exists():
                return code

    def save(self, *args, **kwargs):
        if not self.code_acces:
            self.code_acces = self.generer_code_unique()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Dr. {self.prenom} {self.nom} ({self.code_acces})"