from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.exceptions import ValidationError


class User(AbstractUser):
    """
    Custom User model with role-based authentication.
    Supports two roles: Employee and Manager.
    Role cannot be changed after account creation.
    """
    
    ROLE_CHOICES = [
        ('employee', 'Employee'),
        ('manager', 'Manager'),
    ]
    
    # Common fields (inherited from AbstractUser: username, email, password, first_name, last_name)
    role = models.CharField(
        max_length=20, 
        choices=ROLE_CHOICES, 
        default='employee',  # Default to employee for migration purposes
        null=False, 
        blank=False,
        help_text="User role - cannot be changed after creation"
    )
    
    # Shared / New Fields
    team_code = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        help_text="Code to join a team (Employees) or code shared with team (Managers)"
    )
    bio = models.TextField(
        max_length=500,
        null=True,
        blank=True,
        help_text="Short bio (1-2 lines)"
    )
    avatar = models.ImageField(
        upload_to='avatars/',
        null=True,
        blank=True,
        help_text="Profile picture"
    )

    # Employee-specific fields
    employee_id = models.CharField(
        max_length=50, 
        unique=True, 
        null=True, 
        blank=True,
        help_text="Unique employee identifier"
    )
    department = models.CharField(
        max_length=100, 
        null=True, 
        blank=True,
        help_text="Employee department"
    )
    
    # Manager-specific fields
    company_name = models.CharField(
        max_length=200, 
        null=True, 
        blank=True,
        help_text="Company or organization name"
    )
    # Renamed/Repurposed: manager_id reflects "Team Leader ID"
    manager_id = models.CharField(
        max_length=50, 
        null=True, 
        blank=True,
        help_text="Manager ID or Team Leader ID"
    )
    team_name = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        help_text="Name of the team managed by this user"
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-created_at']
    
    def clean(self):
        """
        Validate role-specific required fields.
        """
        super().clean()
        
        if self.role == 'employee':
            if not self.employee_id:
                raise ValidationError({'employee_id': 'Employee ID is required for employees.'})
            if not self.department:
                raise ValidationError({'department': 'Department is required for employees.'})
        
        elif self.role == 'manager':
            if not self.company_name:
                raise ValidationError({'company_name': 'Company name is required for managers.'})
            if not self.manager_id:
                raise ValidationError({'manager_id': 'Team Leader ID is required for managers.'})
            # Team Name is technically required per form, but we can enforce in form or here
            if not self.team_name:
                raise ValidationError({'team_name': 'Team Name is required for managers.'})
    
    def save(self, *args, **kwargs):
        """
        Override save to run validation and prevent role changes.
        """
        # Prevent role changes after creation
        if self.pk:
            original = User.objects.get(pk=self.pk)
            if original.role != self.role:
                raise ValidationError("User role cannot be changed after account creation.")
        
        self.full_clean()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
    
    @property
    def is_employee(self):
        """Check if user is an employee."""
        return self.role == 'employee'
    
    @property
    def is_manager(self):
        """Check if user is a manager."""
        return self.role == 'manager'
