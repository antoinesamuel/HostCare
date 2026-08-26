from django.test import TestCase

# Create your tests here.


class GestionUsersViewsTests(TestCase):
    def test_pages_utilisateurs_sont_accessibles(self):
        for url in ("/", "/patients/nouveau/", "/medecins/nouveau/"):
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_creation_patient_depuis_formulaire(self):
        response = self.client.post(
            "/patients/nouveau/",
            {
                "nom": "Dupont", "prenom": "Alice", "date_naissance": "1990-01-15",
                "adresse": "10 rue des Fleurs", "numero_telephone": "0102030405",
            },
        )

        self.assertEqual(response.status_code, 302)
        from .models import Patient
        self.assertTrue(Patient.objects.filter(nom="Dupont", prenom="Alice").exists())

    def test_creation_medecin_depuis_formulaire(self):
        response = self.client.post(
            "/medecins/nouveau/",
            {
                "nom": "Martin", "prenom": "Paul", "specialite": "Généraliste",
                "numero_telephone": "0607080910", "adresse": "12 avenue Victor Hugo",
                "email": "paul.martin@example.com",
            },
        )

        self.assertEqual(response.status_code, 302)
        from .models import Medecin
        self.assertTrue(Medecin.objects.filter(email="paul.martin@example.com").exists())

    def test_recherche_et_modification_patient(self):
        from .models import Patient

        patient = Patient.objects.create(nom="Dupont", prenom="Alice", date_naissance="1990-01-15", adresse="10 rue", numero_telephone="0102030405")
        self.assertContains(self.client.get("/patients/?q=Alice"), "Alice")
        response = self.client.post(f"/patients/{patient.pk}/modifier/", {"nom": "Durand", "prenom": "Alice", "date_naissance": "1990-01-15", "adresse": "10 rue", "numero_telephone": "0102030405"})
        self.assertEqual(response.status_code, 302)
        patient.refresh_from_db()
        self.assertEqual(patient.nom, "Durand")
