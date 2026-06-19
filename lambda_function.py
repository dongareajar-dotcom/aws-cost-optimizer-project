import boto3

ec2 = boto3.client('ec2')

INSTANCE_ID = "i-01fa680a7525c1ec8"

def lambda_handler(event, context):

    ec2.stop_instances(
        InstanceIds=[INSTANCE_ID]
    )

    return {
        "statusCode": 200,
        "message": "EC2 instance stopped successfully"
    }
