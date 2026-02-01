from django.shortcuts import render, redirect
import secrets
from django.urls import reverse
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import EmployeeSignupForm, ManagerSignupForm
from .models import User


# ============================================
# UNIFIED AUTH FLOW
# ============================================

def unified_signup_view(request):
    """
    Unified signup page with smooth role switching.
    Handles both Employee and Manager (Team Leader) signups.
    """
    if request.user.is_authenticated:
        if request.user.role == 'manager':
            return redirect('core:manager_dashboard')
        return redirect('core:employee_dashboard')
        
    if request.method == 'POST':
        role = request.POST.get('role')
        
        if role == 'employee':
            form = EmployeeSignupForm(request.POST)
            if form.is_valid():
                user = form.save()
                login(request, user)
                messages.success(request, f'Welcome {user.first_name}! Your employee account is ready.')
                return redirect('core:employee_dashboard')
            else:
                return render(request, 'signup_unified.html', {'form': form, 'open_tab': 'employee'})
        
        elif role == 'manager':
            form = ManagerSignupForm(request.POST)
            if form.is_valid():
                user = form.save()
                login(request, user)
                messages.success(request, f'Welcome {user.first_name}! Your leader account is ready.')
                return redirect('core:manager_dashboard')
            else:
                return render(request, 'signup_unified.html', {'form': form, 'open_tab': 'manager'})
                
    return render(request, 'signup_unified.html')


def entry_view(request):
    """
    Entry point: Defaults to Unified Sign Up page.
    """
    if request.user.is_authenticated:
        if request.user.role == 'manager':
            return redirect('core:manager_dashboard')
        else:
            return redirect('core:employee_dashboard')
            
    return redirect('core:unified_signup')


def login_view(request):
    """
    Login view with role-based authentication.
    Redirects users to their role-specific dashboard.
    """
    if request.user.is_authenticated:
        if request.user.role == 'manager':
            return redirect('core:manager_dashboard')
        return redirect('core:employee_dashboard')

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Authenticate user
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            
            # Redirect based on role
            if user.role == 'employee':
                return redirect('core:employee_dashboard')
            elif user.role == 'manager':
                return redirect('core:manager_dashboard')
            else:
                return redirect('core:employee_dashboard')  # Default fallback
        else:
            messages.error(request, 'Invalid email or password.')
    
    # GET: show login form
    return render(request, 'login.html')

# ============================================
# LEGACY / SUPPORT VIEWS
# ============================================

def signup_role_selection(request):
    return redirect('core:unified_signup')

def signup_employee(request):
    return redirect('core:unified_signup')

def signup_manager(request):
    return redirect('core:unified_signup')

def signup_view(request):
    return redirect('core:unified_signup')


# ============================================
# PASSWORD RESET & DASHBOARDS
# ============================================

def forgot_password_view(request):
    """Display form to request a password reset (demo-only)."""
    if request.method == 'POST':
        email = request.POST.get('email')
        token = secrets.token_urlsafe(16)
        request.session['pw_reset'] = {'token': token, 'email': email}
        reset_link = request.build_absolute_uri(reverse('core:reset_password', args=[token]))
        return render(request, 'forgot_sent.html', {'reset_link': reset_link})
    return render(request, 'forgot_password.html')


def reset_password_view(request, token):
    data = request.session.get('pw_reset') or {}
    if not data or data.get('token') != token:
        return render(request, 'forgot_password.html', {'error': 'Invalid or expired reset link.'})
    email = data.get('email')
    if request.method == 'POST':
        newpw = request.POST.get('password')
        request.session['registered_password'] = newpw
        try:
            del request.session['pw_reset']
        except Exception:
            pass
        return redirect('core:login')
    return render(request, 'reset_password.html', {'email': email})


def logout_view(request):
    """
    Logout view - ends user session and redirects to login.
    """
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('core:login')


def employee_dashboard(request):
    context = {
        'tasks_today': 8,
        'focus_minutes': 120,
        'budget_used_percent': 62,
    }
    return render(request, 'employee_dashboard.html', context)


def public_workspace(request):
    context = {
        'projects': [
            {'name': 'Website Redesign', 'progress': 72},
            {'name': 'Q1 Budget Planning', 'progress': 54},
        ],
        'activity': [
            {'actor': 'AM', 'action': 'moved task to In Progress', 'when': '2m'},
            {'actor': 'JD', 'action': 'commented on Budget spreadsheet', 'when': '1h'},
        ]
    }
    return render(request, 'public_workspace.html', context)


def manager_dashboard(request):
    context = {
        'kpis': [
            {'label': 'Revenue', 'value': 125000},
            {'label': 'Avg Productivity', 'value': 87},
            {'label': 'Budget Utilization', 'value': 68},
        ]
    }
    return render(request, 'manager_dashboard.html', context)
@login_required
def update_profile(request):
    if request.method == 'POST':
        user = request.user
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        department = request.POST.get('department')
        bio = request.POST.get('bio')
        avatar = request.FILES.get('avatar')

        if first_name: user.first_name = first_name
        if last_name: user.last_name = last_name
        if department: user.department = department
        if bio: user.bio = bio
        if avatar: user.avatar = avatar
        
        user.save()
        messages.success(request, 'Profile updated successfully!')
        
        if user.role == 'manager':
            return redirect('core:manager_dashboard')
        return redirect('core:employee_dashboard')
    
    return redirect('core:employee_dashboard')
