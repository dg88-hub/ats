from locust import HttpUser, task, between
import random

class HealthcareUser(HttpUser):
    """
    Simulates a healthcare provider accessing the system.
    """
    wait_time = between(1, 3)

    @task(3)
    def view_patient_dashboard(self):
        """High frequency task: Viewing dashboard."""
        self.client.get("/dashboard")

    @task(1)
    def search_patient(self):
        """Medium frequency task: Searching for patients."""
        patient_id = random.randint(1000, 9999)
        self.client.get(f"/api/patients/{patient_id}")

    @task(1)
    def post_vitals(self):
        """Write operation: Posting patient vitals."""
        vitals = {
            "patient_id": random.randint(1000, 9999),
            "systolic": random.randint(110, 140),
            "diastolic": random.randint(70, 90)
        }
        self.client.post("/api/vitals", json=vitals)
