import os
import json
import glob
import pandas as pd
import numpy as np
import duckdb

BRONZE_PATH = r"C:\Users\Joseph\Desktop\Healthcare-medallion\data\bronzeCDC_RAW_20260614_235806.json"
SILVER_PATH = r"C:\Users\Joseph\Desktop\Healthcare-medallion\data"

def transform_to_silver():
    # Load all bronze files
    all_files= glob.glob(f"{BRONZE_PATH}")
    all_records= []

    for f in all_files:
        with open(f) as file:
            all_records.extend(json.load(file))

    df= pd.DataFrame(all_records)
    print(f"Raw records loaded: {len(df)}")

    # Keep only relevant columns
    cols= ['fips_code', 'state', "estimated_hesitant", "estimated_hesitant_or_unsure",
           'estimated_strongly_hesitant',
           'social_vulnerability_index', 'svi_category',
           'ability_to_handle_a_covid', 'cvac_category',
           'percent_adults_fully',
           'percent_hispanic', 'percent_non_hispanic_american',
           'percent_non_hispanic_asian', 'percent_non_hispanic_black',
           'percent_non_hispanic_native',
           'percent_non_hispanic_white', 'geographical_point']

    new_df= df[cols].copy()

    new_df= new_df.replace( ['', ' ', 'NULL', 'null', 'N/A', 'n/a', 'Unknown'], np.nan
    )

    new_df = new_df.dropna(subset=cols, how='any')

    new_df.rename(columns={
        'estimated_hesitant': 'percent_hesitant',
        'estimated_hesitant_or_unsure': 'percent_hesitant_or_unsure',
        'estimated_strongly_hesitant': 'percent_strongly_hesitant'
    }, inplace=True)

    # Numeric columns
    numeric_cols = [
        'fips_code',
        'percent_hesitant',
        'percent_hesitant_or_unsure',
        'percent_strongly_hesitant',
        'social_vulnerability_index',
        'ability_to_handle_a_covid',
        'percent_adults_fully',
        'percent_hispanic',
        'percent_non_hispanic_american',
        'percent_non_hispanic_asian',
        'percent_non_hispanic_black',
        'percent_non_hispanic_native',
        'percent_non_hispanic_white'
    ]

    # String columns
    string_cols = [
        'svi_category',
        'cvac_category',
        'state'
    ]

    # Convert numeric columns
    for col in numeric_cols:
        new_df[col] = pd.to_numeric(new_df[col], errors='coerce')

    # Convert string columns
    for col in string_cols:
        new_df[col] = new_df[col].astype('string')

    # Keep Geographical Point as object
    new_df['geographical_point'] = new_df['geographical_point'].astype('object')

    # Remove duplicates

    output= f"{SILVER_PATH}\cdc_clean.csv"
    new_df.to_csv(output, index= False)
    print(f"Silver saved: {output} - {len(new_df)} clean records")

if __name__ == "__main__":
    transform_to_silver()