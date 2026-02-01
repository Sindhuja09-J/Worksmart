from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import User


class EmployeeSignupForm(UserCreationForm):
    """
    Signup form for Employee role.
    Includes employee-specific fields.
    """
    
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    employee_id = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    department = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )

    # Removed team_code from signup
    
    
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'employee_id', 'department', 'password1', 'password2']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("This email is already registered.")
        return email
    
    def clean_employee_id(self):
        employee_id = self.cleaned_data.get('employee_id')
        if User.objects.filter(employee_id=employee_id).exists():
            raise ValidationError("This Employee ID is already in use.")
        return employee_id
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'employee'
        user.username = self.cleaned_data['email']  # Use email as username
        user.email = self.cleaned_data['email']
        user.employee_id = self.cleaned_data['employee_id']
        user.department = self.cleaned_data['department']
        # user.team_code = ... handled in project join flow now
        
        if commit:
            user.save()
        return user


class ManagerSignupForm(UserCreationForm):
    """
    Signup form for Manager (Team Leader) role.
    """
    
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    email = forms.EmailField(
        label='Work Email',
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    company_name = forms.CharField(
        max_length=200,
        required=True,
        label='Company / Organization Name',
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )

    team_name = forms.CharField(
        max_length=200,
        required=True,
        label='Team Name',
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    manager_id = forms.CharField(
        max_length=50,
        required=True,
        label='Team Leader ID',
        widget=forms.TextInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )

    # Removed team_code from manager signup
    
    
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'class': 'peer w-full px-4 py-3 rounded-lg border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teal-200 bg-white/80',
            'placeholder': ' '
        })
    )
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'company_name', 'team_name', 'manager_id', 'password1', 'password2']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("This email is already registered.")
        return email

    # Remove clean_team_code
    
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'manager'
        user.username = self.cleaned_data['email']  # Use email as username
        user.email = self.cleaned_data['email']
        user.company_name = self.cleaned_data['company_name']
        user.manager_id = self.cleaned_data['manager_id']
        user.team_name = self.cleaned_data['team_name']
        # user.team_code = ... handled in project flow
        
        if commit:
            user.save()
        return user
