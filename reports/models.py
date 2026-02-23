from django.db import models
from django.conf import settings

class Report(models.Model):
    # Relación: Un reporte pertenece a un usuario (si el usuario se borra, sus reportes también)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='reports'
    )
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=100)
    
    # Coordenadas geográficas
    latitude = models.FloatField()
    longitude = models.FloatField()
    
    # Fecha de creación automática
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.category})"