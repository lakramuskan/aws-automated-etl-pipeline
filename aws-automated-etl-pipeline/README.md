# Automated ETL Pipeline on AWS

## Overview

This project implements an automated ETL (Extract, Transform, Load) pipeline using AWS cloud services. The pipeline processes student placement data stored in Amazon S3, automatically triggers data transformation using AWS Glue, and sends notifications upon successful execution.

The solution follows an event-driven architecture using Amazon EventBridge, AWS Lambda, AWS Glue, Amazon S3, and Amazon SNS.

---

## Problem Statement

Organizations often receive data that requires cleaning and transformation before analysis. Performing these tasks manually is time-consuming and prone to errors.

This project automates the complete ETL workflow by:

* Detecting new data uploads
* Triggering ETL jobs automatically
* Cleaning and transforming data
* Storing processed output
* Sending completion notifications

---

## Dataset

The dataset contains student placement records with the following attributes:

| Column       | Description                                   |
| ------------ | --------------------------------------------- |
| SNO          | Student ID                                    |
| Name         | Student Name                                  |
| CGPA         | Academic Performance                          |
| Resume Score | Resume Evaluation Score                       |
| Placed       | Placement Status (1 = Placed, 0 = Not Placed) |

Example:

```csv
SNO,Name,cgpa,resume_score,placed
17,Vivaan Gupta,8.04,7.64,1
28,Ishita Bose,5.51,6.15,0
40,Aman Bhatt,7.50,6.19,1
```

---

## AWS Services Used

### Amazon S3

Stores raw input files and transformed output files.

### AWS Lambda

Triggers AWS Glue jobs automatically when new data is uploaded.

### AWS Glue

Performs data transformation and processing.

### Amazon EventBridge

Monitors S3 events and invokes Lambda functions.

### Amazon SNS

Sends email notifications after ETL completion.

---

## Architecture

```text
Student Dataset Upload
          │
          ▼
     Amazon S3
          │
          ▼
  Amazon EventBridge
          │
          ▼
      AWS Lambda
          │
          ▼
      AWS Glue
          │
          ▼
 Processed Dataset
     (Amazon S3)
          │
          ▼
     Amazon SNS
   Email Notification
```

---

## Workflow

1. Upload placement dataset to Amazon S3.
2. EventBridge detects the upload event.
3. EventBridge triggers the Lambda function.
4. Lambda starts the AWS Glue ETL job.
5. Glue processes and transforms the dataset.
6. Transformed data is stored in the output S3 bucket.
7. SNS sends a completion notification.

---

## ETL Transformations

The AWS Glue job performs:

* Data validation
* Data cleaning
* Duplicate checking
* Column standardization
* Output generation

---

## Project Structure

```text
aws-automated-etl-pipeline/
│
├── README.md
├── architecture/
│   └── architecture-diagram.png
│
├── lambda/
│   └── lambda_function.py
│
├── glue/
│   └── glue_job_script.py
│
├── sample-data/
│   ├── input.csv
│   └── transformed_output.csv
│
├── screenshots/
│   ├── s3-bucket.png
│   ├── glue-job.png
│   ├── eventbridge-rule.png
│   └── sns-notification.png
│
└── report/
    └── Project_Report.pdf
```

---

## Sample Lambda Function

```python
import boto3

def lambda_handler(event, context):
    glue = boto3.client('glue')

    response = glue.start_job_run(
        JobName='muskanpoojajob'
    )

    return {
        'statusCode': 200,
        'body': f"Started Glue Job: {response['JobRunId']}"
    }
```

---

## Results

* Automated ETL execution
* Event-driven workflow
* Serverless architecture
* Reduced manual intervention
* Real-time notifications
* Scalable cloud-based solution

---

## Future Enhancements

* Integration with Amazon Redshift
* CloudWatch monitoring dashboard
* Automated data quality checks
* CI/CD deployment pipeline
* Advanced analytics and reporting

---

## Technologies Used

* AWS S3
* AWS Lambda
* AWS Glue
* Amazon EventBridge
* Amazon SNS
* Python
* Boto3
* Cloud Computing

---

## Author

**Muskan**

B.Tech Computer Science Engineering

Cloud Computing Project
