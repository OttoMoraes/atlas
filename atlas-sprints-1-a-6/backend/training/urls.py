from django.urls import path
from .views import SessionDetailView, SessionListCreateView, TrainingCatalogView

urlpatterns = [
    path("training/catalog/", TrainingCatalogView.as_view()),
    path("training/sessions/", SessionListCreateView.as_view()),
    path("training/sessions/<uuid:pk>/", SessionDetailView.as_view()),
]

