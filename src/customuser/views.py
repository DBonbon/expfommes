# src/customuser/views.py
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from rest_framework.authtoken.views import ObtainAuthToken
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie
from django.utils.decorators import method_decorator
from .serializers import (
    PasswordResetSerializer,
    PasswordResetConfirmSerializer,
    EmailVerifySerializer,
    UserSerializer,
    UserCreateSerializer,
    LoginSerializer,
    ChangePasswordSerializer
)

User = get_user_model()

# Profile Views
class ProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class ProfileUpdateView(generics.UpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class ProfileDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

    def destroy(self, request, *args, **kwargs):
        user = self.get_object()
        self.perform_destroy(user)
        return Response({"detail": "User successfully deleted."}, status=status.HTTP_204_NO_CONTENT)

# Auth Views
@method_decorator(csrf_exempt, name='dispatch')
class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = authenticate(
            request,
            username=serializer.validated_data['username'],
            password=serializer.validated_data['password']
        )
        if user:
            login(request, user)
            return Response({
                "detail": "Login successful",
                "user": UserSerializer(user).data
            })
        return Response({"detail": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

@method_decorator(csrf_exempt, name='dispatch')
class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        logout(request)
        return Response({"detail": "Successfully logged out."})

class RegisterView(generics.CreateAPIView):
    serializer_class = UserCreateSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        self.token = token
        self.user = user

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Prepare onboarding information for frontend
        admin_url = f"{getattr(settings, 'FRONTEND_URL', 'http://localhost:3000')}/admin/"
        
        return Response({
            "token": self.token.key,
            "user": serializer.data,
            "onboarding": {
                "message": "Welcome to Fommes! Your author account has been created.",
                "admin_url": admin_url,
                "next_steps": [
                    "Check your email for detailed onboarding instructions",
                    f"Visit {admin_url} to access your dashboard", 
                    "Start creating and publishing your content",
                    "Explore your dedicated author page"
                ],
                "author_page_created": True,
                "email_sent": True
            }
        }, status=status.HTTP_201_CREATED)

# Password Management
class ChangePasswordView(generics.UpdateAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

    def update(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = self.get_object()

        if not user.check_password(serializer.validated_data['old_password']):
            return Response({"old_password": ["Wrong password."]}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(serializer.validated_data['new_password1'])
        user.save()

        Token.objects.filter(user=user).delete()
        token = Token.objects.create(user=user)

        return Response({"detail": "Password updated successfully.", "token": token.key})

class PasswordResetRequestView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = PasswordResetSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        user = User.objects.filter(email=email).first()

        if user:
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            reset_url = f"{getattr(settings, 'FRONTEND_URL', 'http://localhost:3000')}/password-reset/{uid}/{token}/"
            send_mail(
                "Password Reset Request",
                f"Click here to reset your password: {reset_url}",
                settings.DEFAULT_FROM_EMAIL,
                [user.email]
            )

        return Response({"detail": "Password reset email has been sent."})

class PasswordResetConfirmView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        uid = force_str(urlsafe_base64_decode(serializer.validated_data['uid']))
        user = User.objects.filter(pk=uid).first()

        if user and default_token_generator.check_token(user, serializer.validated_data['token']):
            user.set_password(serializer.validated_data['new_password1'])
            user.save()
            return Response({"detail": "Password has been reset successfully."})

        return Response({"detail": "Invalid or expired token."}, status=status.HTTP_400_BAD_REQUEST)

# Email Verification
class EmailVerificationView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = EmailVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        key = serializer.validated_data['key']
        try:
            uid, token = key.split('-')
            uid = force_str(urlsafe_base64_decode(uid))
            user = User.objects.get(pk=uid)
            user.is_active = True
            user.save()
            return Response({"detail": "Email successfully verified."})
        except Exception:
            return Response({"detail": "Invalid verification link."}, status=status.HTTP_400_BAD_REQUEST)

class EmailVerificationStatusView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response({"email": request.user.email, "is_verified": request.user.is_active})
# CSRF
@method_decorator(ensure_csrf_cookie, name='dispatch')
class GetCSRFToken(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response({"detail": "CSRF cookie set"})


class GoogleLoginCallbackView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        from django.shortcuts import redirect
        user = request.user
        if user.is_authenticated:
            token, _ = Token.objects.get_or_create(user=user)
            frontend_url = getattr(settings, 'FRONTEND_URL', 'http://localhost:8081')
            return redirect(f"{frontend_url}/auth/google/callback/?token={token.key}&user={user.username}")
        return redirect(f"{getattr(settings, 'FRONTEND_URL', 'http://localhost:8081')}/auth/login/?error=google_failed")