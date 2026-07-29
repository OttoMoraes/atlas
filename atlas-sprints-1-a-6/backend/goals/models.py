import uuid
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Goal(models.Model):
    class Type(models.TextChoices):
        CONSISTENCY = "consistency", "Constância"
        FITNESS = "fitness", "Condicionamento"
        TECHNIQUE = "technique", "Técnica"
        RECOVERY = "recovery", "Recuperação"

    class Status(models.TextChoices):
        ACTIVE = "active", "Ativa"
        COMPLETED = "completed", "Concluída"
        ARCHIVED = "archived", "Arquivada"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    athlete = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="goals")
    title = models.CharField(max_length=120)
    goal_type = models.CharField(max_length=20, choices=Type.choices)
    target_value = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    current_value = models.PositiveIntegerField(default=0)
    unit = models.CharField(max_length=24, default="sessões")
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["due_date", "-created_at"]

