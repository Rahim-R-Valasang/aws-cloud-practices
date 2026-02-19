# This script uploads image file into S3 bucket using boto3 library.
import boto3
s3 = boto3.client('s3') # this is script for test for boto3
bucket_name = 'rahimslk444bucket890' # this is script for test for boto3
file_path = 'C:/Users/rahim.valasang/Desktop/AWS_SDK_Training_Day1/S3_Scripts/aws_image.png' # this is script for test for boto3
object_name = 'aws_image.png' # this is script for test for boto3
response = s3.upload_file(file_path, bucket_name, object_name) # this is script for test for boto3
print(response) #

