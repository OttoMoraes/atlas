from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView
from accounts.models import Consent
from goals.models import Goal
from training.models import TrainingSession
from wellbeing.models import WellbeingCheckIn
from .services import weekly_metrics, weekly_narrative


class OverviewView(APIView):
    def get(self, request):
        metrics = weekly_metrics(request.user)
        return Response({"metrics": metrics, "message": weekly_narrative(metrics)})


class WeeklyReportView(APIView):
    def get(self, request):
        metrics = weekly_metrics(request.user)
        return Response({"title": "Seu resumo semanal", "metrics": metrics, "insight": weekly_narrative(metrics), "disclaimer": "Estes dados descrevem sua rotina e não constituem avaliação médica ou de desempenho profissional."})


class DataExportView(APIView):
    def get(self, request):
        profile = request.user.athlete_profile
        return Response({
            "generated_at": timezone.now(),
            "format_version": "1.0",
            "account": {"id": request.user.id, "email": request.user.email, "profile": {"display_name": profile.display_name, "birth_date": profile.birth_date, "position": profile.position, "experience_level": profile.experience_level, "weekly_availability": profile.weekly_availability}},
            "consents": list(Consent.objects.filter(user=request.user).values("consent_type", "policy_version", "granted", "recorded_at", "revoked_at")),
            "goals": list(Goal.objects.filter(athlete=request.user).values("id", "title", "goal_type", "target_value", "current_value", "unit", "due_date", "status", "created_at")),
            "training_sessions": list(TrainingSession.objects.filter(athlete=request.user).values("id", "template_key", "title", "status", "started_at", "completed_at", "duration_minutes", "perceived_exertion", "notes")),
            "wellbeing_checkins": list(WellbeingCheckIn.objects.filter(athlete=request.user).values("date", "sleep_hours", "recovery", "pain", "mood", "notes", "created_at")),
        })
