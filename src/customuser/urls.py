# src/customuser/urls.py
# ./src/main/customuser/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Profile management
    path('user/', views.ProfileView.as_view(), name='profile-detail'),
    path('user/update/', views.ProfileUpdateView.as_view(), name='profile-update'),
    path('user/delete/', views.ProfileDeleteView.as_view(), name='profile-delete'),

    # Authentication
    path('register/', views.RegisterView.as_view(), name='auth-register'),
    path('login/', views.LoginView.as_view(), name='auth-login'),
    path('logout/', views.LogoutView.as_view(), name='auth-logout'),

    # Password management
    path('password/change/', views.ChangePasswordView.as_view(), name='auth-password-change'),
    path('password/reset/', views.PasswordResetRequestView.as_view(), name='auth-password-reset'),
    path('password/reset/confirm/', views.PasswordResetConfirmView.as_view(), name='auth-password-reset-confirm'),

    # Email verification
    path('email/verify/', views.EmailVerificationView.as_view(), name='auth-email-verify'),
    path('email/verify/status/', views.EmailVerificationStatusView.as_view(), name='auth-email-status'),

    # CSRF
    path('get-csrf-token/', views.GetCSRFToken.as_view(), name='csrf-token'),
    path('google/callback/', views.GoogleLoginCallbackView.as_view(), name='google-callback'),
]
