"""Authentication views with JWT cookie handling."""
from django.conf import settings
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from backend.authentication.serializers import LoginSerializer, RegisterSerializer, UserSerializer


def set_jwt_cookies(response: Response, access_token: str, refresh_token: str) -> None:
    """
    Set JWT tokens as httpOnly cookies.
    
    Args:
        response: The response object to set cookies on
        access_token: The access token string
        refresh_token: The refresh token string
    """
    # Set access token cookie
    response.set_cookie(
        key=settings.JWT_ACCESS_COOKIE_NAME,
        value=access_token,
        max_age=settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"].total_seconds(),
        httponly=True,
        secure=settings.JWT_COOKIE_SECURE,
        samesite=settings.JWT_COOKIE_SAMESITE,
    )
    
    # Set refresh token cookie
    response.set_cookie(
        key=settings.JWT_REFRESH_COOKIE_NAME,
        value=refresh_token,
        max_age=settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds(),
        httponly=True,
        secure=settings.JWT_COOKIE_SECURE,
        samesite=settings.JWT_COOKIE_SAMESITE,
    )


def clear_jwt_cookies(response: Response) -> None:
    """
    Clear JWT cookies.
    
    Args:
        response: The response object to clear cookies from
    """
    response.delete_cookie(settings.JWT_ACCESS_COOKIE_NAME)
    response.delete_cookie(settings.JWT_REFRESH_COOKIE_NAME)


@extend_schema(
    summary="User login",
    description="Authenticate user and return JWT tokens in httpOnly cookies",
    request=LoginSerializer,
    responses={200: UserSerializer},
)
@api_view(["POST"])
@permission_classes([AllowAny])
def login_view(request: Request) -> Response:
    """
    Login endpoint that sets JWT tokens as httpOnly cookies.
    
    Args:
        request: The HTTP request with username and password
        
    Returns:
        Response with user data and JWT cookies set
    """
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    user = serializer.validated_data["user"]
    
    # Generate JWT tokens
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)
    refresh_token = str(refresh)
    
    # Create response with user data
    user_serializer = UserSerializer(user)
    response = Response(user_serializer.data, status=status.HTTP_200_OK)
    
    # Set JWT cookies
    set_jwt_cookies(response, access_token, refresh_token)
    
    return response


@extend_schema(
    summary="User registration",
    description="Register a new user and return JWT tokens in httpOnly cookies",
    request=RegisterSerializer,
    responses={201: UserSerializer},
)
@api_view(["POST"])
@permission_classes([AllowAny])
def register_view(request: Request) -> Response:
    """
    Registration endpoint that creates a user and sets JWT tokens.
    
    Args:
        request: The HTTP request with user registration data
        
    Returns:
        Response with user data and JWT cookies set
    """
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    
    # Generate JWT tokens
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)
    refresh_token = str(refresh)
    
    # Create response with user data
    user_serializer = UserSerializer(user)
    response = Response(user_serializer.data, status=status.HTTP_201_CREATED)
    
    # Set JWT cookies
    set_jwt_cookies(response, access_token, refresh_token)
    
    return response


@extend_schema(
    summary="User logout",
    description="Clear JWT cookies and blacklist refresh token",
    responses={200: {"type": "object", "properties": {"message": {"type": "string"}}}},
)
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout_view(request: Request) -> Response:
    """
    Logout endpoint that clears JWT cookies.
    
    Args:
        request: The HTTP request
        
    Returns:
        Response confirming logout
    """
    response = Response({"message": "Successfully logged out"}, status=status.HTTP_200_OK)
    clear_jwt_cookies(response)
    return response


@extend_schema(
    summary="Refresh access token",
    description="Refresh the access token using the refresh token from cookies",
    responses={200: {"type": "object", "properties": {"message": {"type": "string"}}}},
)
@api_view(["POST"])
@permission_classes([AllowAny])
def refresh_view(request: Request) -> Response:
    """
    Refresh endpoint that generates new access token from refresh token cookie.
    
    Args:
        request: The HTTP request
        
    Returns:
        Response with new access token cookie set
    """
    refresh_token = request.COOKIES.get(settings.JWT_REFRESH_COOKIE_NAME)
    
    if not refresh_token:
        return Response({"error": "Refresh token not found"}, status=status.HTTP_401_UNAUTHORIZED)
    
    try:
        refresh = RefreshToken(refresh_token)
        access_token = str(refresh.access_token)
        
        response = Response({"message": "Token refreshed"}, status=status.HTTP_200_OK)
        
        # Set new access token cookie
        response.set_cookie(
            key=settings.JWT_ACCESS_COOKIE_NAME,
            value=access_token,
            max_age=settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"].total_seconds(),
            httponly=True,
            secure=settings.JWT_COOKIE_SECURE,
            samesite=settings.JWT_COOKIE_SAMESITE,
        )
        
        return response
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_401_UNAUTHORIZED)


@extend_schema(
    summary="Get current user",
    description="Get the currently authenticated user's information",
    responses={200: UserSerializer},
)
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me_view(request: Request) -> Response:
    """
    Get current user endpoint.
    
    Args:
        request: The HTTP request
        
    Returns:
        Response with current user data
    """
    serializer = UserSerializer(request.user)
    return Response(serializer.data, status=status.HTTP_200_OK)
