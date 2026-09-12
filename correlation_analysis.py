"""
correlation_analysis.py
------------------------
Analyzes how your tracked assets move together - e.g. does Bitcoin
correlate with tech stocks like NVDA/TSLA? Reads market_data.db and
prints a correlation matrix, plus saves a heatmap image.

Run with:
    python correlation_analysis.py

Needs at least a few dozen snapshots with overlapping timestamps across
assets to produce a meaningful result - the more data collected, the
more reliable the correlations become.
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DB_PATH = "market_data.db"
OUTPUT_IMAGE = "correlation_heatmap.png"


def load_data() -> pd.DataFrame:
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM prices", conn)
    conn.close()
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df


def build_correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Reshape so each asset is a column and each row is a snapshot time,
    then compute pairwise correlation of price movements (% change) rather
    than raw prices - % change correlation is the standard approach since
    raw prices can look 'correlated' just because both trend upward over
    time, which isn't a meaningful relationship."""
    pivot = df.pivot_table(index="timestamp", columns="symbol", values="price_usd")
    # Use % change, not raw price - this is what actually measures whether
    # two assets move together, rather than both just happening to rise.
    pct_change = pivot.pct_change().dropna(how="all")
    return pct_change.corr()


def main():
    df = load_data()
    if df.empty:
        print("No data yet - run collector.py a few times first.")
        return

    corr = build_correlation_matrix(df)

    print("=" * 60)
    print("ASSET CORRELATION MATRIX (based on % price change)")
    print("=" * 60)
    print(corr.round(2).to_string())
    print()

    # Highlight the strongest relationships (excluding self-correlation of 1.0)
    pairs = (
        corr.where(~corr.isna())
        .stack()
        .reset_index()
        .rename(columns={"level_0": "asset_a", "level_1": "asset_b", 0: "correlation"})
    )
    pairs = pairs[pairs["asset_a"] != pairs["asset_b"]]
    pairs["pair_key"] = pairs.apply(lambda r: tuple(sorted([r["asset_a"], r["asset_b"]])), axis=1)
    pairs = pairs.drop_duplicates("pair_key").drop(columns="pair_key")
    pairs = pairs.reindex(pairs["correlation"].abs().sort_values(ascending=False).index)

    print("Strongest relationships:")
    print(pairs.head(5).to_string(index=False, formatters={"correlation": "{:+.2f}".format}))

    # Save a heatmap image for the README / LinkedIn post
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, vmin=-1, vmax=1)
    plt.title("Asset Price Correlation")
    plt.tight_layout()
    plt.savefig(OUTPUT_IMAGE, dpi=150)
    print(f"\nHeatmap saved to {OUTPUT_IMAGE}")


if __name__ == "__main__":
    main()
