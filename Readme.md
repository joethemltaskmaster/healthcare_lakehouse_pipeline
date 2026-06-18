# 📊 Insights & Storytelling

This project explores how **vaccine hesitancy**, **social vulnerability**, and **community readiness for vaccine rollout** interact across U.S. states and counties. The dashboards reveal that vaccination outcomes are influenced not only by individual choices but also by broader socioeconomic and structural factors.

---

# State-Level Vaccine Summary

The State-Level dashboard provides a high-level view of vaccine confidence across the United States.

## Key Findings

- **49 states** were represented in the analysis.
- The overall average hesitancy rate was approximately **6%**, while strong hesitancy averaged around **4%**.
- The percentage of fully vaccinated adults consistently exceeded hesitancy levels.
- Geographic differences across states suggest that local demographics, healthcare access, and public policies influence vaccine uptake.

### Screenshot

> *State-Level Vaccine Summary DASHBOARD*


![SLVS](./screenshot/state_level_summary_confi.jpg)



## Story

> Although vaccine hesitancy exists across the country, vaccination rates generally exceeded hesitancy levels. This suggests that public health interventions and vaccine accessibility efforts were effective in encouraging uptake despite varying levels of skepticism.

---

# Social Vulnerability Index (SVI) Analysis

The SVI dashboard highlights the relationship between community vulnerability and vaccination outcomes.

## Key Findings

- Counties classified as **Very Low Vulnerability** recorded the highest vaccination rates.
- Vaccination percentages declined progressively as vulnerability increased.
- Highly vulnerable communities experienced lower vaccine uptake.
- Vulnerable populations faced both vaccine resistance and accessibility challenges.

### Screenshot

> *SOCIAL VULNERABILITY INDEX DASHBOARD*


![SVI Analysis](./screenshot/svi category analysis.jpg)



## Story

> Communities with stronger socioeconomic conditions and healthcare access achieved better vaccination outcomes, while vulnerable communities encountered additional barriers that limited vaccine adoption.

---

# Relationship Between Hesitancy and Vaccination

The comparative analysis demonstrates an inverse relationship between hesitancy and vaccination rates.

## Key Findings

- Higher vaccination rates were associated with lower hesitancy levels.
- Vaccination rates exceeded hesitancy across all vulnerability categories.
- The gap between vaccine uptake and hesitancy narrowed as vulnerability increased.

## Story

> Vaccine hesitancy alone does not fully explain lower vaccination rates. Social vulnerability compounds existing barriers, creating environments where communities experience both reduced confidence and limited access to healthcare services.

---

# Overall Business Insights

This analysis demonstrates that:

1. **Social vulnerability is associated with lower vaccination coverage.**
2. **Communities with fewer vulnerabilities achieve higher vaccine uptake.**
3. **Targeted interventions are essential for high-risk populations.**
4. **Healthcare accessibility and socioeconomic conditions significantly influence public health outcomes.**

---

# Project Takeaway

> Vaccine hesitancy is not solely a behavioral issue—it is closely linked to social vulnerability and community readiness. By integrating vaccination metrics with SVI and CVAC indicators, this project provides a data-driven framework for identifying populations that may benefit most from focused public health interventions.

---

# Dashboard Components

## State-Level Vaccine Summary

- KPI Cards
- State Comparison Bar Chart
- Geographic Map Visualization

## SVI Category Analysis

- Vaccination Rate by SVI Category
- Hesitancy Distribution Donut Chart
- Combined Hesitancy vs Vaccination Comparison

---

## Technologies Used

- **Python**
- **Pandas**
- **DuckDB**
- **Power BI**
- **Medallion Architecture (Bronze → Silver → Gold)**

---

## Conclusion

This project transforms raw CDC vaccine data into meaningful business insights that support evidence-based decision-making, healthcare equity initiatives, and population-level analysis.