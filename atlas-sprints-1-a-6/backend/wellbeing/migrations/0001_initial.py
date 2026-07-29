import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="NotificationPreference", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("workout_reminders", models.BooleanField(default=True)), ("wellbeing_reminders", models.BooleanField(default=True)), ("weekly_summary", models.BooleanField(default=True)), ("quiet_hours_start", models.TimeField(default="22:00")), ("quiet_hours_end", models.TimeField(default="07:00")), ("updated_at", models.DateTimeField(auto_now=True)),
            ("athlete", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="notification_preference", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name="WellbeingCheckIn", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("date", models.DateField()), ("sleep_hours", models.DecimalField(decimal_places=1, max_digits=3, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(16)])), ("recovery", models.PositiveSmallIntegerField(validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(5)])), ("pain", models.PositiveSmallIntegerField(default=0, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(10)])), ("mood", models.PositiveSmallIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(5)])), ("notes", models.TextField(blank=True, max_length=1000)), ("created_at", models.DateTimeField(auto_now_add=True)), ("updated_at", models.DateTimeField(auto_now=True)),
            ("athlete", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="wellbeing_checkins", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.AddConstraint(model_name="wellbeingcheckin", constraint=models.UniqueConstraint(fields=("athlete", "date"), name="one_daily_checkin_per_athlete")),
    ]

