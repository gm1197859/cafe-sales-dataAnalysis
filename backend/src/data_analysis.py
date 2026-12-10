"""KPI aggregation and chart generation from processed transactions."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def _records(s):
    return [{"label": str(k), "value": round(float(v), 2)} for k, v in s.items()]

def analyze(df: pd.DataFrame) -> dict:
    """Create dashboard-ready aggregates from a filtered or complete dataframe."""
    revenue = float(df.revenue.sum())
    result = {"kpis": {"total_revenue": round(revenue, 2), "total_transactions": int(len(df)), "total_quantity_sold": int(df.quantity.sum()), "average_transaction_value": round(revenue / len(df), 2) if len(df) else 0},
      "sales_trend": _records(df.groupby(df.transaction_date.dt.strftime("%Y-%m-%d")).revenue.sum().sort_index()),
      "monthly_sales": _records(df.groupby("month").revenue.sum().sort_index()),
      "weekday_sales": _records(df.groupby("weekday").revenue.sum().reindex(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], fill_value=0)),
      "product_quantity": _records(df.groupby("item").quantity.sum().sort_values(ascending=False)),
      "revenue_by_product": _records(df.groupby("item").revenue.sum().sort_values(ascending=False)),
      "payment_methods": _records(df.groupby("payment_method").revenue.sum().sort_values(ascending=False)),
      "location_sales": _records(df.groupby("location").revenue.sum().sort_values(ascending=False)),
      "filters": {"items": sorted(df.item.dropna().unique().tolist()), "payment_methods": sorted(df.payment_method.dropna().unique().tolist()), "locations": sorted(df.location.dropna().unique().tolist()), "date_min": df.transaction_date.min().strftime("%Y-%m-%d") if len(df) else None, "date_max": df.transaction_date.max().strftime("%Y-%m-%d") if len(df) else None}}
    return result

def save_charts(analysis: dict, out_dir: Path):
    """Save presentation-ready EDA charts derived from analysis JSON."""
    out_dir.mkdir(parents=True, exist_ok=True); sns.set_theme(style="whitegrid")
    charts = [("monthly_sales", "Monthly Revenue", "Revenue"), ("revenue_by_product", "Revenue by Product", "Revenue"), ("product_quantity", "Quantity Sold by Product", "Quantity"), ("location_sales", "Revenue by Location", "Revenue")]
    for key, title, ylabel in charts:
        x = analysis[key]; fig, ax = plt.subplots(figsize=(10, 5)); sns.barplot(x=[r['label'] for r in x], y=[r['value'] for r in x], ax=ax, color="#c77d3b")
        ax.set(title=title, xlabel="", ylabel=ylabel); ax.tick_params(axis="x", rotation=35); fig.tight_layout(); fig.savefig(out_dir / f"{key}.png", dpi=160); plt.close(fig)
