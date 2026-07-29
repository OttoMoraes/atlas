from django.utils import timezone
from rest_framework import serializers
from .models import Goal


class GoalSerializer(serializers.ModelSerializer):
    progress_percent = serializers.SerializerMethodField()

    class Meta:
        model = Goal
        fields = ["id", "title", "goal_type", "target_value", "current_value", "unit", "due_date", "status", "progress_percent", "created_at"]
        read_only_fields = ["id", "current_value", "status", "progress_percent", "created_at"]

    def get_progress_percent(self, obj):
        return min(100, round((obj.current_value / obj.target_value) * 100))

    def validate_due_date(self, value):
        if value <= timezone.localdate():
            raise serializers.ValidationError("Escolha uma data futura para a meta.")
        return value

    def create(self, validated_data):
        return Goal.objects.create(athlete=self.context["request"].user, **validated_data)


class GoalProgressSerializer(serializers.Serializer):
    increment = serializers.IntegerField(min_value=1, max_value=100)
