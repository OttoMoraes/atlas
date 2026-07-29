from django.urls import path
from .views import CalendarView, CheckInDetailView, CheckInListCreateView, NotificationPreferenceView

urlpatterns = [
    path("wellbeing/check-ins/", CheckInListCreateView.as_view()),
    path("wellbeing/check-ins/<int:pk>/", CheckInDetailView.as_view()),
    path("calendar/week/", CalendarView.as_view()),
    path("notifications/preferences/", NotificationPreferenceView.as_view()),
]

