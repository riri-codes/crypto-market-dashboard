# Live Stock and Cryptocurrency Analysis

Collects stock and crypto prices, stores them in SQLite, and analyses
how the assets move together.

## Features
- Price collection over time (`collector.py`)
- Streamlit dashboard (`dashboard.py`)
- Correlation matrix and heatmap of percentage price changes
  (`correlation_analysis.py`)
- CSV export for Tableau or Excel (`export_to_csv.py`)

## Tools
Python, Pandas, SQLite, Streamlit, Matplotlib, Seaborn

## How to run
```
pip install -r requirements.txt
python3 collector.py
python3 -m streamlit run dashboard.py
python3 correlation_analysis.py
python3 export_to_csv.py
```
Run the collector several times before the analysis, so there is enough data.

## Correlation heatmap
![Correlation heatmap](correlation_heatmap.png)