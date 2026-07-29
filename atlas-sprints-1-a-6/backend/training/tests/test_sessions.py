import pytest
from rest_framework.test import APIClient
from accounts.models import AthleteProfile, User
from training.models import TrainingSession


def athlete(email: str) -> User:
    user = User.objects.create_user(email=email, password="Atlas!2026Segura")
    AthleteProfile.objects.create(user=user, display_name="Atleta")
    return user


@pytest.mark.django_db
def test_athlete_can_start_and_complete_catalog_training():
    user = athlete("atleta@atlas.app")
    client = APIClient(); client.force_authenticate(user)
    started = client.post("/api/v1/training/sessions/", {"template_key": "foundation"}, format="json")
    assert started.status_code == 201
    finished = client.patch(f"/api/v1/training/sessions/{started.data['id']}/", {"status": "completed", "duration_minutes": 35, "perceived_exertion": 6}, format="json")
    assert finished.status_code == 200
    assert TrainingSession.objects.get().completed_at is not None


@pytest.mark.django_db
def test_athlete_cannot_complete_another_athletes_session():
    owner = athlete("owner@atlas.app")
    other = athlete("other@atlas.app")
    session = TrainingSession.objects.create(athlete=owner, template_key="foundation", title="Fundamentos técnicos")
    client = APIClient(); client.force_authenticate(other)
    response = client.patch(f"/api/v1/training/sessions/{session.id}/", {"status": "completed", "duration_minutes": 20, "perceived_exertion": 5}, format="json")
    assert response.status_code == 404


@pytest.mark.django_db
def test_completed_training_requires_duration_and_effort():
    user = athlete("validacao@atlas.app")
    session = TrainingSession.objects.create(athlete=user, template_key="foundation", title="Fundamentos técnicos")
    client = APIClient(); client.force_authenticate(user)
    response = client.patch(f"/api/v1/training/sessions/{session.id}/", {"status": "completed"}, format="json")
    assert response.status_code == 400
