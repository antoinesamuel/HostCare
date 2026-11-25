from django import forms

from .models import Cardiologie, Gynecologie, Medecine_generale, Ophtalmologie, Pediatrie


class ConsultationGeneraleForm(forms.ModelForm):
    class Meta:
        model = Medecine_generale
        fields = (
            "patient", "medecin", "date_consultation", "antecedents", "motif_consultation",
            "poids", "taille", "temperature", "IMC", "diagnostic", "traitement_en_cours",
        )
        widgets = {"date_consultation": forms.DateTimeInput(attrs={"type": "datetime-local"})}


class ConsultationOphtalmologieForm(forms.ModelForm):
    class Meta:
        model = Ophtalmologie
        fields = (
            "patient", "medecin", "date_consultation", "antecedents", "motif_consultation",
            "vision_OG", "vision_OD", "tension", "refraction",
        )
        widgets = {"date_consultation": forms.DateTimeInput(attrs={"type": "datetime-local"})}


class ConsultationCardiologieForm(forms.ModelForm):
    class Meta:
        model = Cardiologie
        fields = (
            "patient", "medecin", "date_consultation", "antecedents", "motif_consultation",
            "frequence_cardiaque", "tension_arterielle", "ecg_resultat", "facteurs_risque", "diagnostic", "traitement_prescrit",
        )
        widgets = {"date_consultation": forms.DateTimeInput(attrs={"type": "datetime-local"})}


class ConsultationPediatrieForm(forms.ModelForm):
    class Meta:
        model = Pediatrie
        fields = (
            "patient", "medecin", "date_consultation", "antecedents", "motif_consultation",
            "poids", "taille", "perimetre_cranien", "statut_vaccinal", "developpement_psychomoteur", "diagnostic", "traitement",
        )
        widgets = {"date_consultation": forms.DateTimeInput(attrs={"type": "datetime-local"})}


class ConsultationGynecologieForm(forms.ModelForm):
    class Meta:
        model = Gynecologie
        fields = (
            "patient", "medecin", "date_consultation", "antecedents", "motif_consultation",
            "date_dernieres_regles", "gestite_parite", "motif_gyneco", "echographie", "diagnostic", "traitement",
        )
        widgets = {
            "date_consultation": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "date_dernieres_regles": forms.DateInput(attrs={"type": "date"}),
        }
