from locust import HttpUser, task, between
import random

class HealthcareLoadTest(HttpUser):
    """Load test scenarios for Healthcare API"""
    wait_time = between(1, 3)

    @task(3)
    def get_patients(self):
        self.client.get("/v1/patients")

    @task(1)
    def create_appointment(self):
        self.client.post("/v1/appointments", json={
            "patient_id": random.randint(1, 1000),
            "date": "2024-01-01"
        })
