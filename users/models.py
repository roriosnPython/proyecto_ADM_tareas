from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):

    ROLE_CHOICES = (
        ('manager', 'Manager'),
        ('employee', 'Employee'),
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='employee'
    )

    organization = models.ForeignKey(
        'organizations.Organization',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='members'
    )

    # 🔥 AGREGA ESTO
    @property
    def is_manager(self):
        return self.role == 'manager'

    @property
    def is_employee(self):
        return self.role == 'employee'

    def __str__(self):
        return f"{self.username} ({self.role})"