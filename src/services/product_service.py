import os
import json
from typing import Dict, Any, Optional, List
from src.utils.dynamodb import DynamoDBClient
from src.models.models import Product

PRODUCTS_TABLE = os.environ.get('PRODUCTS_TABLE', 'kfc-order-system-products-dev')

products_db = DynamoDBClient(PRODUCTS_TABLE)


class ProductService:
    """Service for product operations"""
    
    @staticmethod
    def create_product(product_data: Dict[str, Any]) -> tuple[bool, Optional[Product], Optional[str]]:
        """Create a new product"""
        try:
            tenant_id = product_data.get("tenantId")
            name = product_data.get("name")
            category = product_data.get("category")
            price = product_data.get("price")
            
            if not all([tenant_id, name, category, price]):
                return False, None, "Missing required fields"
            
            if price <= 0:
                return False, None, "Price must be greater than 0"
            
            product = Product(
                tenant_id=tenant_id,
                name=name,
                category=category,
                price=price,
                description=product_data.get("description"),
                image_url=product_data.get("imageUrl"),
                available=product_data.get("available", True),
                stock=product_data.get("stock", 100)
            )
            
            success = products_db.put_item(product.to_dict())
            
            if success:
                return True, product, None
            else:
                return False, None, "Failed to create product"
        
        except Exception as e:
            return False, None, str(e)
    
    @staticmethod
    def get_product(tenant_id: str, product_id: str) -> Optional[Product]:
        """Get product by ID"""
        try:
            key = {"tenantId": tenant_id, "productId": product_id}
            product_data = products_db.get_item(key)
            
            if product_data:
                return Product.from_dict(product_data)
            return None
        except Exception as e:
            print(f"Error getting product: {str(e)}")
            return None
    
    @staticmethod
    def list_products(tenant_id: str, category: Optional[str] = None) -> List[Product]:
        """List all products for a tenant"""
        try:
            if category:
                # Use category index
                items = products_db.query(
                    key_condition_expression="tenantId = :tenant_id AND category = :category",
                    expression_attribute_values={
                        ":tenant_id": tenant_id,
                        ":category": category
                    },
                    index_name="categoryIndex"
                )
            else:
                # Query all products for tenant
                items = products_db.query(
                    key_condition_expression="tenantId = :tenant_id",
                    expression_attribute_values={":tenant_id": tenant_id}
                )
            
            return [Product.from_dict(item) for item in items]
        except Exception as e:
            print(f"Error listing products: {str(e)}")
            return []
    
    @staticmethod
    def update_product(tenant_id: str, product_id: str, update_data: Dict[str, Any]) -> tuple[bool, Optional[str]]:
        """Update product information"""
        try:
            update_data.pop("productId", None)
            update_data.pop("tenantId", None)
            update_data["updatedAt"] = __import__('datetime').datetime.utcnow().isoformat()
            
            key = {"tenantId": tenant_id, "productId": product_id}
            success = products_db.update_item(key, update_data)
            
            if success:
                return True, None
            else:
                return False, "Failed to update product"
        
        except Exception as e:
            return False, str(e)
    
    @staticmethod
    def delete_product(tenant_id: str, product_id: str) -> tuple[bool, Optional[str]]:
        """Delete product"""
        try:
            key = {"tenantId": tenant_id, "productId": product_id}
            success = products_db.delete_item(key)
            
            if success:
                return True, None
            else:
                return False, "Failed to delete product"
        
        except Exception as e:
            return False, str(e)
    
    @staticmethod
    def get_products_by_ids(tenant_id: str, product_ids: List[str]) -> Dict[str, Product]:
        """Get multiple products by IDs"""
        try:
            products = {}
            for product_id in product_ids:
                product = ProductService.get_product(tenant_id, product_id)
                if product:
                    products[product_id] = product
            return products
        except Exception as e:
            print(f"Error getting products by IDs: {str(e)}")
            return {}
