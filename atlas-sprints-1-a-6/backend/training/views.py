from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .catalog import CATALOG
from .models import TrainingSession
from .serializers import CompleteSessionSerializer, StartSessionSerializer, TrainingSessionSerializer


class TrainingCatalogView(APIView):
    def get(self, request):
        return Response({"items": CATALOG})


class SessionListCreateView(generics.ListCreateAPIView):
    def get_queryset(self):
        return TrainingSession.objects.filter(athlete=self.request.user)

    def get_serializer_class(self):
        return StartSessionSerializer if self.request.method == "POST" else TrainingSessionSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = serializer.save()
        return Response(TrainingSessionSerializer(session).data, status=status.HTTP_201_CREATED)


class SessionDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = CompleteSessionSerializer

    def get_queryset(self):
        return TrainingSession.objects.filter(athlete=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        return Response(TrainingSessionSerializer(self.get_object()).data)

