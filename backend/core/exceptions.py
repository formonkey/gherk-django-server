"""Custom exception handler for DRF."""
from typing import Any, Optional

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler


def custom_exception_handler(exc: Exception, context: dict[str, Any]) -> Optional[Response]:
    """
    Custom exception handler that provides consistent error responses.
    
    Args:
        exc: The exception that was raised
        context: Context information about the exception
        
    Returns:
        Response with standardized error format
    """
    # Call DRF's default exception handler first
    response = drf_exception_handler(exc, context)
    
    if response is not None:
        # Customize the response format
        custom_response_data = {
            "error": True,
            "message": str(exc),
            "status_code": response.status_code,
        }
        
        # Add detail if available
        if hasattr(response, "data") and isinstance(response.data, dict):
            if "detail" in response.data:
                custom_response_data["detail"] = response.data["detail"]
            else:
                custom_response_data["detail"] = response.data
        
        response.data = custom_response_data
    
    return response
