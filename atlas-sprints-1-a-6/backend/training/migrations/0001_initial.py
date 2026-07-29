import django.core.validators
import django.db.models.deletion
import uuid
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [migrations.CreateModel(name="TrainingSession", fields=[
        ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
        ("template_key", models.CharField(max_length=50)), ("title", models.CharField(max_length=120)),
        ("status", models.CharField(choices=[("in_progress", "Em andamento"), ("completed", "Concluído"), ("cancelled", "Cancelado")], default="in_progress", max_length=20)),
        ("started_at", models.DateTimeField(auto_now_add=True)), ("completed_at", models.DateTimeField(blank=True, null=True)),
        ("duration_minutes", models.PositiveSmallIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(300)])),
        ("perceived_exertion", models.PositiveSmallIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(10)])),
        ("notes", models.TextField(blank=True, max_length=1000)), ("created_at", models.DateTimeField(auto_now_add=True)), ("updated_at", models.DateTimeField(auto_now=True)),
        ("athlete", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="training_sessions", to=settings.AUTH_USER_MODEL)),
    ], options={"ordering": ["-started_at"]})]

