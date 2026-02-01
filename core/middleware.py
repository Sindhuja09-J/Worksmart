from django.shortcuts import redirect
from django.urls import reverse
from django.contrib import messages


class RoleBasedAccessMiddleware:
    """
    Middleware to enforce role-based access control.
    Prevents employees from accessing manager-only routes and vice versa.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
        
        # Define role-specific route patterns
        self.employee_only_paths = [
            '/employee/',
        ]
        
        self.manager_only_paths = [
            '/manager/',
        ]
        
        # Public paths that don't require authentication
        self.public_paths = [
            '/',
            '/login/',
            '/signup/',
            '/signup/role-selection/',
            '/signup/employee/',
            '/signup/manager/',
            '/forgot-password/',
            '/reset-password/',
            '/static/',
            '/admin/',
        ]
    
    def __call__(self, request):
        # Skip middleware for public paths
        if any(request.path.startswith(path) for path in self.public_paths):
            response = self.get_response(request)
            return response
        
        # Check if user is authenticated
        if not request.user.is_authenticated:
            messages.warning(request, "Please log in to access this page.")
            return redirect('core:login')
        
        # Check employee-only routes
        if any(request.path.startswith(path) for path in self.employee_only_paths):
            if not hasattr(request.user, 'role') or request.user.role != 'employee':
                messages.error(request, "Access denied. This page is only for employees.")
                return redirect('core:manager_dashboard' if request.user.role == 'manager' else 'core:login')
        
        # Check manager-only routes
        if any(request.path.startswith(path) for path in self.manager_only_paths):
            if not hasattr(request.user, 'role') or request.user.role != 'manager':
                messages.error(request, "Access denied. This page is only for managers.")
                return redirect('core:employee_dashboard' if request.user.role == 'employee' else 'core:login')
        
        response = self.get_response(request)
        return response
