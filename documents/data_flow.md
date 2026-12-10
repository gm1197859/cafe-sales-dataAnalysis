# Data Flow

```text
Raw CSV
  ↓ load + inspect
Quality profile
  ↓ standardize + validate + audit
Cleaned transaction CSV
  ↓ calendar features + aggregation
Dashboard JSON / chart PNGs / insights report
  ↓ Flask API or local JSON
Interactive browser dashboard
```
