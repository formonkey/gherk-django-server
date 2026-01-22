"""Tests for authentication views."""
from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient


class AuthenticationTestCase(TestCase):
    """Test cases for authentication endpoints."""

    def setUp(self) -> None:
        """Set up test client and test user."""
        self.client = APIClient()
        self.user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpass123",
        }
        self.user = User.objects.create_user(**self.user_data)

    def test_register_creates_user(self) -> None:
        """Test that registration creates a new user."""
        data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "newpass123",
            "password_confirm": "newpass123",
        }
        response = self.client.post("/api/auth/register/", data, format="json")
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_register_sets_cookies(self) -> None:
        """Test that registration sets JWT cookies."""
        data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "newpass123",
            "password_confirm": "newpass123",
        }
        response = self.client.post("/api/auth/register/", data, format="json")
        
        self.assertIn("access_token", response.cookies)
        self.assertIn("refresh_token", response.cookies)

    def test_register_password_mismatch(self) -> None:
        """Test that registration fails with mismatched passwords."""
        data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "newpass123",
            "password_confirm": "different123",
        }
        response = self.client.post("/api/auth/register/", data, format="json")
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login_with_valid_credentials(self) -> None:
        """Test login with valid credentials."""
        data = {
            "username": self.user_data["username"],
            "password": self.user_data["password"],
        }
        response = self.client.post("/api/auth/login/", data, format="json")
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access_token", response.cookies)
        self.assertIn("refresh_token", response.cookies)

    def test_login_with_invalid_credentials(self) -> None:
        """Test login with invalid credentials."""
        data = {
            "username": self.user_data["username"],
            "password": "wrongpassword",
        }
        response = self.client.post("/api/auth/login/", data, format="json")
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_me_endpoint_requires_authentication(self) -> None:
        """Test that /me endpoint requires authentication."""
        response = self.client.get("/api/auth/me/")
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_me_endpoint_returns_user_data(self) -> None:
        """Test that /me endpoint returns authenticated user data."""
        # Login first
        login_data = {
            "username": self.user_data["username"],
            "password": self.user_data["password"],
        }
        login_response = self.client.post("/api/auth/login/", login_data, format="json")
        
        # Get access token from cookie
        access_token = login_response.cookies.get("access_token").value
        
        # Set cookie for next request
        self.client.cookies["access_token"] = access_token
        
        # Request user data
        response = self.client.get("/api/auth/me/")
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], self.user_data["username"])

    def test_logout_clears_cookies(self) -> None:
        """Test that logout clears JWT cookies."""
        # Login first
        login_data = {
            "username": self.user_data["username"],
            "password": self.user_data["password"],
        }
        login_response = self.client.post("/api/auth/login/", login_data, format="json")
        access_token = login_response.cookies.get("access_token").value
        
        # Set cookie for logout request
        self.client.cookies["access_token"] = access_token
        
        # Logout
        response = self.client.post("/api/auth/logout/")
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Check that cookies are cleared (max_age=0)
        self.assertEqual(response.cookies.get("access_token").get("max-age"), 0)
        self.assertEqual(response.cookies.get("refresh_token").get("max-age"), 0)

    def test_refresh_token_success(self) -> None:
        """Test that refresh endpoint generates new access token."""
        # Login first
        login_data = {
            "username": self.user_data["username"],
            "password": self.user_data["password"],
        }
        login_response = self.client.post("/api/auth/login/", login_data, format="json")
        refresh_token = login_response.cookies.get("refresh_token").value
        
        # Set refresh token cookie
        self.client.cookies["refresh_token"] = refresh_token
        
        # Request new access token
        response = self.client.post("/api/auth/refresh/")
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access_token", response.cookies)

    def test_refresh_token_without_cookie(self) -> None:
        """Test that refresh endpoint fails without refresh token."""
        response = self.client.post("/api/auth/refresh/")
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
