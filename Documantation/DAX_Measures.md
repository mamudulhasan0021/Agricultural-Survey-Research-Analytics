# Suggested DAX Measures

Create these measures in Power BI (adjust table name if yours differs).

```DAX
Total Farmers =
DISTINCTCOUNT(Agricultural_Survey[household_id])

Total Revenue =
SUM(Agricultural_Survey[revenue_bdt])

Total Production Cost =
SUM(Agricultural_Survey[production_cost_bdt])

Total Profit =
SUM(Agricultural_Survey[profit_bdt])

Profit Margin =
DIVIDE([Total Profit], [Total Revenue], 0)

Average Yield =
AVERAGE(Agricultural_Survey[yield_kg_per_decimal])

Average Farmer Age =
AVERAGE(Agricultural_Survey[farmer_age])

Total Land =
SUM(Agricultural_Survey[land_decimal])

Average Profit per Decimal =
DIVIDE([Total Profit], [Total Land], 0)

Farmers Received Training =
CALCULATE(
    [Total Farmers],
    Agricultural_Survey[received_training] = "Yes"
)

Salt-Tolerant Variety Users =
CALCULATE(
    [Total Farmers],
    Agricultural_Survey[uses_salt_tolerant_variety] = "Yes"
)

Adoption Rate =
DIVIDE([Salt-Tolerant Variety Users], [Total Farmers], 0)
```

Format currency measures as BDT, Profit Margin and Adoption Rate as Percentage, and yield as decimal number with two decimal places. Avoid multiplying a ratio by 100 when the measure is formatted as Percentage.
