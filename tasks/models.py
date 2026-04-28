from django.db import models
from django.conf import settings
from projects.models import Project
from organizations.models import Organization

User = settings.AUTH_USER_MODEL


class Task(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    assignee = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks'  # 🔥 importante para métricas
    )

    # 🔥 EMPRESA
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='tasks'  # 🔥 importante para filtros
    )

    # 🔥 PROYECTO (MEJORADO)
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='tasks'  # 🔥 clave para usar project.tasks.all()
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='medium'
    )

    due_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.project.name if self.project else 'Sin proyecto'}"