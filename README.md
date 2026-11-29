# Customer Lifecycle Intelligence — Streamlit Dashboard

Interactive analytics dashboard built for the project **Customer Lifecycle Intelligence Using Advanced Machine Learning**.

All datasets, models, thresholds, and exported CSV results generated in Google Colab remain completely unmodified and are loaded dynamically from their existing relative paths.

## Project Structure

- `app.py` — Main Streamlit entry point with sidebar navigation, Light/Dark theme switcher, Refresh Data button, and Data/Model health checks.
- `pages/` — Modular sections:
  - `overview.py` — Executive KPIs, temporal churn trends, top countries/products, and business insights.
  - `segmentation.py` — K-Means RFM clustering, cluster profiles, churn rates, and interactive RFM scatter.
  - `churn_prediction.py` — Saved Random Forest pipeline (`model/best_random_forest.pkl`) with saved `0.36` threshold, confusion matrix, ROC/PR curves, and risk table.
  - `survival_analysis.py` — Kaplan-Meier survival curves, Cox Proportional Hazards ratios, time-varying effects, and interval sensitivity.
  - `clv.py` — BG/NBD and Gamma-Gamma 90-day CLV forecasts, value segments, and actual vs predicted revenue.
  - `anomaly_detection.py` — Isolation Forest anomaly scores, 2D PCA projection, and purchasing pattern diagnostics.
  - `shap_explainability.py` — Global SHAP feature importance, summary impact plot, and per-customer TreeExplainer explanations.
- `utils/` — Centralized relative-path data loaders (`data_loader.py`), theme styling (`theme.py`), statistical/ML calculators (`metrics.py`), and Plotly charts (`charts.py`).
- `.streamlit/config.toml` — Hides duplicate default multipage sidebar navigation.

## Running the Dashboard

From the project root:

```bash
.\venv\Scripts\streamlit.exe run app.py
```

Or with the virtual environment activated:

```bash
streamlit run app.py
```

## Updating Outputs from Google Colab

1. Replace the exported CSV or `.pkl` files inside `data files/processed/`, `model/`, or `output/` using the same filenames and columns.
2. Click **Refresh Data** in the dashboard sidebar to clear cached data and reload the updated files.
