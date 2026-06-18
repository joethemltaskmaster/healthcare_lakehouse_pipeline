from bronze import extract_cdc_data
from silver import transform_to_silver
from gold import build_gold

def run_pipeline():
    print("\n Starting Healthcare Medallion Pipeline\n")
    print(" BRONZE: Extracting raw data ")
    extract_cdc_data()
    print("\n SILVER: Cleaning & validating ")
    transform_to_silver()
    print("\n GOLD: Aggregating for analytics ")
    build_gold()
    print("\n Pipeline complete!")


if __name__ == "__main__":
    run_pipeline()