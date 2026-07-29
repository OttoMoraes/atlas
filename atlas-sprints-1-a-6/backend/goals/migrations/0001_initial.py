import django.core.validators
import django.db.models.deletion
import uuid
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [migrations.CreateModel(name="Goal", fields=[
        ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
        ("title", models.CharField(max_length=120)),
        ("goal_type", models.CharField(choices=[("consistency", "Constância"), ("fitness", "Condicionamento"), ("technique", "Técnica"), ("recovery", "Recuperação")], max_length=20)),
        ("target_value", models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])),
        ("current_value", models.PositiveIntegerField(default=0)), ("unit", models.CharField(default="sessões", max_length=24)),
        ("due_date", models.DateField()), ("status", models.CharField(choices=[("active", "Ativa"), ("completed", "Concluída"), ("archived", "Arquivada")], default="active", max_length=20)),
        ("created_at", models.DateTimeField(auto_now_add=True)), ("updated_at", models.DateTimeField(auto_now=True)),
        ("athlete", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="goals", to=settings.AUTH_USER_MODEL)),
    ], options={"ordering": ["due_date", "-created_at"]})]

