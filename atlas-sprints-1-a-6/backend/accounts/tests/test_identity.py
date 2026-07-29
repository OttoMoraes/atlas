from datetime import date
import pytest
from rest_framework.test import APIClient
from accounts.models import Consent, User


@pytest.mark.django_db
def test_registration_creates_profile_and_required_consents():
    response = APIClient().post("/api/v1/auth/register/", {"email": "atleta@atlas.app", "password": "Atlas!2026Segura", "display_name": "Lucas", "accepted_terms": True, "accepted_privacy": True}, format="json")
    assert response.status_code == 201
    user = User.objects.get(email="atleta@atlas.app")
    assert user.athlete_profile.display_name == "Lucas"
    assert Consent.objects.filter(user=user, granted=True).count() == 2


@pytest.mark.django_db
def test_registration_requires_terms_and_privacy():
    response = APIClient().post("/api/v1/auth/register/", {"email": "atleta@atlas.app", "password": "Atlas!2026Segura", "display_name": "Lucas", "accepted_terms": False, "accepted_privacy": True}, format="json")
    assert response.status_code == 400


@pytest.mark.django_db
def test_profile_requires_authentication():
    assert APIClient().get("/api/v1/me/profile/").status_code == 401


@pytest.mark.django_db
def test_profile_rejects_athlete_younger_than_16():
    user = User.objects.create_user(email="novo@atlas.app", password="Atlas!2026Segura")
    from accounts.models import AthleteProfile
    AthleteProfile.objects.create(user=user, display_name="Novo")
    client = APIClient(); client.force_authenticate(user)
    response = client.patch("/api/v1/me/profile/", {"birth_date": date.today().isoformat()}, format="json")
    assert response.status_code == 400
