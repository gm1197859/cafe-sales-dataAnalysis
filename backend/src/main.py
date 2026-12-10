"""Run the full Cafe Sales Analytics processing pipeline."""
import json
from pathlib import Path
from data_loading import load_raw_data
from data_inspection import inspect_data
from data_cleaning import clean_data
from data_transformation import transform_data
from data_analysis import analyze, save_charts

ROOT = Path(__file__).resolve().parents[1]; PROJECT = ROOT.parent
def main():
    raw = load_raw_data(); inspection = inspect_data(raw); clean, audit = clean_data(raw); processed = transform_data(clean)
    processed.to_csv(ROOT / "data" / "processed" / "cafe_sales_cleaned.csv", index=False)
    analysis = analyze(processed); payload = {"analysis": analysis, "data_quality": audit, "inspection": inspection}
    (ROOT / "data" / "processed" / "dashboard_data.json").write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    (PROJECT / "frontend" / "assets" / "dashboard_data.json").write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    save_charts(analysis, PROJECT / "reports" / "visualizations")
    (PROJECT / "reports" / "business_insights.md").write_text(insights(analysis, audit), encoding="utf-8")
    print(json.dumps(analysis["kpis"], indent=2))
def insights(a, q):
    top = a['revenue_by_product'][0] if a['revenue_by_product'] else {'label':'N/A','value':0}; loc = a['location_sales'][0] if a['location_sales'] else {'label':'N/A','value':0}
    return f"# Business Insights\n\nGenerated from the processed dataset.\n\n- Revenue: {a['kpis']['total_revenue']:.2f}; transactions: {a['kpis']['total_transactions']}; units: {a['kpis']['total_quantity_sold']}.\n- Top revenue product: {top['label']} ({top['value']:.2f}).\n- Leading location: {loc['label']} ({loc['value']:.2f}).\n- Quality audit: {q['duplicate_rows_removed']} duplicate and {q['invalid_rows_removed']} invalid records removed; {q['total_spent_mismatches']} reported totals differed from quantity × price.\n"
if __name__ == '__main__': main()
