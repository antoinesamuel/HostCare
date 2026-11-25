from django import forms

from .models import Medecin, Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ("nom", "prenom", "date_naissance", "adresse", "numero_telephone")
        widgets = {"date_naissance": forms.DateInput(attrs={"type": "date"})}


SERVICE_CHOICES = (
    ("generale", "🩺 Médecine Générale"),
    ("ophtalmologie", "👁️ Ophtalmologie"),
    ("cardiologie", "❤️ Cardiologie"),
    ("pediatrie", "👶 Pédiatrie"),
    ("gynecologie", "🌸 Gynécologie"),
)


class MedecinForm(forms.ModelForm):
    service = forms.ChoiceField(choices=SERVICE_CHOICES, label="Service / Pôle d'affectation")

    class Meta:
        model = Medecin
        fields = ("nom", "prenom", "specialite", "service", "numero_telephone", "adresse", "email")
