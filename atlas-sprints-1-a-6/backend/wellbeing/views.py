from datetime import timedelta
from django.utils import timezone
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from goals.models import Goal
from training.models import TrainingSession
from .models import NotificationPreference, WellbeingCheckIn
from .serializers import NotificationPreferenceSerializer, WellbeingCheckInSerializer


class CheckInListCreateView(generics.ListCreateAPIView):
    serializer_class = WellbeingCheckInSerializer

    def get_queryset(self):
        return WellbeingCheckIn.objects.filter(athlete=self.request.user)


class CheckInDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = WellbeingCheckInSerializer

    def get_queryset(self):
        return WellbeingCheckIn.objects.filter(athlete=self.request.user)


class NotificationPreferenceView(generics.RetrieveUpdateAPIView):
    serializer_class = NotificationPreferenceSerializer

    def get_object(self):
        preference, _ = NotificationPreference.objects.get_or_create(athlete=self.request.user)
        return preference


class CalendarView(APIView):
    def get(self, request):
        start = timezone.localdate()
        end = start + timedelta(days=6)
        sessions = TrainingSession.objects.filter(athlete=request.user, started_at__date__range=(start, end)).values("id", "title", "status", "started_at", "duration_minutes")
        checkins = WellbeingCheckIn.objects.filter(athlete=request.user, date__range=(start, end)).values("id", "date", "recovery", "pain")
        goals = Goal.objects.filter(athlete=request.user, status=Goal.Status.ACTIVE, due_date__range=(start, end)).values("id", "title", "due_date")
        return Response({"range_start": start, "range_end": end, "training_sessions": list(sessions), "wellbeing_checkins": list(checkins), "goal_deadlines": list(goals)})

