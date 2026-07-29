import uuid
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    username = None
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS: list[str] = []


class AthleteProfile(models.Model):
    class Position(models.TextChoices):
        GOALKEEPER = "goalkeeper", "Goleiro"
        DEFENDER = "defender", "Defensor"
        MIDFIELDER = "midfielder", "Meio-campista"
        FORWARD = "forward", "Atacante"

    class Experience(models.TextChoices):
        BEGINNER = "beginner", "Iniciante"
        DEVELOPMENT = "development", "Em formação"
        COMPETITIVE = "competitive", "Competitivo"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="athlete_profile")
    display_name = models.CharField(max_length=80)
    birth_date = models.DateField(null=True, blank=True)
    position = models.CharField(max_length=20, choices=Position.choices, blank=True)
    experience_level = models.CharField(max_length=20, choices=Experience.choices, blank=True)
    weekly_availability = models.PositiveSmallIntegerField(default=3, validators=[MinValueValidator(1), MaxValueValidator(7)])
    onboarding_completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Consent(models.Model):
    class Type(models.TextChoices):
        TERMS = "terms", "Termos de uso"
        PRIVACY = "privacy", "Política de privacidade"
        AI = "ai", "Atlas IA"
        MEDIA = "media", "Mídia e compartilhamento"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="consents")
    consent_type = models.CharField(max_length=20, choices=Type.choices)
    policy_version = models.CharField(max_length=32)
    granted = models.BooleanField()
    recorded_at = models.DateTimeField(auto_now_add=True)
    revoked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "consent_type", "policy_version"], name="unique_consent_version")]

