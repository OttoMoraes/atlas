import pytest
from rest_framework.test import APIClient
from accounts.models import AthleteProfile, User
from training.models import TrainingSession


@pytest.mark.django_db
def test_weekly_report_is_scoped_to_current_athlete():
    user = User.objects.create_user(email="evolucao@atlas.app", password="Atlas!2026Segura")
    other = User.objects.create_user(email="outro@atlas.app", password="Atlas!2026Segura")
    AthleteProfile.objects.create(user=user, display_name="Evolução")
    AthleteProfile.objects.create(user=other, display_name="Outro")
    TrainingSession.objects.create(athlete=other, template_key="foundation", title="Outro treino", status="completed", duration_minutes=30, perceived_exertion=5)
    client = APIClient(); client.force_authenticate(user)
    response = client.get("/api/v1/insights/weekly-report/")
    assert response.status_code == 200
    assert response.data["metrics"]["training"]["completed_sessions"] == 0


@pytest.mark.django_db
def test_export_never_includes_password_data():
    user = User.objects.create_user(email="exportar@atlas.app", password="Atlas!2026Segura")
    AthleteProfile.objects.create(user=user, display_name="Exportar")
    client = APIClient(); client.force_authenticate(user)
    response = client.get("/api/v1/privacy/export/")
    assert response.status_code == 200
    assert "password" not in str(response.data)
