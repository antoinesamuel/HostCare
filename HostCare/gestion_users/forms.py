from django import forms

from .models import Medecin, Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ("nom", "prenom", "date_naissance", "adresse", "numero_telephone")
        widgets = {"date_naissance": forms.DateInput(attrs={"type": "date"})}


class MedecinForm(forms.ModelForm):
    class Meta:
        model = Medecin
        fields = ("nom", "prenom", "specialite", "numero_telephone", "adresse", "email")
