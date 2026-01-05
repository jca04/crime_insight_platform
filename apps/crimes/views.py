from django.http import JsonResponse
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response


# Create your views here.
class CrimeView(viewsets.ModelViewSet):

    def list(self, request):
        return JsonResponse({"message": "List of crimes"})
    
    @action(detail=False, methods=['get'])
    def get_all_crimes(self, request):
        crimes_data = [
            {"id": 1, "type": "Robo", "description": "Robo en tienda"},
            {"id": 2, "type": "Asalto", "description": "Asalto en calle principal"},
            {"id": 3, "type": "Vandalismo", "description": "Daños a propiedad privada"}
        ]

        return Response({
            "success": True,
            "count": len(crimes_data),
            "crimes": crimes_data
        })
