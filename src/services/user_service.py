import os
import json
from typing import Dict, Any, Optional
from src.utils.dynamodb import DynamoDBClient
from src.utils.auth import hash_password, verify_password
from src.models.models import User

USERS_TABLE = os.environ.get('USERS_TABLE', 'kfc-order-system-users-dev')

users_db = DynamoDBClient(USERS_TABLE)


class UserService:
    """Service for user operations"""
    
    @staticmethod
    def create_user(user_data: Dict[str, Any]) -> tuple[bool, Optional[User], Optional[str]]:
        """Create a new user"""
        try:
            tenant_id = user_data.get("tenantId")
            email = user_data.get("email")
            name = user_data.get("name")
            password = user_data.get("password")
            role = user_data.get("role", "customer")
            phone = user_data.get("phone")
            
            # Validate required fields
            if not all([tenant_id, email, name, password]):
                return False, None, "Missing required fields"
            
            # Check if user already exists
            existing_user = UserService.get_user_by_email(tenant_id, email)
            if existing_user:
                return False, None, "User with this email already exists"
            
            # Create new user
            user = User(
                tenant_id=tenant_id,
                email=email,
                name=name,
                role=role,
                phone=phone,
                password_hash=hash_password(password)
            )
            
            # Save to DynamoDB
            success = users_db.put_item(user.to_dict_with_password())
            
            if success:
                return True, user, None
            else:
                return False, None, "Failed to create user"
        
        except Exception as e:
            return False, None, str(e)
    
    @staticmethod
    def get_user(tenant_id: str, user_id: str) -> Optional[User]:
        """Get user by ID"""
        try:
            key = {"tenantId": tenant_id, "userId": user_id}
            user_data = users_db.get_item(key)
            
            if user_data:
                return User.from_dict(user_data)
            return None
        except Exception as e:
            print(f"Error getting user: {str(e)}")
            return None
    
    @staticmethod
    def get_user_by_email(tenant_id: str, email: str) -> Optional[User]:
        """Get user by email"""
        try:
            items = users_db.query(
                key_condition_expression="email = :email",
                expression_attribute_values={":email": email},
                index_name="emailIndex"
            )
            
            # Filter by tenant_id since emailIndex doesn't include it
            for item in items:
                if item.get("tenantId") == tenant_id:
                    return User.from_dict(item)
            
            return None
        except Exception as e:
            print(f"Error getting user by email: {str(e)}")
            return None
    
    @staticmethod
    def authenticate_user(email: str, password: str) -> tuple[bool, Optional[User], Optional[str]]:
        """Authenticate user with email and password"""
        try:
            # Query all tenants - in production, you'd have a way to know the tenant
            # For now, we'll search across all items (not ideal for production)
            # In a real system, you might have a separate login tenant mapping
            
            items = users_db.scan(
                filter_expression="email = :email",
                expression_attribute_values={":email": email}
            )
            
            if not items:
                return False, None, "User not found"
            
            user_data = items[0]
            user = User.from_dict(user_data)
            
            if not verify_password(password, user.password_hash):
                return False, None, "Invalid password"
            
            if not user.is_active:
                return False, None, "User account is inactive"
            
            return True, user, None
        
        except Exception as e:
            return False, None, str(e)
    
    @staticmethod
    def list_users(tenant_id: str) -> list[User]:
        """List all users for a tenant"""
        try:
            items = users_db.query(
                key_condition_expression="tenantId = :tenant_id",
                expression_attribute_values={":tenant_id": tenant_id}
            )
            
            return [User.from_dict(item) for item in items]
        except Exception as e:
            print(f"Error listing users: {str(e)}")
            return []
    
    @staticmethod
    def update_user(tenant_id: str, user_id: str, update_data: Dict[str, Any]) -> tuple[bool, Optional[str]]:
        """Update user information"""
        try:
            # Remove sensitive fields that shouldn't be updated directly
            update_data.pop("userId", None)
            update_data.pop("tenantId", None)
            update_data.pop("passwordHash", None)
            
            update_data["updatedAt"] = __import__('datetime').datetime.utcnow().isoformat()
            
            key = {"tenantId": tenant_id, "userId": user_id}
            success = users_db.update_item(key, update_data)
            
            if success:
                return True, None
            else:
                return False, "Failed to update user"
        
        except Exception as e:
            return False, str(e)
    
    @staticmethod
    def delete_user(tenant_id: str, user_id: str) -> tuple[bool, Optional[str]]:
        """Delete user (soft delete - set inactive)"""
        try:
            key = {"tenantId": tenant_id, "userId": user_id}
            success = users_db.update_item(key, {"isActive": False})
            
            if success:
                return True, None
            else:
                return False, "Failed to delete user"
        
        except Exception as e:
            return False, str(e)
