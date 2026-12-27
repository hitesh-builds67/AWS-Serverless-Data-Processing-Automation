import csv
import io
import json
import logging
import os
from datetime import datetime, timezone

import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client("s3")
dynamodb = boto3.resource("dynamodb")
sns = boto3.client("sns")
secretsmanager = boto3.client("secretsmanager")

TABLE_NAME = os.environ["TABLE_NAME"]
SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]
SECRET_NAME = os.environ.get("SECRET_NAME", "project3/app-config")
table = dynamodb.Table(TABLE_NAME)


def read_app_secret():
    """Read the project configuration secret (demonstration of Secrets Manager)."""
    try:
        response = secretsmanager.get_secret_value(SecretId=SECRET_NAME)
        secret_string = response.get("SecretString", "{}")
        logger.info("Secrets Manager configuration retrieved successfully.")
        return json.loads(secret_string) if secret_string.startswith("{") else {
            "APP_ENV": secret_string
        }
    except ClientError:
        logger.exception("Could not retrieve the configured secret.")
        raise


def notify(subject, message):
    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject=subject[:100],
        Message=message
    )


def process_csv(bucket, key):
    secret_config = read_app_secret()
    response = s3.get_object(Bucket=bucket, Key=key)
    content = response["Body"].read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(content))

    if not reader.fieldnames:
        raise ValueError(f"{key} does not contain a CSV header row.")

    saved = 0
    for row_number, row in enumerate(reader, start=1):
        # The table's partition key is fileName and sort key is none.
        item = {
            "fileName": key,
            "none": str(row_number),
            **{str(k): str(v) for k, v in row.items() if k is not None}
        }
        table.put_item(Item=item)
        saved += 1

    message = (
        "CSV Processing Successful\n"
        f"Bucket: {bucket}\n"
        f"File: {key}\n"
        f"Records saved: {saved}\n"
        f"Environment: {secret_config.get('APP_ENV', 'not specified')}\n"
        f"Completed: {datetime.now(timezone.utc).isoformat()}"
    )
    notify("AWS Project 3 - CSV Processing Completed", message)
    logger.info("Finished processing %s; saved %d records.", key, saved)
    return saved


def lambda_handler(event, context):
    failures = []
    for record in event.get("Records", []):
        message_id = record.get("messageId")
        try:
            body = json.loads(record["body"])
            # S3 event notifications delivered through SQS.
            for s3_record in body.get("Records", []):
                bucket = s3_record["s3"]["bucket"]["name"]
                key = s3_record["s3"]["object"]["key"]
                process_csv(bucket, key)
        except Exception:
            logger.exception("Failed to process SQS message %s", message_id)
            if message_id:
                failures.append({"itemIdentifier": message_id})

    return {"batchItemFailures": failures}
