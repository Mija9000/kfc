import os
import json
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.response import success_response, error_response
from src.utils.auth import extract_tenant_and_user
from src.utils.validators import validate_order_data
from src.services.order_service import OrderService
from src.services.product_service import ProductService


def create_order(event, context):
    """Create new order"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        body = json.loads(event.get("body", "{}"))
        
        # Validate order data
        is_valid, error = validate_order_data(body)
        if not is_valid:
            return error_response(400, error)
        
        order_data = {
            "tenantId": tenant_id,
            "userId": user_id,
            "items": body.get("items"),
            "totalAmount": body.get("totalAmount"),
            "deliveryAddress": body.get("deliveryAddress"),
            "deliveryPhone": body.get("deliveryPhone"),
            "notes": body.get("notes")
        }
        
        success, order, error = OrderService.create_order(order_data)
        
        if not success:
            return error_response(400, error)
        
        return success_response(201, order.to_dict(), "Order created successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def get_order(event, context):
    """Get order by ID"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        order_id = event.get("pathParameters", {}).get("orderId")
        
        order = OrderService.get_order(tenant_id, order_id)
        
        if not order:
            return error_response(404, "Order not found")
        
        # Users can only see their own orders, admins can see all
        if order.user_id != user_id and role != "admin" and role != "cook" and role != "dispatcher" and role != "delivery":
            return error_response(403, "You can only view your own orders")
        
        return success_response(200, order.to_dict(), "Order retrieved successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def list_orders(event, context):
    """List orders"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        # If user is customer, list their own orders
        # If user is staff (cook, dispatcher, delivery), list all orders
        # If user is admin, list all orders
        
        if role == "customer":
            orders = OrderService.list_orders(tenant_id, user_id)
        else:
            orders = OrderService.list_orders(tenant_id)
        
        return success_response(200, [o.to_dict() for o in orders], "Orders retrieved successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def update_order_status(event, context):
    """Update order status (workflow)"""
    try:
        tenant_id, user_id, role = extract_tenant_and_user(event)
        
        if not tenant_id or not user_id:
            return error_response(401, "Unauthorized")
        
        # Only staff can update order status
        if role not in ["admin", "cook", "dispatcher", "delivery"]:
            return error_response(403, "Only staff can update order status")
        
        order_id = event.get("pathParameters", {}).get("orderId")
        body = json.loads(event.get("body", "{}"))
        
        new_status = body.get("status")
        
        if not new_status:
            return error_response(400, "Missing status field")
        
        success, error = OrderService.update_order_status(
            tenant_id,
            order_id,
            new_status,
            user_id,
            role
        )
        
        if not success:
            return error_response(400, error)
        
        updated_order = OrderService.get_order(tenant_id, order_id)
        
        return success_response(200, updated_order.to_dict() if updated_order else None, "Order status updated successfully")
    
    except Exception as e:
        return error_response(500, "Internal server error", str(e))


def process_order_event(event, context):
    """
    Process order events from EventBridge
    This is triggered by EventBridge events for workflow processing
    """
    try:
        detail = event.get("detail", {})
        detail_type = event.get("detail-type", "")
        
        print(f"Processing order event: {detail_type}")
        print(f"Event detail: {json.dumps(detail)}")
        
        # Here you could trigger Step Functions for workflow orchestration
        # or perform other processing based on the event
        
        order_id = detail.get("orderId")
        status = detail.get("status")
        
        if detail_type == "Order Created":
            print(f"New order created: {order_id}")
            # Could trigger workflow here
        
        elif detail_type == "Order Status Changed":
            print(f"Order {order_id} status changed to: {status}")
            # Could update dashboard or send notifications
        
        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Event processed successfully",
                "orderId": order_id,
                "eventType": detail_type
            })
        }
    
    except Exception as e:
        print(f"Error processing event: {str(e)}")
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": "Failed to process event",
                "details": str(e)
            })
        }
