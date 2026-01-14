from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Deal
from .serializers import DealSerializer

class DealViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Deals with standard CRUD + custom stage update endpoint.
    """
    queryset = Deal.objects.all()
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['patch'], url_path='update-stage')
    def update_stage(self, request, pk=None):
        """
        PATCH /api/deals/<deal_id>/update-stage/
        Body: { "stage": "<new_stage>" }
        """
        deal = self.get_object()
        stage = request.data.get('stage')

        # Validate stage
        valid_stages = [choice[0] for choice in Deal.STAGE_CHOICES]
        if stage not in valid_stages:
            return Response(
                {"error": f"Invalid stage. Must be one of {valid_stages}"},
                status=status.HTTP_400_BAD_REQUEST
            )

        deal.stage = stage
        deal.save()

        return Response(
            {
                "status": "Stage updated",
                "deal_id": deal.id,
                "stage": deal.stage
            },
            status=status.HTTP_200_OK
        )
