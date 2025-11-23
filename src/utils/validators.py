import re
from typing import Tuple, Optional


def validate_email(email: str) -> Tuple[bool, Optional[str]]:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True, None
    return False, "Invalid email format"


def validate_password(password: str) -> Tuple[bool, Optional[str]]:
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    if not re.search(r'[a-z]', password):
        return False, "Password must contain lowercase letters"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain uppercase letters"
    if not re.search(r'[0-9]', password):
        return False, "Password must contain numbers"
    return True, None


def validate_phone(phone: str) -> Tuple[bool, Optional[str]]:
    """Validate phone number"""
    # Peruvian phone format
    pattern = r'^(\+51|0)?[1-9]\d{8}$'
    if re.match(pattern, phone):
        return True, None
    return False, "Invalid phone number format"


def validate_order_data(data: dict) -> Tuple[bool, Optional[str]]:
    """Validate order creation data"""
    required_fields = ["items", "totalAmount"]
    
    for field in required_fields:
        if field not in data:
            return False, f"Missing required field: {field}"
    
    if not isinstance(data["items"], list) or len(data["items"]) == 0:
        return False, "Items must be a non-empty list"
    
    if data["totalAmount"] <= 0:
        return False, "Total amount must be greater than 0"
    
    for item in data["items"]:
        if "productId" not in item or "quantity" not in item:
            return False, "Each item must have productId and quantity"
        if item["quantity"] <= 0:
            return False, "Item quantity must be greater than 0"
    
    return True, None
