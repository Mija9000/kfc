import os
import json
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.response import success_response, error_response
from src.utils.auth import extract_tenant_and_user
from src.services.product_service import ProductService


def create_product(event, context):
    """Create new product (admin only)"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        if role != "admin":
            return error_response(403, "Only admins can create products")
        
        body = json.loads(event.get("body", "{}"))
        
        product_data = {
            "tenantId": tenant_id,
            "name": body.get("name"),
            "category": body.get("category"),
            "price": body.get("price"),
            "description": body.get("description"),
            "imageUrl": body.get("imageUrl"),
            "available": body.get("available", True),
            "stock": body.get("stock", 100)
        }
        
        success, product, error = ProductService.create_product(product_data)
        
        if not success:
            return error_response(400, error)
        
        return success_response(201, product.to_dict(), "Product created successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def get_product(event, context):
    """Get product by ID"""
    try:
        # Products can be viewed without authentication
        tenant_id = event.get("queryStringParameters", {}).get("tenantId") if event.get("queryStringParameters") else None
        
        if not tenant_id:
            # Try to extract from auth
            extracted_tenant_id, _, _ = extract_tenant_and_user(event)
            tenant_id = extracted_tenant_id or "kfc-main"
        
        product_id = event.get("pathParameters", {}).get("productId")
        
        if not product_id:
            return error_response(400, "Missing productId")
        
        product = ProductService.get_product(tenant_id, product_id)
        
        if not product:
            return error_response(404, "Product not found")
        
        return success_response(200, product.to_dict(), "Product retrieved successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def list_products(event, context):
    """List all available products"""
    try:
        # Products can be listed without authentication
        tenant_id = event.get("queryStringParameters", {}).get("tenantId") if event.get("queryStringParameters") else None
        category = event.get("queryStringParameters", {}).get("category") if event.get("queryStringParameters") else None
        
        if not tenant_id:
            extracted_tenant_id, _, _ = extract_tenant_and_user(event)
            tenant_id = extracted_tenant_id or "kfc-main"
        
        products = ProductService.list_products(tenant_id, category)
        
        return success_response(200, [p.to_dict() for p in products], "Products retrieved successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def update_product(event, context):
    """Update product information (admin only)"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        if role != "admin":
            return error_response(403, "Only admins can update products")
        
        product_id = event.get("pathParameters", {}).get("productId")
        body = json.loads(event.get("body", "{}"))
        
        # Remove sensitive fields
        body.pop("productId", None)
        body.pop("tenantId", None)
        
        success, error = ProductService.update_product(tenant_id, product_id, body)
        
        if not success:
            return error_response(400, error)
        
        updated_product = ProductService.get_product(tenant_id, product_id)
        
        return success_response(200, updated_product.to_dict() if updated_product else None, "Product updated successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def delete_product(event, context):
    """Delete product (admin only)"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        if role != "admin":
            return error_response(403, "Only admins can delete products")
        
        product_id = event.get("pathParameters", {}).get("productId")
        
        success, error = ProductService.delete_product(tenant_id, product_id)
        
        if not success:
            return error_response(400, error)
        
        return success_response(200, {"deletedProductId": product_id}, "Product deleted successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))
