"""Tests for core views."""
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from backend.core.version import APP_VERSION


class HealthCheckTestCase(TestCase):
    """Test cases for health check endpoint."""

    def setUp(self) -> None:
        """Set up test client."""
        self.client = APIClient()

    def test_health_check_returns_ok(self) -> None:
        """Test that health check returns 200 OK."""
        response = self.client.get("/api/health/")
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["status"], "ok")

    def test_health_check_returns_version(self) -> None:
        """Test that health check returns the application version."""
        response = self.client.get("/api/health/")
        
        self.assertIn("version", response.data)
        self.assertEqual(response.data["version"], APP_VERSION)

    def test_health_check_returns_timestamp(self) -> None:
        """Test that health check returns a timestamp."""
        response = self.client.get("/api/health/")
        
        self.assertIn("timestamp", response.data)
        self.assertIsInstance(response.data["timestamp"], str)
