from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Report
from .serializers import ReportSerializer

class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all().order_by('-created_at')
    serializer_class = ReportSerializer
    
    # Permisos: Cualquiera puede ver el mapa (GET), pero solo usuarios logueados pueden crear (POST/PUT/DELETE)
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # Cuando el frontend envía un nuevo reporte, el backend le asigna automáticamente 
        # como autor al usuario que hizo la petición.
        serializer.save(author=self.request.user)