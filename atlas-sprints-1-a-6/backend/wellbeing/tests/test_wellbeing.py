from datetime import timedelta
import pytest
from django.utils import timezone
from rest_framework.test import APIClient
from accounts.models import AthleteProfile, User


def athlete() -> User:
    user = User.objects.create_user(email="atleta.bemestar@atlas.app", password="Atlas!2026Segura")
    AthleteProfile.objects.create(user=user, display_name="Atleta")
    return user


@pytest.mark.django_db
def test_athlete_can_create_only_one_daily_checkin():
    client = APIClient(); client.force_authenticate(athlete())
    payload = {"date": str(timezone.localdate()), "sleep_hours": "7.5", "recovery": 3, "pain": 2, "mood": 4}
    assert client.post("/api/v1/wellbeing/check-ins/", payload, format="json").status_code == 201
    assert client.post("/api/v1/wellbeing/check-ins/", payload, format="json").status_code == 400


@pytest.mark.django_db
def test_checkin_does_not_accept_future_date():
    client = APIClient(); client.force_authenticate(athlete())
    payload = {"date": str(timezone.localdate() + timedelta(days=1)), "sleep_hours": "7.5", "recovery": 3, "pain": 2}
    assert client.post("/api/v1/wellbeing/check-ins/", payload, format="json").status_code == 400


@pytest.mark.django_db
def test_notification_preferences_are_created_per_athlete():
    client = APIClient(); client.force_authenticate(athlete())
    response = client.get("/api/v1/notifications/preferences/")
    assert response.status_code == 200
    assert response.data["wellbeing_reminders"] is True
