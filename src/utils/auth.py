import jwt
import os
import json
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, Tuple
import hashlib


JWT_SECRET = os.environ.get("JWT_SECRET", "your-secret-key-kfc-2025")
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_HOURS = 24


def hash_password(password: str) -> str:
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password: str, hashed: str) -> bool:
    """Verify password against hash"""
    return hash_password(password) == hashed


def generate_jwt_token(user_id: str, tenant_id: str, role: str = "user") -> str:
    """
    Generate JWT token for authenticated user
    """
    payload = {
        "userId": user_id,
        "tenantId": tenant_id,
        "role": role,
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(hours=JWT_EXPIRATION_HOURS)
    }
    
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def verify_jwt_token(token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
    """
    Verify and decode JWT token
    Returns: (is_valid, payload, error_message)
    """
    try:
        # Remove 'Bearer ' prefix if present
        if token.startswith("Bearer "):
            token = token[7:]
        
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return True, payload, None
    except jwt.ExpiredSignatureError:
        return False, None, "Token has expired"
    except jwt.InvalidTokenError as e:
        return False, None, f"Invalid token: {str(e)}"


def extract_tenant_and_user(event: Dict[str, Any]) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """
    Extract tenantId, userId, and role from JWT token in event
    Returns: (tenant_id, user_id, role)
    """
    try:
        auth_header = event.get("headers", {}).get("Authorization") or \
                      event.get("headers", {}).get("authorization")
        
        if not auth_header:
            return None, None, None
        
        is_valid, payload, error = verify_jwt_token(auth_header)
        
        if not is_valid:
            return None, None, None
        
        tenant_id = payload.get("tenantId")
        user_id = payload.get("userId")
        role = payload.get("role", "user")
        
        return tenant_id, user_id, role
    except Exception as e:
        print(f"Error extracting tenant and user: {str(e)}")
        return None, None, None


def authorizer(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Lambda authorizer for API Gateway
    """
    token = event.get("authorizationToken", "")
    
    is_valid, payload, error = verify_jwt_token(token)
    
    if not is_valid:
        raise Exception("Unauthorized")
    
    return {
        "principalId": payload.get("userId"),
        "policyDocument": {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Action": "execute-api:Invoke",
                    "Effect": "Allow",
                    "Resource": event.get("methodArn", "")
                }
            ]
        },
        "context": {
            "userId": payload.get("userId"),
            "tenantId": payload.get("tenantId"),
            "role": payload.get("role", "user")
        }
    }
