"""Authentication app URL configuration."""
from django.urls import path

from backend.authentication import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("refresh/", views.refresh_view, name="refresh"),
    path("me/", views.me_view, name="me"),
]
