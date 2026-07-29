from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class WellbeingCheckIn(models.Model):
    athlete = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="wellbeing_checkins")
    date = models.DateField()
    sleep_hours = models.DecimalField(max_digits=3, decimal_places=1, validators=[MinValueValidator(0), MaxValueValidator(16)])
    recovery = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    pain = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(10)])
    mood = models.PositiveSmallIntegerField(null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(5)])
    notes = models.TextField(blank=True, max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date"]
        constraints = [models.UniqueConstraint(fields=["athlete", "date"], name="one_daily_checkin_per_athlete")]


class NotificationPreference(models.Model):
    athlete = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notification_preference")
    workout_reminders = models.BooleanField(default=True)
    wellbeing_reminders = models.BooleanField(default=True)
    weekly_summary = models.BooleanField(default=True)
    quiet_hours_start = models.TimeField(default="22:00")
    quiet_hours_end = models.TimeField(default="07:00")
    updated_at = models.DateTimeField(auto_now=True)

