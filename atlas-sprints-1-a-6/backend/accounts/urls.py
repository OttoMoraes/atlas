from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import ConsentListCreateView, ProfileView, RegisterView, RevokeConsentView
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path("auth/register/", RegisterView.as_view()),
    path("auth/token/", TokenObtainPairView.as_view()),
    path("auth/refresh/", TokenRefreshView.as_view()),
    path("me/profile/", ProfileView.as_view()),
    path("me/consents/", ConsentListCreateView.as_view()),
    path("me/consents/<str:consent_type>/revoke/", RevokeConsentView.as_view()),
]

