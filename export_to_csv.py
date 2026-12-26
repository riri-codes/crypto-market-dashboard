"""
export_to_csv.py
------------------
Exports market_data.db into a CSV file that Tableau Public (or Excel,
Google Sheets, etc.) can open directly.

Run any time with:
    python export_to_csv.py

Re-run this whenever you want Tableau to see fresh data, then hit
"Refresh" on the data source in Tableau.
"""

import sqlite3
import pandas as pd

DB_PATH = "market_data.db"
OUTPUT_CSV = "market_data.csv"


def main():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM prices ORDER BY timestamp", conn)
    conn.close()

    if df.empty:
        print("No data yet - run collector.py a few times first.")
        return

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Exported {len(df)} rows to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
