# 🚀 Automated AWS Cost Optimizer

## Overview

This project automatically stops underutilized EC2 instances using AWS Lambda and CloudWatch alarms, helping reduce unnecessary AWS costs.

## Architecture

```text
EC2 Instance
      ↓
CloudWatch Alarm
      ↓
AWS Lambda
      ↓
Stop EC2 Instance
```

## AWS Services Used

- AWS EC2
- AWS Lambda
- AWS CloudWatch
- IAM

## Workflow

1. Monitor EC2 CPU utilization.
2. Trigger CloudWatch Alarm when CPU < 5%.
3. Invoke Lambda function.
4. Automatically stop EC2 instance.

## Screenshots

### EC2 Instance Running

<img width="1875" height="492" alt="ec2-running" src="https://github.com/user-attachments/assets/b5828692-5b7a-4c34-89c4-10fcea734ef2" />


### CloudWatch Alarm

<img width="1912" height="542" alt="cloudwatch-alarm" src="https://github.com/user-attachments/assets/e6ed3aa0-0099-45a7-aa59-2677e088b0a6" />


### Lambda Function

<img width="1698" height="691" alt="lambda-function" src="https://github.com/user-attachments/assets/f14b6ff6-f636-4514-88ff-7eace330653e" />


### Lambda Success

<img width="1827" height="687" alt="lambda-successs1" src="https://github.com/user-attachments/assets/19478256-724f-40d1-b8e4-b42a4451de55" />


### EC2 Instance Stopped

<img width="1598" height="312" alt="ec2-stopped" src="https://github.com/user-attachments/assets/4ee842ea-cc24-44a1-8dbc-db65041c4beb" />


### IAM Role

<img width="1893" height="732" alt="iam-role" src="https://github.com/user-attachments/assets/95414de1-f911-43ab-9e72-6694201c1702" />


## Learning Outcomes

- AWS Lambda
- CloudWatch Monitoring
- EC2 Automation
- IAM Permissions
- Event-Driven Architecture
- Cost Optimization
