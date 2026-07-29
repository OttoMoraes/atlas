from datetime import timedelta
import pytest
from django.utils import timezone
from rest_framework.test import APIClient
from accounts.models import AthleteProfile, User


@pytest.mark.django_db
def test_athlete_can_create_future_goal():
    user = User.objects.create_user(email="marina@atlas.app", password="Atlas!2026Segura")
    AthleteProfile.objects.create(user=user, display_name="Marina")
    client = APIClient()
    client.force_authenticate(user)
    response = client.post("/api/v1/goals/", {"title": "Treinar com constância", "goal_type": "consistency", "target_value": 12, "unit": "sessões", "due_date": str(timezone.localdate() + timedelta(days=30))}, format="json")
    assert response.status_code == 201
    assert response.data["progress_percent"] == 0


@pytest.mark.django_db
def test_dashboard_only_returns_own_goal():
    first = User.objects.create_user(email="a@atlas.app", password="Atlas!2026Segura")
    second = User.objects.create_user(email="b@atlas.app", password="Atlas!2026Segura")
    AthleteProfile.objects.create(user=first, display_name="A")
    AthleteProfile.objects.create(user=second, display_name="B")
    client = APIClient(); client.force_authenticate(first)
    response = client.get("/api/v1/insights/dashboard/")
    assert response.status_code == 200
    assert response.data["primary_goal"] is None


@pytest.mark.django_db
def test_progress_marks_goal_complete_at_target():
    user = User.objects.create_user(email="meta@atlas.app", password="Atlas!2026Segura")
    AthleteProfile.objects.create(user=user, display_name="Meta")
    client = APIClient(); client.force_authenticate(user)
    created = client.post("/api/v1/goals/", {"title": "Constância", "goal_type": "consistency", "target_value": 2, "unit": "sessões", "due_date": str(timezone.localdate() + timedelta(days=20))}, format="json")
    response = client.post(f"/api/v1/goals/{created.data['id']}/progress/", {"increment": 2}, format="json")
    assert response.status_code == 200
    assert response.data["status"] == "completed"
