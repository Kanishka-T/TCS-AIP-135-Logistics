



import boto3
import json
import random

s3 = boto3.client('s3', endpoint_url="http://localhost:4566", aws_access_key_id='test', aws_secret_access_key='test', region_name='us-east-1')
BUCKET_NAME = "globetrack-data-lake"

def send_data(folder, data, i):
    s3.put_object(Bucket=BUCKET_NAME, Key=f"raw/{folder}/data_{i}.json", Body=json.dumps(data))
    print(f"Uploaded to {folder}")

print("?? Starting...")
for i in range(1, 4):
    send_data("iot", {"id": i, "temp": random.randint(150, 220)}, i)
    send_data("logs", {"id": 100+i, "status": "Shipped"}, i)
    send_data("weather", {"city": "Bengaluru", "sky": "Sunny"}, i)
print("? Done!")
