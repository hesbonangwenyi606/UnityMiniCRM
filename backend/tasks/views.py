from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Company, Contact, Deal, Task
from .serializers import CompanySerializer, ContactSerializer, DealSerializer, TaskSerializer

# -----------------------------
# ViewSets
# -----------------------------

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]

class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [IsAuthenticated]

class DealViewSet(viewsets.ModelViewSet):
    queryset = Deal.objects.all()
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['patch'], url_path='update-stage')
    def update_stage(self, request, pk=None):
        deal = self.get_object()
        stage = request.data.get('stage')
        valid_stages = [choice[0] for choice in Deal.STAGE_CHOICES]
        if stage not in valid_stages:
            return Response(
                {"error": f"Invalid stage. Must be one of {valid_stages}"},
                status=status.HTTP_400_BAD_REQUEST
            )
        deal.stage = stage
        deal.save()
        return Response({"status": "Stage updated", "deal_id": deal.id, "stage": deal.stage})

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

# -----------------------------
# Auth Endpoints
# -----------------------------

@api_view(['POST'])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(request, username=username, password=password)
    if user:
        login(request, user)
        return Response({"status": "Logged in"})
    return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
def logout_view(request):
    logout(request)
    return Response({"status": "Logged out"})

# -----------------------------
# Dashboard stats placeholder
# -----------------------------
@api_view(['GET'])
def dashboard_stats(request):
    stats = {
        "total_companies": Company.objects.count(),
        "total_contacts": Contact.objects.count(),
        "total_deals": Deal.objects.count(),
        "total_tasks": Task.objects.count(),
    }
    return Response(stats)
