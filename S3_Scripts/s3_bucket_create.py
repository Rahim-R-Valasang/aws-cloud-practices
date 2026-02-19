#this script creates s3 Bucket with boto3 library.
import boto3 # this is script for test for boto3

client = boto3.client('s3') # this is script for test for boto3

response = client.create_bucket( 
    Bucket = 'rahimslk444bucket890', # this is script for test for boto3
    ACL = 'private' # this is script for test for boto3
)
print(response)