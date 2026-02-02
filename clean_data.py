import boto3
import pandas as pd
import json
import io

s3 = boto3.client('s3', endpoint_url="http://localhost:4566", aws_access_key_id='test', aws_secret_access_key='test', region_name='us-east-1')
BUCKET = "globetrack-data-lake"

def process_data():
    print("?? Cleaning data...")
    response = s3.list_objects_v2(Bucket=BUCKET, Prefix='raw/iot/')
    all_data = []

    if 'Contents' not in response:
        print("? No files found in the bucket.")
        return

    for obj in response['Contents']:
        file_key = obj['Key']
        if file_key.endswith('/'):
            continue
            
        print(f"Reading: {file_key}")
        file_obj = s3.get_object(Bucket=BUCKET, Key=file_key)
        data_str = file_obj['Body'].read().decode('utf-8')
        json_dict = json.loads(data_str)
        all_data.append(pd.DataFrame([json_dict]))

    if all_data:
        df = pd.concat(all_data, ignore_index=True)
        df['temp_alert'] = df['temp'].apply(lambda x: 'CRITICAL' if x > 200 else 'NORMAL')
        df.to_csv("cleaned_fleet_data.csv", index=False)
        print("---")
        print(df.head())
        print("---")
        print("? Success! Created 'cleaned_fleet_data.csv'")
    else:
        print("? No data found to clean.")

if __name__ == "__main__":
    process_data()
