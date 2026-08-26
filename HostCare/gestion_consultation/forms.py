from django import forms

from .models import Medecine_generale, Ophtalmologie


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
