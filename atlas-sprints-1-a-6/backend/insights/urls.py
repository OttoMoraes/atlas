from django.urls import path
from .views import DataExportView, OverviewView, WeeklyReportView

urlpatterns = [
    path("insights/overview/", OverviewView.as_view()),
    path("insights/weekly-report/", WeeklyReportView.as_view()),
    path("privacy/export/", DataExportView.as_view()),
]
