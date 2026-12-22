# ETL & Data Preparation Documentation

## 1. Source
- File: `Farm_survey_practice.csv` (published copy: `data/Agricultural_Survey_Dataset.csv`)
- Rows: 300
- Columns: 17
- Grain: one row per household survey record
- Key: `household_id` (300 unique values)

## 2. Extract
1. Open Power BI Desktop.
2. Select **Home → Get Data → Text/CSV**.
3. Select the agricultural survey CSV.
4. Choose **Transform Data** to open Power Query Editor.

## 3. Transform — verified checks from the supplied file
The supplied CSV was independently profiled:
- No missing values across the 17 columns.
- `household_id` is unique for all 300 records.
- Numeric fields: `farmer_age`, `education_years`, `family_size`, `land_decimal`, `yield_kg_per_decimal`, `production_cost_bdt`, `revenue_bdt`, `profit_bdt`.
- Categorical fields: `district`, `village`, `main_crop`, `salinity_level`, `irrigation`, `uses_salt_tolerant_variety`, `received_training`, `credit_access`.
- District values: Khulna and Satkhira.
- Salinity values: Low, Medium, High.
- Binary Yes/No fields were checked for consistent labels.
- Financial validation: `revenue_bdt - production_cost_bdt` equals `profit_bdt` for the supplied records.

## 4. Recommended Power Query transformation log
Use this checklist to document the actual steps in your PBIX. Keep only the steps you truly performed:
1. Promoted headers.
2. Assigned correct data types to numeric and text columns.
3. Trimmed/cleaned text fields where required.
4. Standardized category spelling/capitalization where required.
5. Checked and handled blank/null records (the supplied CSV currently has none).
6. Checked duplicate `household_id` values (none in the supplied CSV).
7. Validated financial fields and yield values.
8. Renamed the final query to `Agricultural_Survey`.
9. Applied changes and loaded the prepared table into the model.

**Do not claim Merge or Append unless you actually used multiple source tables and performed those operations.** The supplied file is a single flat table; no separate lookup/source tables were supplied for this project.

## 5. Load
Select **Close & Apply** to load the prepared table into Power BI.

## 6. Data model
The supplied data is a single fact-like survey table. District, village, crop, salinity and farmer attributes are columns in the same table. A star schema is not required unless additional dimension tables were created.

## 7. KPI definitions
- Total Revenue = SUM(revenue_bdt)
- Total Production Cost = SUM(production_cost_bdt)
- Total Profit = SUM(profit_bdt)
- Profit Margin = DIVIDE([Total Profit], [Total Revenue], 0)
- Total Farmers = DISTINCTCOUNT(household_id)
- Average Yield = AVERAGE(yield_kg_per_decimal)
- Total Land = SUM(land_decimal)
- Average Farmer Age = AVERAGE(farmer_age)

Format Profit Margin as Percentage once. Do not multiply by 100 in the DAX measure if percentage formatting is applied.

## 8. Validation results
- Revenue: BDT 22,684,603
- Production cost: BDT 16,305,470
- Profit: BDT 6,379,133
- Profit margin: 28.12098% (display as 28.12%)
- Average yield: 17.46267 kg/decimal (display as 17.46)
- Land: 40,298 decimals
