"""Custom JWT authentication using cookies."""
from typing import Optional, Tuple

from django.conf import settings
from rest_framework.request import Request
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import Token


class CookieJWTAuthentication(JWTAuthentication):
    """
    Custom JWT authentication class that reads tokens from cookies.
    
    This allows for more secure token storage compared to localStorage,
    as cookies can be marked as httpOnly and secure.
    """

    def authenticate(self, request: Request) -> Optional[Tuple]:
        """
        Authenticate the request using JWT from cookies.
        
        Args:
            request: The incoming HTTP request
            
        Returns:
            Tuple of (user, token) if authentication succeeds, None otherwise
        """
        # Try to get token from cookie first
        access_token = request.COOKIES.get(settings.JWT_ACCESS_COOKIE_NAME)
        
        if access_token is None:
            # Fallback to Authorization header
            return super().authenticate(request)
        
        # Validate the token
        validated_token = self.get_validated_token(access_token)
        
        # Get the user from the token
        return self.get_user(validated_token), validated_token
