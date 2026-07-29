from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Goal
from .serializers import GoalProgressSerializer, GoalSerializer


class GoalListCreateView(generics.ListCreateAPIView):
    serializer_class = GoalSerializer

    def get_queryset(self):
        return Goal.objects.filter(athlete=self.request.user).exclude(status=Goal.Status.ARCHIVED)


class DashboardView(APIView):
    def get(self, request):
        profile = request.user.athlete_profile
        goal = Goal.objects.filter(athlete=request.user, status=Goal.Status.ACTIVE).order_by("due_date").first()
        return Response({
            "athlete": {"display_name": profile.display_name, "onboarding_complete": profile.onboarding_completed_at is not None},
            "primary_goal": GoalSerializer(goal).data if goal else None,
            "next_action": "complete_onboarding" if profile.onboarding_completed_at is None else ("create_goal" if goal is None else "plan_first_training"),
        })


class GoalProgressView(APIView):
    def post(self, request, pk):
        goal = Goal.objects.filter(id=pk, athlete=request.user, status=Goal.Status.ACTIVE).first()
        if goal is None:
            return Response({"detail": "Meta ativa não encontrada."}, status=status.HTTP_404_NOT_FOUND)
        serializer = GoalProgressSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        goal.current_value = min(goal.target_value, goal.current_value + serializer.validated_data["increment"])
        if goal.current_value == goal.target_value:
            goal.status = Goal.Status.COMPLETED
        goal.save(update_fields=["current_value", "status", "updated_at"])
        return Response(GoalSerializer(goal).data)
