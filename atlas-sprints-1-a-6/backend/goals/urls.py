from django.urls import path
from .views import DashboardView, GoalListCreateView, GoalProgressView

urlpatterns = [
    path("goals/", GoalListCreateView.as_view()),
    path("goals/<uuid:pk>/progress/", GoalProgressView.as_view()),
    path("insights/dashboard/", DashboardView.as_view()),
]
