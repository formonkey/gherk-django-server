"""Core app URL configuration."""
from django.urls import path

from backend.core import views

urlpatterns = [
    path("health/", views.health_check, name="health-check"),
]
