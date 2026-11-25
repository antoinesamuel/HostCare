from django.db import models

# Create your models here.
class Consultation (models.Model):
    patient = models.ForeignKey('gestion_users.Patient', on_delete=models.CASCADE)
    medecin = models.ForeignKey('gestion_users.Medecin', on_delete=models.CASCADE)
    date_consultation = models.DateTimeField()
    antecedents=models.CharField(max_length=500, default='')
    motif_consultation=models.CharField(max_length=500, default='')
    
    
    

class Medecine_generale(Consultation):
        poids = models.FloatField()
        taille= models.FloatField()
        temperature = models.FloatField()
        IMC=models.FloatField()
        diagnostic=models.CharField(max_length=500, default='')
        traitement_en_cours=models.CharField(max_length=500, default='')

        def __str__(self):
         return f"Consultation de {self.patient} avec {self.medecin} le {self.date_consultation}"
    

class Ophtalmologie(Consultation):
        vision_OG=models.CharField(max_length=500, default='')
        vision_OD=models.CharField(max_length=500, default='')
        tension=models.CharField(max_length=500, default='')
        refraction=models.CharField(max_length=500, default='')
    
        def __str__(self):
         return f"Consultation d'ophtalmologie de {self.patient} avec {self.medecin} le {self.date_consultation}"


class Cardiologie(Consultation):
        frequence_cardiaque = models.IntegerField(help_text="bpm", null=True, blank=True)
        tension_arterielle = models.CharField(max_length=50, default='', help_text="ex: 120/80")
        ecg_resultat = models.TextField(default='', blank=True, verbose_name="Résultats ECG")
        facteurs_risque = models.CharField(max_length=500, default='', blank=True, help_text="Tabac, Diabète, HTA...")
        diagnostic = models.CharField(max_length=500, default='', blank=True)
        traitement_prescrit = models.TextField(default='', blank=True)

        def __str__(self):
            return f"Consultation de cardiologie de {self.patient} avec {self.medecin} le {self.date_consultation}"


class Pediatrie(Consultation):
        poids = models.FloatField(help_text="kg")
        taille = models.FloatField(help_text="cm")
        perimetre_cranien = models.FloatField(help_text="cm", null=True, blank=True)
        statut_vaccinal = models.CharField(max_length=255, default='', blank=True, help_text="Vaccins à jour / en retard")
        developpement_psychomoteur = models.TextField(default='', blank=True)
        diagnostic = models.CharField(max_length=500, default='')
        traitement = models.TextField(default='', blank=True)

        def __str__(self):
            return f"Consultation pédiatrique de {self.patient} avec {self.medecin} le {self.date_consultation}"


class Gynecologie(Consultation):
        date_dernieres_regles = models.DateField(null=True, blank=True)
        gestite_parite = models.CharField(max_length=100, default='', blank=True, help_text="ex: G2P1")
        motif_gyneco = models.CharField(max_length=255, default='', help_text="Suivi grossesse, frottis, contraception...")
        echographie = models.TextField(default='', blank=True, verbose_name="Notes échographie")
        diagnostic = models.CharField(max_length=500, default='')
        traitement = models.TextField(default='', blank=True)

        def __str__(self):
            return f"Consultation gynécologique de {self.patient} avec {self.medecin} le {self.date_consultation}"

    

       
     

     
