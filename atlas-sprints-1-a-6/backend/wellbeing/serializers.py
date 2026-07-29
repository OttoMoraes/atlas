from django.utils import timezone
from rest_framework import serializers
from .models import NotificationPreference, WellbeingCheckIn


class WellbeingCheckInSerializer(serializers.ModelSerializer):
    caution = serializers.SerializerMethodField()

    class Meta:
        model = WellbeingCheckIn
        fields = ["id", "date", "sleep_hours", "recovery", "pain", "mood", "notes", "caution", "created_at", "updated_at"]
        read_only_fields = ["id", "caution", "created_at", "updated_at"]

    def validate_date(self, value):
        if value > timezone.localdate():
            raise serializers.ValidationError("O check-in deve ser referente a hoje ou a uma data passada.")
        user = self.context["request"].user
        if self.instance is None and WellbeingCheckIn.objects.filter(athlete=user, date=value).exists():
            raise serializers.ValidationError("Você já registrou um check-in para esta data.")
        return value

    def get_caution(self, obj):
        return obj.pain >= 7 or obj.recovery <= 1

    def create(self, validated_data):
        return WellbeingCheckIn.objects.create(athlete=self.context["request"].user, **validated_data)


class NotificationPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotificationPreference
        fields = ["workout_reminders", "wellbeing_reminders", "weekly_summary", "quiet_hours_start", "quiet_hours_end"]
