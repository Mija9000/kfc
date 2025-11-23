import json
from typing import Any, Dict, Optional


def success_response(
    status_code: int = 200,
    body: Any = None,
    message: str = "Success"
) -> Dict[str, Any]:
    """
    Format a successful API response
    """
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
            "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS"
        },
        "body": json.dumps({
            "success": True,
            "message": message,
            "data": body
        })
    }


def error_response(
    status_code: int = 400,
    error: str = "Bad Request",
    details: Optional[str] = None
) -> Dict[str, Any]:
    """
    Format an error API response
    """
    body = {
        "success": False,
        "error": error,
    }
    if details:
        body["details"] = details
    
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
            "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS"
        },
        "body": json.dumps(body)
    }
