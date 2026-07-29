# Generated manually for the Atlas initial schema.
import django.core.validators
import django.db.models.deletion
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [("auth", "0012_alter_user_first_name_max_length")]
    operations = [
        migrations.CreateModel(name="User", fields=[
            ("password", models.CharField(max_length=128, verbose_name="password")),
            ("last_login", models.DateTimeField(blank=True, null=True, verbose_name="last login")),
            ("is_superuser", models.BooleanField(default=False, help_text="Designates that this user has all permissions without explicitly assigning them.", verbose_name="superuser status")),
            ("first_name", models.CharField(blank=True, max_length=150, verbose_name="first name")),
            ("last_name", models.CharField(blank=True, max_length=150, verbose_name="last name")),
            ("is_staff", models.BooleanField(default=False, help_text="Designates whether the user can log into this admin site.", verbose_name="staff status")),
            ("is_active", models.BooleanField(default=True, help_text="Designates whether this user should be treated as active. Unselect this instead of deleting accounts.", verbose_name="active")),
            ("date_joined", models.DateTimeField(auto_now_add=True, verbose_name="date joined")),
            ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ("email", models.EmailField(max_length=254, unique=True)),
            ("groups", models.ManyToManyField(blank=True, help_text="The groups this user belongs to.", related_name="user_set", related_query_name="user", to="auth.group", verbose_name="groups")),
            ("user_permissions", models.ManyToManyField(blank=True, help_text="Specific permissions for this user.", related_name="user_set", related_query_name="user", to="auth.permission", verbose_name="user permissions")),
        ], options={"abstract": False}),
        migrations.CreateModel(name="AthleteProfile", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("display_name", models.CharField(max_length=80)), ("birth_date", models.DateField(blank=True, null=True)),
            ("position", models.CharField(blank=True, choices=[("goalkeeper", "Goleiro"), ("defender", "Defensor"), ("midfielder", "Meio-campista"), ("forward", "Atacante")], max_length=20)),
            ("experience_level", models.CharField(blank=True, choices=[("beginner", "Iniciante"), ("development", "Em formação"), ("competitive", "Competitivo")], max_length=20)),
            ("weekly_availability", models.PositiveSmallIntegerField(default=3, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(7)])),
            ("onboarding_completed_at", models.DateTimeField(blank=True, null=True)), ("created_at", models.DateTimeField(auto_now_add=True)), ("updated_at", models.DateTimeField(auto_now=True)),
            ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="athlete_profile", to="accounts.user")),
        ]),
        migrations.CreateModel(name="Consent", fields=[
            ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ("consent_type", models.CharField(choices=[("terms", "Termos de uso"), ("privacy", "Política de privacidade"), ("ai", "Atlas IA"), ("media", "Mídia e compartilhamento")], max_length=20)),
            ("policy_version", models.CharField(max_length=32)), ("granted", models.BooleanField()), ("recorded_at", models.DateTimeField(auto_now_add=True)), ("revoked_at", models.DateTimeField(blank=True, null=True)),
            ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="consents", to="accounts.user")),
        ]),
        migrations.AddConstraint(model_name="consent", constraint=models.UniqueConstraint(fields=("user", "consent_type", "policy_version"), name="unique_consent_version")),
    ]

