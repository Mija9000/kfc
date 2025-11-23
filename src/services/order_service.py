import os
import json
import boto3
from typing import Dict, Any, Optional, List
from decimal import Decimal
from datetime import datetime
from src.utils.dynamodb import DynamoDBClient
from src.models.models import Order, OrderItem

ORDERS_TABLE = os.environ.get('ORDERS_TABLE', 'kfc-order-system-orders-dev')
EVENTBRIDGE_EVENT_BUS = os.environ.get('EVENTBRIDGE_EVENT_BUS', 'kfc-order-system-event-bus-dev')

orders_db = DynamoDBClient(ORDERS_TABLE)
events = boto3.client('events', region_name=os.environ.get('REGION', 'us-east-1'))


class OrderService:
    """Service for order operations"""
    
    @staticmethod
    def create_order(order_data: Dict[str, Any]) -> tuple[bool, Optional[Order], Optional[str]]:
        """Create a new order"""
        try:
            tenant_id = order_data.get("tenantId")
            user_id = order_data.get("userId")
            items_data = order_data.get("items", [])
            total_amount = order_data.get("totalAmount")
            
            if not all([tenant_id, user_id, items_data, total_amount]):
                return False, None, "Missing required fields"
            
            # Convert items data to OrderItem objects
            items = []
            for item in items_data:
                order_item = OrderItem(
                    product_id=item.get("productId"),
                    quantity=item.get("quantity"),
                    unit_price=item.get("unitPrice"),
                    name=item.get("name")
                )
                items.append(order_item)
            
            # Create order
            order = Order(
                tenant_id=tenant_id,
                user_id=user_id,
                items=items,
                total_amount=total_amount,
                delivery_address=order_data.get("deliveryAddress"),
                delivery_phone=order_data.get("deliveryPhone"),
                notes=order_data.get("notes")
            )
            
            # Save to DynamoDB
            order_dict = order.to_dict()
            # Convert Decimal for DynamoDB if needed
            success = orders_db.put_item(order_dict)
            
            if success:
                # Publish event to EventBridge
                OrderService._publish_event("Order Created", order)
                return True, order, None
            else:
                return False, None, "Failed to create order"
        
        except Exception as e:
            return False, None, str(e)
    
    @staticmethod
    def get_order(tenant_id: str, order_id: str) -> Optional[Order]:
        """Get order by ID"""
        try:
            key = {"tenantId": tenant_id, "orderId": order_id}
            order_data = orders_db.get_item(key)
            
            if order_data:
                return Order.from_dict(order_data)
            return None
        except Exception as e:
            print(f"Error getting order: {str(e)}")
            return None
    
    @staticmethod
    def list_orders(tenant_id: str, user_id: Optional[str] = None) -> List[Order]:
        """List orders for a tenant or user"""
        try:
            if user_id:
                # Query by user
                items = orders_db.query(
                    key_condition_expression="tenantId = :tenant_id AND userId = :user_id",
                    expression_attribute_values={
                        ":tenant_id": tenant_id,
                        ":user_id": user_id
                    },
                    index_name="userIdIndex"
                )
            else:
                # Query all orders for tenant
                items = orders_db.query(
                    key_condition_expression="tenantId = :tenant_id",
                    expression_attribute_values={":tenant_id": tenant_id}
                )
            
            return [Order.from_dict(item) for item in items]
        except Exception as e:
            print(f"Error listing orders: {str(e)}")
            return []
    
    @staticmethod
    def update_order_status(
        tenant_id: str,
        order_id: str,
        new_status: str,
        assigned_user_id: Optional[str] = None,
        role: Optional[str] = None
    ) -> tuple[bool, Optional[str]]:
        """Update order status"""
        try:
            # Validate status transition
            valid_statuses = ["pending", "accepted", "cooking", "ready", "dispatching", "delivered", "cancelled"]
            if new_status not in valid_statuses:
                return False, f"Invalid status: {new_status}"
            
            update_data = {
                "status": new_status,
                "updatedAt": datetime.utcnow().isoformat()
            }
            
            # Assign user based on role
            if role == "cook":
                update_data["assignedCook"] = assigned_user_id
            elif role == "dispatcher":
                update_data["assignedDispatcher"] = assigned_user_id
            elif role == "delivery":
                update_data["assignedDelivery"] = assigned_user_id
            
            key = {"tenantId": tenant_id, "orderId": order_id}
            success = orders_db.update_item(key, update_data)
            
            if success:
                # Publish event
                order = OrderService.get_order(tenant_id, order_id)
                if order:
                    OrderService._publish_event("Order Status Changed", order)
                return True, None
            else:
                return False, "Failed to update order status"
        
        except Exception as e:
            return False, str(e)
    
    @staticmethod
    def _publish_event(event_type: str, order: Order) -> bool:
        """Publish order event to EventBridge"""
        try:
            response = events.put_events(
                Entries=[
                    {
                        'Source': 'kfc.orders',
                        'DetailType': event_type,
                        'Detail': json.dumps(order.to_dict()),
                        'EventBusName': EVENTBRIDGE_EVENT_BUS
                    }
                ]
            )
            return response['FailedEntryCount'] == 0
        except Exception as e:
            print(f"Error publishing event: {str(e)}")
            return False
    
    @staticmethod
    def get_orders_by_status(tenant_id: str, status: str) -> List[Order]:
        """Get orders by status"""
        try:
            items = orders_db.scan(
                filter_expression="tenantId = :tenant_id AND #status = :status",
                expression_attribute_values={
                    ":tenant_id": tenant_id,
                    ":status": status
                }
            )
            return [Order.from_dict(item) for item in items]
        except Exception as e:
            print(f"Error getting orders by status: {str(e)}")
            return []
