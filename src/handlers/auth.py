import os
import json
import sys

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.response import success_response, error_response
from src.utils.auth import generate_jwt_token, hash_password
from src.utils.validators import validate_email, validate_password
from src.services.user_service import UserService


def login(event, context):
    """
    Login handler - authenticates user and returns JWT token
    """
    try:
        body = json.loads(event.get("body", "{}"))
        
        email = body.get("email")
        password = body.get("password")
        tenant_id = body.get("tenantId", "kfc-main")  # Default tenant for now
        
        if not email or not password:
            return error_response(400, "Missing email or password")
        
        # Authenticate user
        auth_success, user, error = UserService.authenticate_user(email, password)
        
        if not auth_success:
            return error_response(401, "Invalid credentials", error)
        
        # Generate JWT token
        token = generate_jwt_token(user.user_id, user.tenant_id, user.role)
        
        return success_response(200, {
            "token": token,
            "user": user.to_dict()
        }, "Login successful")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def register(event, context):
    """
    Register handler - creates new user account
    """
    try:
        body = json.loads(event.get("body", "{}"))
        
        email = body.get("email")
        password = body.get("password")
        name = body.get("name")
        phone = body.get("phone")
        tenant_id = body.get("tenantId", "kfc-main")
        
        # Validate email
        is_valid, error = validate_email(email)
        if not is_valid:
            return error_response(400, error)
        
        # Validate password
        is_valid, error = validate_password(password)
        if not is_valid:
            return error_response(400, error)
        
        # Create user
        user_data = {
            "tenantId": tenant_id,
            "email": email,
            "password": password,
            "name": name,
            "phone": phone,
            "role": "customer"
        }
        
        success, user, error = UserService.create_user(user_data)
        
        if not success:
            return error_response(400, error)
        
        # Generate JWT token
        token = generate_jwt_token(user.user_id, user.tenant_id, user.role)
        
        return success_response(201, {
            "token": token,
            "user": user.to_dict()
        }, "User registered successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))
