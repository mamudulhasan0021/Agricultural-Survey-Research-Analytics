# Data Dictionary

| Column | Data type | Description | Example |
|---|---|---|---|
| household_id | Text | Unique household survey record identifier | HH001 |
| district | Text | District where the surveyed household is located | Khulna |
| village | Text | Village identifier/name | Village_C |
| farmer_age | Integer | Farmer age in years | 49 |
| education_years | Integer | Years of formal education | 6 |
| family_size | Integer | Number of household members | 3 |
| land_decimal | Integer | Land area in decimals | 116 |
| main_crop | Text | Main crop reported | Boro Rice |
| salinity_level | Text | Salinity category | Low |
| irrigation | Text | Whether irrigation is used (Yes/No) | Yes |
| uses_salt_tolerant_variety | Text | Whether a salt-tolerant variety is used | No |
| received_training | Text | Whether farmer received training | No |
| credit_access | Text | Whether farmer has credit access | No |
| yield_kg_per_decimal | Decimal | Crop yield in kg per decimal | 18.9 |
| production_cost_bdt | Integer | Production cost in BDT | 46538 |
| revenue_bdt | Integer | Revenue in BDT | 61678 |
| profit_bdt | Integer | Profit in BDT | 15140 |

**Dataset grain:** one row per household survey record.  
**Currency:** BDT (Bangladeshi Taka).  
**Area unit:** decimal.  
**Yield unit:** kg per decimal.
