from locust import HttpUser, between, task


class UsuarioCine(HttpUser):
    wait_time = between(0.2, 0.5)

    @task
    def reservar(self):
        self.client.post("/reservar", json={"sala": "tradicional", "boletos": 2})

    @task
    def salud(self):
        self.client.get("/health")