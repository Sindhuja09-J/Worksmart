from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin interface for User model with role-based fields.
    """
    
    list_display = ['username', 'email', 'role', 'get_full_name', 'is_staff', 'date_joined']
    list_filter = ['role', 'is_staff', 'is_active', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name', 'employee_id', 'manager_id']
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Role & Permissions', {'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Employee Fields', {
            'fields': ('employee_id', 'department'),
            'classes': ('collapse',),
        }),
        ('Manager Fields', {
            'fields': ('company_name', 'manager_id'),
            'classes': ('collapse',),
        }),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'role'),
        }),
    )
    
    readonly_fields = ['date_joined', 'last_login']
    
    def get_readonly_fields(self, request, obj=None):
        """
        Make role field readonly after creation.
        """
        if obj:  # Editing an existing object
            return self.readonly_fields + ['role']
        return self.readonly_fields
