from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.entry_view, name='entry'),
    
    # Authentication routes
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Role-based signup routes
    # Unified Auth Route
    path('signup/', views.unified_signup_view, name='unified_signup'),

    # Legacy routes (kept for compatibility, views redirect)
    path('signup/role-selection/', views.signup_role_selection, name='signup_role_selection'),
    path('signup/employee/', views.signup_employee, name='signup_employee'),
    path('signup/manager/', views.signup_manager, name='signup_manager'),
    
    # Password reset routes
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('reset-password/<str:token>/', views.reset_password_view, name='reset_password'),
    
    # Dashboard routes (protected by middleware)
    path('employee/', views.employee_dashboard, name='employee_dashboard'),
    path('manager/', views.manager_dashboard, name='manager_dashboard'),
    path('update-profile/', views.update_profile, name='update_profile'),
    path('public/', views.public_workspace, name='public_workspace'),
    path('landing/', views.landing if hasattr(views, 'landing') else views.signup_view, name='landing'),
]

