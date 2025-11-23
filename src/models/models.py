from datetime import datetime
from typing import Dict, Any, Optional
import uuid


class User:
    """User model for KFC Order System"""
    
    def __init__(
        self,
        tenant_id: str,
        email: str,
        name: str,
        role: str = "customer",
        phone: Optional[str] = None,
        user_id: Optional[str] = None,
        password_hash: Optional[str] = None,
        is_active: bool = True,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):
        self.user_id = user_id or str(uuid.uuid4())
        self.tenant_id = tenant_id
        self.email = email
        self.name = name
        self.role = role  # customer, admin, cook, dispatcher, delivery
        self.phone = phone
        self.password_hash = password_hash
        self.is_active = is_active
        self.created_at = created_at or datetime.utcnow().isoformat()
        self.updated_at = updated_at or datetime.utcnow().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert user to dictionary"""
        return {
            "userId": self.user_id,
            "tenantId": self.tenant_id,
            "email": self.email,
            "name": self.name,
            "role": self.role,
            "phone": self.phone,
            "isActive": self.is_active,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at
        }
    
    def to_dict_with_password(self) -> Dict[str, Any]:
        """Convert user to dictionary including password hash"""
        data = self.to_dict()
        data["passwordHash"] = self.password_hash
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        """Create user from dictionary"""
        return cls(
            tenant_id=data.get("tenantId"),
            email=data.get("email"),
            name=data.get("name"),
            role=data.get("role", "customer"),
            phone=data.get("phone"),
            user_id=data.get("userId"),
            password_hash=data.get("passwordHash"),
            is_active=data.get("isActive", True),
            created_at=data.get("createdAt"),
            updated_at=data.get("updatedAt")
        )


class Product:
    """Product model for KFC Order System"""
    
    def __init__(
        self,
        tenant_id: str,
        name: str,
        category: str,
        price: float,
        product_id: Optional[str] = None,
        description: Optional[str] = None,
        image_url: Optional[str] = None,
        available: bool = True,
        stock: int = 100,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):
        self.product_id = product_id or str(uuid.uuid4())
        self.tenant_id = tenant_id
        self.name = name
        self.category = category
        self.price = price
        self.description = description
        self.image_url = image_url
        self.available = available
        self.stock = stock
        self.created_at = created_at or datetime.utcnow().isoformat()
        self.updated_at = updated_at or datetime.utcnow().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert product to dictionary"""
        return {
            "productId": self.product_id,
            "tenantId": self.tenant_id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "description": self.description,
            "imageUrl": self.image_url,
            "available": self.available,
            "stock": self.stock,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Product':
        """Create product from dictionary"""
        return cls(
            tenant_id=data.get("tenantId"),
            name=data.get("name"),
            category=data.get("category"),
            price=data.get("price"),
            product_id=data.get("productId"),
            description=data.get("description"),
            image_url=data.get("imageUrl"),
            available=data.get("available", True),
            stock=data.get("stock", 100),
            created_at=data.get("createdAt"),
            updated_at=data.get("updatedAt")
        )


class OrderItem:
    """Item in an order"""
    
    def __init__(
        self,
        product_id: str,
        quantity: int,
        unit_price: float,
        name: Optional[str] = None
    ):
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price
        self.name = name
        self.subtotal = quantity * unit_price
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "productId": self.product_id,
            "quantity": self.quantity,
            "unitPrice": self.unit_price,
            "name": self.name,
            "subtotal": self.subtotal
        }


class Order:
    """Order model for KFC Order System"""
    
    def __init__(
        self,
        tenant_id: str,
        user_id: str,
        items: list,
        total_amount: float,
        order_id: Optional[str] = None,
        status: str = "pending",
        delivery_address: Optional[str] = None,
        delivery_phone: Optional[str] = None,
        notes: Optional[str] = None,
        assigned_cook: Optional[str] = None,
        assigned_dispatcher: Optional[str] = None,
        assigned_delivery: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):
        self.order_id = order_id or str(uuid.uuid4())
        self.tenant_id = tenant_id
        self.user_id = user_id
        self.items = items
        self.total_amount = total_amount
        self.status = status  # pending, accepted, cooking, ready, dispatching, delivered
        self.delivery_address = delivery_address
        self.delivery_phone = delivery_phone
        self.notes = notes
        self.assigned_cook = assigned_cook
        self.assigned_dispatcher = assigned_dispatcher
        self.assigned_delivery = assigned_delivery
        self.created_at = created_at or datetime.utcnow().isoformat()
        self.updated_at = updated_at or datetime.utcnow().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert order to dictionary"""
        return {
            "orderId": self.order_id,
            "tenantId": self.tenant_id,
            "userId": self.user_id,
            "items": [item.to_dict() if isinstance(item, OrderItem) else item for item in self.items],
            "totalAmount": self.total_amount,
            "status": self.status,
            "deliveryAddress": self.delivery_address,
            "deliveryPhone": self.delivery_phone,
            "notes": self.notes,
            "assignedCook": self.assigned_cook,
            "assignedDispatcher": self.assigned_dispatcher,
            "assignedDelivery": self.assigned_delivery,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Order':
        """Create order from dictionary"""
        items = []
        for item in data.get("items", []):
            if isinstance(item, dict):
                items.append(OrderItem(
                    product_id=item.get("productId"),
                    quantity=item.get("quantity"),
                    unit_price=item.get("unitPrice"),
                    name=item.get("name")
                ))
            else:
                items.append(item)
        
        return cls(
            tenant_id=data.get("tenantId"),
            user_id=data.get("userId"),
            items=items,
            total_amount=data.get("totalAmount"),
            order_id=data.get("orderId"),
            status=data.get("status", "pending"),
            delivery_address=data.get("deliveryAddress"),
            delivery_phone=data.get("deliveryPhone"),
            notes=data.get("notes"),
            assigned_cook=data.get("assignedCook"),
            assigned_dispatcher=data.get("assignedDispatcher"),
            assigned_delivery=data.get("assignedDelivery"),
            created_at=data.get("createdAt"),
            updated_at=data.get("updatedAt")
        )
