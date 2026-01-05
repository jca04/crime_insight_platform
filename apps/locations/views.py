from django.http import JsonResponse
from rest_framework import viewsets
from rest_framework.decorators import action

# Create your views here.
class LocationViewSet(viewsets.ViewSet):
    
    @action(detail=True, methods=['get'])
    def retrieve_location(self, request, pk=None):
        return JsonResponse({"message": f"Details of location {pk}"})
