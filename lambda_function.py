import json
import logging
import os
from decimal import Decimal

import boto3
from boto3.dynamodb.conditions import Attr

logger = logging.getLogger()
logger.setLevel(logging.INFO)

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])


def json_default(value):
    if isinstance(value, Decimal):
        return int(value) if value % 1 == 0 else float(value)
    raise TypeError(f"Type {type(value).__name__} is not JSON serializable")


def lambda_handler(event, context):
    try:
        # Scan is suitable for this small demonstration project.
        # For production systems, prefer Query with a known partition key.
        response = table.scan()
        customers = response.get("Items", [])
        while "LastEvaluatedKey" in response:
            response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
            customers.extend(response.get("Items", []))

        body = {
            "message": "Customers retrieved successfully",
            "count": len(customers),
            "customers": customers
        }
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps(body, default=json_default)
        }
    except Exception:
        logger.exception("Could not retrieve customer records.")
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"message": "Unable to retrieve customers"})
        }
