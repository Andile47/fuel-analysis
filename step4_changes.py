import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "monthly_oil_rand.csv"
CHARTS_DIR = ROOT / "charts"
CHARTS_DIR.mkdir(exist_ok=True)

# The last complete month (October 2026 was only partly finished)
LAST_COMPLETE_MONTH = "2026-09-01"

# Charts are only shown on screen if you run:  python step4_changes.py --show
SHOW_CHARTS = "--show" in sys.argv


def save_chart(fig, filename):
    """Save a chart to the charts folder, optionally show it, then close it."""
    fig.savefig(CHARTS_DIR / filename, dpi=150, bbox_inches="tight")
    if SHOW_CHARTS:
        plt.show()
    plt.close(fig)


# Load and drop the partial month, as before
monthly = pd.read_csv(DATA_FILE, index_col=0, parse_dates=True)
monthly = monthly.loc[:LAST_COMPLETE_MONTH]

# Monthly percentage change for each series
changes = monthly.pct_change().dropna() * 100
changes.columns = ["oil_change_pct", "rand_change_pct"]
print(changes.head())
print(changes.describe())

# Correlation of the changes
print(changes.corr())

# Biggest moves
print("Biggest oil fall:", changes["oil_change_pct"].idxmin(), changes["oil_change_pct"].min())
print("Biggest oil rise:", changes["oil_change_pct"].idxmax(), changes["oil_change_pct"].max())

# Scatter plot of changes, with the three most extreme months labelled
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(changes["oil_change_pct"], changes["rand_change_pct"], alpha=0.6)
ax.axhline(0, color="grey", linewidth=0.5)
ax.axvline(0, color="grey", linewidth=0.5)
labelled = {
    "Mar 2020": (pd.Timestamp("2020-03-01"), (12, 8)),
    "Apr 2020": (pd.Timestamp("2020-04-01"), (12, -14)),
    "Mar 2026": (pd.Timestamp("2026-03-01"), (-48, 8)),
}
for label, (date, offset) in labelled.items():
    ax.annotate(
        label,
        xy=(changes.loc[date, "oil_change_pct"], changes.loc[date, "rand_change_pct"]),
        xytext=offset,
        textcoords="offset points",
        fontsize=9,
        arrowprops=dict(arrowstyle="-", color="grey"),
    )
ax.set_xlabel("Oil price change in the month (%)")
ax.set_ylabel("Rand per dollar change in the month (%)")
ax.set_title("Monthly changes: oil vs rand")
ax.grid(alpha=0.3)
save_chart(fig, "changes_scatter.png")

# Rolling 24-month correlation (the first value needs 24 months of changes, so the line starts in 2018)
rolling = changes["oil_change_pct"].rolling(24).corr(changes["rand_change_pct"])
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(rolling.index, rolling, color="purple")
ax.axhline(0, color="grey", linewidth=0.5)
ax.set_ylabel("Correlation")
ax.set_xlabel("End of 24-month window")
ax.set_title("24-month rolling correlation of monthly changes")
ax.grid(alpha=0.3)
save_chart(fig, "rolling_correlation.png")
print(changes.loc["2020-03-01"])
print(changes.loc["2026-03-01"])

no2020 = changes[pd.DatetimeIndex(changes.index).year != 2020]
print(no2020.corr())

# 1. Remove only the two worst months of the crash
subset = changes.drop(pd.to_datetime(["2020-03-01", "2020-04-01"]))
print(subset.corr())

# 2. Only the period after 2020
after = changes[changes.index >= "2021-01-01"]
print(len(after))
print(after.corr())

# 3. Rank correlation, which is less affected by extreme months
print(changes.corr(method="spearman"))
