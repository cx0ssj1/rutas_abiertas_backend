from rest_framework import serializers
from .models import Report

class ReportSerializer(serializers.ModelSerializer):
    # Campo extra de solo lectura para mandar el nombre del autor
    author_name = serializers.ReadOnlyField(source='author.name')

    class Meta:
        model = Report
        fields = (
            'id', 'title', 'description', 'category', 
            'latitude', 'longitude', 'created_at', 
            'author', 'author_name'
        )
        # El autor se asigna automáticamente, el frontend no debe enviarlo
        read_only_fields = ('author', 'created_at')