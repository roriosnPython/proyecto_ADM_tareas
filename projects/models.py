
from django.db import models
from organizations.models import Organization


class Project(models.Model):
    name = models.CharField(max_length=255)

    #  Relación con empresa (ya lo tenías)
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='projects'
    )

    #  descripción (para UI y contexto)
    description = models.TextField(blank=True)

    #  estado del proyecto
    STATUS_CHOICES = [
        ('active', 'Activo'),
        ('paused', 'Pausado'),
        ('completed', 'Completado'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )

    #  fechas
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    #  timestamps (muy útil para métricas)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name