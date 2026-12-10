# Final Analysis Report

## Method
This report is intentionally data-driven. Run the processing pipeline before publishing results: it creates the cleaned data, KPI payload, EDA images, and `business_insights.md` from the actual source data.

## Data-quality approach
The pipeline profiles nulls, duplicate rows, sentinel values (`ERROR`, `UNKNOWN`, and `MISSING`), invalid numeric fields, invalid dates, and source-total mismatches. It retains a machine-readable audit in `dashboard_data.json`.

## Interpretation guide
Compare product revenue with units (high revenue does not necessarily mean high volume); assess payment and location revenue alongside the `Unspecified` category; and use daily/monthly/weekday plots to plan staffing and inventory. Recommendations must be based on generated figures, not on assumed patterns.

## Limitations
The data is transactional, not customer-level: it cannot measure loyalty, customer demographics, profitability, food cost, discounts, or visit frequency.
