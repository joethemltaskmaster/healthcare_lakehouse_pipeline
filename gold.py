import duckdb
import os

SILVER_PATH= r"C:\Users\Joseph\Desktop\Healthcare-medallion\data\cdc_clean.csv"
GOLD_PATH= r"C:\Users\Joseph\Desktop\Healthcare-medallion\data\gold_csv\\"
# os.makedirs(GOLD_PATH, exist_ok= True)

def build_gold():
    con= duckdb.connect()

    slvs = con.execute(f"""
        Select 
            state,
            AVG(percent_hesitant) AS avg_per_hes,
            AVG(percent_hesitant_or_unsure) AS avg_per_or_un,
            AVG(percent_strongly_hesitant) as avg_per_str_hes,
            AVG(percent_adults_fully) as avg_adults
        from read_csv('{SILVER_PATH}')
        group by state
    """).df()

    slvs.to_csv(f"{GOLD_PATH}_state_level_vaccine_summary.csv", index=False)
    print(f"Gold Table 1 saved - {len(slvs)} rows")

    svi_category = con.execute(f"""
        Select
            svi_category,
            AVG(percent_hesitant) as avg_per_hes,
            AVG(percent_adults_fully) as avg_adults
        from read_csv('{SILVER_PATH}')
        group by svi_category
    """).df()
    svi_category.to_csv(f"{GOLD_PATH}_svi_category_analysis.csv", index=False)
    print(f"Gold Table 2 saved - {len(svi_category)} rows")

    cvac_category= con.execute(f"""
        Select
            cvac_category,
            AVG(percent_hesitant) as avg_per_hes,
            AVG(percent_strongly_hesitant) as avg_per_str_hes,
            AVG(percent_adults_fully) as avg_adults
        from read_csv('{SILVER_PATH}')
        group by cvac_category    
    """).df()
    cvac_category.to_csv(f"{GOLD_PATH}_cvac_category_analysis.csv", index=False)
    print(f"Gold Table 3 saved - {len(cvac_category)} rows")

if __name__ == "__main__":
    build_gold()