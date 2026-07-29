from django.utils import timezone
from rest_framework import serializers
from .catalog import template_by_key
from .models import TrainingSession


class StartSessionSerializer(serializers.Serializer):
    template_key = serializers.CharField(max_length=50)

    def validate_template_key(self, value):
        if template_by_key(value) is None:
            raise serializers.ValidationError("Treino não encontrado.")
        return value

    def create(self, validated_data):
        template = template_by_key(validated_data["template_key"])
        return TrainingSession.objects.create(athlete=self.context["request"].user, template_key=template["key"], title=template["title"])


class CompleteSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingSession
        fields = ["status", "duration_minutes", "perceived_exertion", "notes"]

    def validate(self, attrs):
        if attrs.get("status") == TrainingSession.Status.COMPLETED:
            if not attrs.get("duration_minutes") or not attrs.get("perceived_exertion"):
                raise serializers.ValidationError("Duração e esforço percebido são obrigatórios para concluir o treino.")
        return attrs

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        if instance.status == TrainingSession.Status.COMPLETED and instance.completed_at is None:
            instance.completed_at = timezone.now()
        instance.save()
        return instance


class TrainingSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingSession
        fields = ["id", "template_key", "title", "status", "started_at", "completed_at", "duration_minutes", "perceived_exertion", "notes"]
        read_only_fields = fields

