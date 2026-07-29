import pytest
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_liveness_and_readiness_expose_no_sensitive_data():
    client = APIClient()
    live = client.get("/health/live/")
    ready = client.get("/health/ready/")
    assert live.status_code == 200 and live.data == {"status": "ok"}
    assert ready.status_code == 200 and ready.data == {"status": "ready", "database": "ok"}
    assert live["X-Request-ID"]
