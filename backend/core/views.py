"""Core API views."""
from datetime import datetime, timezone

from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response

from backend.core.version import APP_VERSION


@extend_schema(
    summary="Health check endpoint",
    description="Returns the health status of the API",
    responses={200: {"type": "object", "properties": {"status": {"type": "string"}, "version": {"type": "string"}}}},
)
@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request: Request) -> Response:
    """
    Health check endpoint.
    
    Returns:
        Response with status and version information
    """
    return Response(
        {
            "status": "ok",
            "version": APP_VERSION,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
        status=status.HTTP_200_OK,
    )
