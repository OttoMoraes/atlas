from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.utils import timezone
from rest_framework import serializers
from .models import AthleteProfile, Consent, User


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)
    display_name = serializers.CharField(max_length=80)
    accepted_terms = serializers.BooleanField()
    accepted_privacy = serializers.BooleanField()

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("Já existe uma conta com este e-mail.")
        return value.lower()

    def validate_password(self, value):
        validate_password(value)
        return value

    def validate(self, attrs):
        if not attrs["accepted_terms"] or not attrs["accepted_privacy"]:
            raise serializers.ValidationError("É necessário aceitar os Termos e a Política de Privacidade.")
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        user = User.objects.create_user(email=validated_data["email"], password=validated_data["password"])
        AthleteProfile.objects.create(user=user, display_name=validated_data["display_name"])
        for consent_type in (Consent.Type.TERMS, Consent.Type.PRIVACY):
            Consent.objects.create(user=user, consent_type=consent_type, policy_version="2026-01", granted=True)
        return user


class ProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source="user.email", read_only=True)
    onboarding_complete = serializers.BooleanField(source="onboarding_completed_at", read_only=True)

    class Meta:
        model = AthleteProfile
        fields = ["email", "display_name", "birth_date", "position", "experience_level", "weekly_availability", "onboarding_complete"]

    def validate_birth_date(self, value):
        today = timezone.localdate()
        age = today.year - value.year - ((today.month, today.day) < (value.month, value.day))
        if age < 16:
            raise serializers.ValidationError("O Atlas está disponível inicialmente para atletas a partir de 16 anos.")
        return value

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        required = [instance.display_name, instance.birth_date, instance.position, instance.experience_level]
        if all(required):
            instance.onboarding_completed_at = timezone.now()
        instance.save()
        return instance


class ConsentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consent
        fields = ["id", "consent_type", "policy_version", "granted", "recorded_at", "revoked_at"]
        read_only_fields = ["id", "recorded_at", "revoked_at"]

    def create(self, validated_data):
        return Consent.objects.create(user=self.context["request"].user, **validated_data)
