import os
import json
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.response import success_response, error_response
from src.utils.auth import extract_tenant_and_user
from src.utils.validators import validate_email
from src.services.user_service import UserService


def create_user(event, context):
    """Create new user (admin only)"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        if role != "admin":
            return error_response(403, "Only admins can create users")
        
        body = json.loads(event.get("body", "{}"))
        
        user_data = {
            "tenantId": tenant_id,
            "email": body.get("email"),
            "name": body.get("name"),
            "password": body.get("password"),
            "phone": body.get("phone"),
            "role": body.get("role", "customer")
        }
        
        success, user, error = UserService.create_user(user_data)
        
        if not success:
            return error_response(400, error)
        
        return success_response(201, user.to_dict(), "User created successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def get_user(event, context):
    """Get user by ID"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        # Users can view their own profile, admins can view any
        target_user_id = event.get("pathParameters", {}).get("userId")
        
        if target_user_id != user_id and role != "admin":
            return error_response(403, "You can only view your own profile")
        
        user = UserService.get_user(tenant_id, target_user_id)
        
        if not user:
            return error_response(404, "User not found")
        
        return success_response(200, user.to_dict(), "User retrieved successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def list_users(event, context):
    """List all users for tenant"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        if role != "admin":
            return error_response(403, "Only admins can list users")
        
        users = UserService.list_users(tenant_id)
        
        return success_response(200, [user.to_dict() for user in users], "Users retrieved successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def update_user(event, context):
    """Update user information"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        target_user_id = event.get("pathParameters", {}).get("userId")
        
        # Users can update their own profile, admins can update any
        if target_user_id != user_id and role != "admin":
            return error_response(403, "You can only update your own profile")
        
        body = json.loads(event.get("body", "{}"))
        
        # Remove sensitive fields
        body.pop("userId", None)
        body.pop("tenantId", None)
        body.pop("passwordHash", None)
        body.pop("role", None)  # Don't allow role change except by admin
        
        success, error = UserService.update_user(tenant_id, target_user_id, body)
        
        if not success:
            return error_response(400, error)
        
        updated_user = UserService.get_user(tenant_id, target_user_id)
        
        return success_response(200, updated_user.to_dict() if updated_user else None, "User updated successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))
