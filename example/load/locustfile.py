"""Load test for the articles API.
Run: locust -f load/locustfile.py --host=http://127.0.0.1:8000   (UI on :8089)
"""
from locust import HttpUser, task, between


class ApiUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def list_articles(self):
        self.client.get("/articles")

    @task(1)
    def read_article(self):
        self.client.get("/articles/1")

    @task(1)
    def create_article(self):
        self.client.post("/articles", json={"title": "Test", "content": "Body"})
