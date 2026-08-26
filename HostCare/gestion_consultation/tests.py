from django.test import TestCase

# Create your tests here.


class ConsultationViewsTests(TestCase):
    def setUp(self):
        from gestion_users.models import Medecin, Patient

        self.patient = Patient.objects.create(nom="Dupont", prenom="Alice", date_naissance="1990-01-15", adresse="10 rue des Fleurs", numero_telephone="0102030405")
        self.medecin = Medecin.objects.create(nom="Martin", prenom="Paul", specialite="Généraliste", numero_telephone="0607080910", adresse="12 avenue Victor Hugo", email="paul.martin@example.com")

    def test_pages_consultations_sont_accessibles(self):
        for url in ("/consultations/generale/nouvelle/", "/consultations/ophtalmologie/nouvelle/"):
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_creation_consultation_generale(self):
        response = self.client.post(
            "/consultations/generale/nouvelle/",
            {
                "patient": self.patient.pk, "medecin": self.medecin.pk,
                "date_consultation": "2026-08-26T09:30", "antecedents": "Aucun", "motif_consultation": "Contrôle",
                "poids": 70, "taille": 1.75, "temperature": 37, "IMC": 22.9, "diagnostic": "RAS", "traitement_en_cours": "Aucun",
            },
        )

        self.assertEqual(response.status_code, 302)
        from .models import Medecine_generale
        self.assertEqual(Medecine_generale.objects.count(), 1)

    def test_creation_consultation_ophtalmologie(self):
        response = self.client.post(
            "/consultations/ophtalmologie/nouvelle/",
            {
                "patient": self.patient.pk, "medecin": self.medecin.pk,
                "date_consultation": "2026-08-26T09:30", "antecedents": "Aucun", "motif_consultation": "Bilan",
                "vision_OG": "10/10", "vision_OD": "10/10", "tension": "15", "refraction": "Normale",
            },
        )

        self.assertEqual(response.status_code, 302)
        from .models import Ophtalmologie
        self.assertEqual(Ophtalmologie.objects.count(), 1)

    def test_recherche_et_modification_consultation_generale(self):
        from .models import Medecine_generale

        consultation = Medecine_generale.objects.create(patient=self.patient, medecin=self.medecin, date_consultation="2026-08-26T09:30", antecedents="Aucun", motif_consultation="Contrôle", poids=70, taille=1.75, temperature=37, IMC=22.9)
        self.assertContains(self.client.get("/consultations/?q=Alice"), "Alice")
        response = self.client.post(f"/consultations/{consultation.pk}/modifier/", {"patient": self.patient.pk, "medecin": self.medecin.pk, "date_consultation": "2026-08-26T09:30", "antecedents": "Aucun", "motif_consultation": "Suivi annuel", "poids": 70, "taille": 1.75, "temperature": 37, "IMC": 22.9, "diagnostic": "RAS", "traitement_en_cours": "Aucun"})
        self.assertEqual(response.status_code, 302)
        consultation.refresh_from_db()
        self.assertEqual(consultation.motif_consultation, "Suivi annuel")
