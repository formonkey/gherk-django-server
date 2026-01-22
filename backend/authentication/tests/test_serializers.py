"""Tests for authentication serializers."""
from django.contrib.auth.models import User
from django.test import TestCase

from backend.authentication.serializers import LoginSerializer, RegisterSerializer, UserSerializer


class LoginSerializerTestCase(TestCase):
    """Test cases for LoginSerializer."""

    def setUp(self) -> None:
        """Set up test user."""
        self.user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpass123",
        }
        self.user = User.objects.create_user(**self.user_data)

    def test_valid_credentials(self) -> None:
        """Test serializer with valid credentials."""
        data = {
            "username": self.user_data["username"],
            "password": self.user_data["password"],
        }
        serializer = LoginSerializer(data=data)
        
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["user"], self.user)

    def test_invalid_credentials(self) -> None:
        """Test serializer with invalid credentials."""
        data = {
            "username": self.user_data["username"],
            "password": "wrongpassword",
        }
        serializer = LoginSerializer(data=data)
        
        self.assertFalse(serializer.is_valid())


class RegisterSerializerTestCase(TestCase):
    """Test cases for RegisterSerializer."""

    def test_valid_registration(self) -> None:
        """Test serializer with valid registration data."""
        data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "newpass123",
            "password_confirm": "newpass123",
        }
        serializer = RegisterSerializer(data=data)
        
        self.assertTrue(serializer.is_valid())

    def test_password_mismatch(self) -> None:
        """Test serializer with mismatched passwords."""
        data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "newpass123",
            "password_confirm": "different123",
        }
        serializer = RegisterSerializer(data=data)
        
        self.assertFalse(serializer.is_valid())
        self.assertIn("password", serializer.errors)

    def test_create_user(self) -> None:
        """Test that serializer creates a user."""
        data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "newpass123",
            "password_confirm": "newpass123",
        }
        serializer = RegisterSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        self.assertIsInstance(user, User)
        self.assertEqual(user.username, "newuser")
        self.assertTrue(user.check_password("newpass123"))


class UserSerializerTestCase(TestCase):
    """Test cases for UserSerializer."""

    def setUp(self) -> None:
        """Set up test user."""
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123",
        )

    def test_serializer_contains_expected_fields(self) -> None:
        """Test that serializer contains expected fields."""
        serializer = UserSerializer(self.user)
        
        self.assertIn("id", serializer.data)
        self.assertIn("username", serializer.data)
        self.assertIn("email", serializer.data)
        self.assertNotIn("password", serializer.data)
