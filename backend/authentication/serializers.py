"""Authentication serializers."""
from typing import Any

from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import serializers


class LoginSerializer(serializers.Serializer):
    """Serializer for user login."""

    username = serializers.CharField(max_length=150)
    password = serializers.CharField(max_length=128, write_only=True, style={"input_type": "password"})

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        """
        Validate user credentials.
        
        Args:
            attrs: Dictionary with username and password
            
        Returns:
            Validated data with user object
            
        Raises:
            ValidationError: If credentials are invalid
        """
        username = attrs.get("username")
        password = attrs.get("password")

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError("Invalid credentials")
            if not user.is_active:
                raise serializers.ValidationError("User account is disabled")
            attrs["user"] = user
        else:
            raise serializers.ValidationError("Must include username and password")

        return attrs


class RegisterSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""

    password = serializers.CharField(max_length=128, write_only=True, style={"input_type": "password"})
    password_confirm = serializers.CharField(max_length=128, write_only=True, style={"input_type": "password"})

    class Meta:
        """Meta configuration."""

        model = User
        fields = ["id", "username", "email", "password", "password_confirm"]
        read_only_fields = ["id"]

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        """
        Validate password confirmation.
        
        Args:
            attrs: Dictionary with user data
            
        Returns:
            Validated data
            
        Raises:
            ValidationError: If passwords don't match
        """
        if attrs["password"] != attrs["password_confirm"]:
            raise serializers.ValidationError({"password": "Passwords must match"})
        return attrs

    def create(self, validated_data: dict[str, Any]) -> User:
        """
        Create a new user.
        
        Args:
            validated_data: Validated user data
            
        Returns:
            Created user instance
        """
        validated_data.pop("password_confirm")
        user = User.objects.create_user(**validated_data)
        return user


class UserSerializer(serializers.ModelSerializer):
    """Serializer for user data."""

    class Meta:
        """Meta configuration."""

        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "is_active", "date_joined"]
        read_only_fields = ["id", "date_joined"]
