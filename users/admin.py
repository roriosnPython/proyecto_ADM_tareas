from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {
            'fields': ('role', 'organization'),
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Extra', {
            'fields': ('role', 'organization'),
        }),
    )


admin.site.register(User, CustomUserAdmin)