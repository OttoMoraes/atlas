from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .models import Consent
from .serializers import ConsentSerializer, ProfileSerializer, RegisterSerializer


class RegisterView(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({"id": str(user.id), "email": user.email}, status=status.HTTP_201_CREATED)


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer

    def get_object(self):
        return self.request.user.athlete_profile


class ConsentListCreateView(generics.ListCreateAPIView):
    serializer_class = ConsentSerializer

    def get_queryset(self):
        return Consent.objects.filter(user=self.request.user).order_by("-recorded_at")


class RevokeConsentView(generics.GenericAPIView):
    def post(self, request, consent_type: str):
        consent = Consent.objects.filter(user=request.user, consent_type=consent_type, revoked_at__isnull=True).order_by("-recorded_at").first()
        if consent is None:
            return Response({"detail": "Consentimento ativo não encontrado."}, status=status.HTTP_404_NOT_FOUND)
        consent.revoked_at = timezone.now()
        consent.granted = False
        consent.save(update_fields=["granted", "revoked_at"])
        return Response(status=status.HTTP_204_NO_CONTENT)

