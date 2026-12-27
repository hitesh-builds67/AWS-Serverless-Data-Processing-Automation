# AWS Serverless Data Processing and Automation

**Project By:** Hitesh Hari Kolte

## 1. Project Overview

This project demonstrates an AWS serverless data processing and automation solution. It processes customer CSV files uploaded to Amazon S3, transfers messages through Amazon SQS, processes records using AWS Lambda, and stores customer data in Amazon DynamoDB.

The project also provides an API to retrieve customer records and sends email notifications after successful processing.

## 2. AWS Services Used

- **Amazon S3:** Stores customer CSV files with versioning and encryption enabled.
- **Amazon SQS:** Receives messages and triggers asynchronous processing.
- **AWS Lambda:** Processes CSV files and handles API requests using Python and Boto3.
- **Amazon DynamoDB:** Stores processed customer records.
- **Amazon API Gateway:** Provides the GET `/customers` API endpoint.
- **Amazon SNS:** Sends email notifications about processing results.
- **AWS Secrets Manager:** Stores application configuration securely.
- **Amazon EventBridge Scheduler:** Automates EC2 instance start and stop operations.
- **Amazon EC2:** Provides the environment for AWS CLI and Systems Manager demonstrations.
- **AWS Systems Manager:** Enables secure instance management through Session Manager.
- **Amazon CloudWatch:** Monitors Lambda execution logs.

## 3. Project Architecture

**Processing workflow:**

1. Customer CSV files are uploaded to Amazon S3.
2. S3 sends an event notification to Amazon SQS.
3. SQS triggers the CSV processing Lambda function.
4. Lambda reads and processes the CSV data.
5. Processed customer records are stored in DynamoDB.
6. Amazon SNS sends an email notification.
7. API Gateway invokes the API Lambda function to retrieve customer records.

EventBridge Scheduler separately automates EC2 start and stop operations.

## 4. Project Folder Structure

```text
AWS-Serverless-Data-Processing-Automation/
│
├── Application/
│   └── Project_3_Application/
│       ├── lambda/
│       │   ├── api_handler/
│       │   └── csv_processor/
│       ├── sample_data/
│       │   ├── customers.csv
│       │   ├── customers-test.csv
│       │   ├── customers-test-2.csv
│       │   ├── customers-test-3.csv
│       │   └── customers-test-4.csv
│       └── README.md
│
├── Architecture/
│   └── Project architecture diagram
│
├── Documentation/
│   └── Project documentation PDF
│
├── Screenshots/
│   └── AWS implementation evidence
│
└── README.md
```

## 5. Key Features

- Automated CSV file processing.
- Asynchronous message processing using SQS.
- Customer record storage in DynamoDB.
- REST API for retrieving customer records.
- Email notifications using SNS.
- Secure application configuration using Secrets Manager.
- S3 encryption and versioning.
- Automated EC2 start and stop scheduling.
- Monitoring through CloudWatch.
- Secure EC2 access using Systems Manager.

## 6. Testing and Verification

The project was tested by uploading multiple customer CSV files to S3.

Verification included:
- Successful SQS-triggered Lambda execution.
- Customer records stored in DynamoDB.
- Successful API Gateway GET `/customers` response.
- Successful SNS email notification.
- CloudWatch execution logs.
- S3 upload, download, encryption and versioning.
- EC2 scheduling and Systems Manager connectivity.

## 7. Learning Outcomes

Through this project, I gained practical experience with AWS serverless architecture, Python, Boto3, event-driven processing, cloud storage, database integration, API development, monitoring and automation.

## 8. Author

**Hitesh Hari Kolte**

AWS Cloud Project – Project 3

**Region:** Asia Pacific (Mumbai) – `ap-south-1`
