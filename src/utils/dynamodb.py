import boto3
import os
from typing import Dict, Any, List, Optional
from decimal import Decimal

# Initialize DynamoDB client
dynamodb = boto3.resource('dynamodb', region_name=os.environ.get('REGION', 'us-east-1'))


class DynamoDBClient:
    """Wrapper for DynamoDB operations"""
    
    def __init__(self, table_name: str):
        self.table = dynamodb.Table(table_name)
        self.table_name = table_name
    
    def get_item(self, key: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Get single item from table"""
        try:
            response = self.table.get_item(Key=key)
            return response.get('Item')
        except Exception as e:
            print(f"Error getting item from {self.table_name}: {str(e)}")
            return None
    
    def put_item(self, item: Dict[str, Any]) -> bool:
        """Put item into table"""
        try:
            self.table.put_item(Item=item)
            return True
        except Exception as e:
            print(f"Error putting item in {self.table_name}: {str(e)}")
            return False
    
    def update_item(self, key: Dict[str, Any], update_data: Dict[str, Any]) -> bool:
        """Update item in table"""
        try:
            update_expression = "SET " + ", ".join([f"{k} = :{k}" for k in update_data.keys()])
            expression_attribute_values = {f":{k}": v for k, v in update_data.items()}
            
            self.table.update_item(
                Key=key,
                UpdateExpression=update_expression,
                ExpressionAttributeValues=expression_attribute_values
            )
            return True
        except Exception as e:
            print(f"Error updating item in {self.table_name}: {str(e)}")
            return False
    
    def delete_item(self, key: Dict[str, Any]) -> bool:
        """Delete item from table"""
        try:
            self.table.delete_item(Key=key)
            return True
        except Exception as e:
            print(f"Error deleting item from {self.table_name}: {str(e)}")
            return False
    
    def query(
        self,
        key_condition_expression: str,
        expression_attribute_values: Dict[str, Any],
        index_name: Optional[str] = None,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Query items from table"""
        try:
            kwargs = {
                'KeyConditionExpression': key_condition_expression,
                'ExpressionAttributeValues': expression_attribute_values
            }
            
            if index_name:
                kwargs['IndexName'] = index_name
            
            if limit:
                kwargs['Limit'] = limit
            
            response = self.table.query(**kwargs)
            return response.get('Items', [])
        except Exception as e:
            print(f"Error querying {self.table_name}: {str(e)}")
            return []
    
    def scan(
        self,
        filter_expression: Optional[str] = None,
        expression_attribute_values: Optional[Dict[str, Any]] = None,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Scan items from table"""
        try:
            kwargs = {}
            
            if filter_expression:
                kwargs['FilterExpression'] = filter_expression
            
            if expression_attribute_values:
                kwargs['ExpressionAttributeValues'] = expression_attribute_values
            
            if limit:
                kwargs['Limit'] = limit
            
            response = self.table.scan(**kwargs)
            return response.get('Items', [])
        except Exception as e:
            print(f"Error scanning {self.table_name}: {str(e)}")
            return []


def decimal_default(obj):
    """Helper to convert Decimal objects to float for JSON serialization"""
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError
