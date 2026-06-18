import os
import requests
from datetime import datetime, UTC
import json

API_URL= "https://data.cdc.gov/api/v3/views/q9mh-h2tw/query.json"
BRONZE_PATH= r"C:\Users\Joseph\Desktop\Healthcare-medallion\data\bronze"

#  os.makedirs(BRONZE_PATH, exist_ok= True)

def extract_cdc_data():
    print("Extracting from CDC API...")
    response = requests.get(API_URL, params={"$limit": 2000})
    data= response.json()

    # Save raw Json  exactly as received - no charges
    timestamp= datetime.now().strftime("%Y%m%d_%H%M%S")
    medallion_data= f"{BRONZE_PATH}CDC_RAW_{timestamp}.json"

    with open(medallion_data, "w") as f:
        json.dump(data, f)

    print(f"Bronze saved: {medallion_data} - {len(data)} records")
    return medallion_data

if __name__ == "__main__":
    extract_cdc_data()