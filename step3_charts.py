import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "monthly_oil_rand.csv"
CHARTS_DIR = ROOT / "charts"

# The last complete month. October 2026 was only partly finished when the data
# was downloaded, so everything after this date is left out.
LAST_COMPLETE_MONTH = "2026-09-01"

# Charts are only shown on screen if you run:  python step3_charts.py --show
SHOW_CHARTS = "--show" in sys.argv

# Months worth pointing out on the time-series charts
COVID = ("COVID crash\n(Apr 2020)", pd.Timestamp("2020-04-01"))
MAR_2026 = ("Mar 2026 jump", pd.Timestamp("2026-03-01"))


def save_chart(fig, filename):
    """Save a chart to the charts folder, optionally show it, then close it."""
    fig.savefig(CHARTS_DIR / filename, dpi=150, bbox_inches="tight")
    if SHOW_CHARTS:
        plt.show()
    plt.close(fig)


def mark_event(ax, series, event, offset):
    """Add an arrow and label pointing at one month on a chart."""
    label, date = event
    ax.annotate(
        label,
        xy=(date, series.loc[date]),
        xytext=offset,
        textcoords="offset points",
        ha="center",
        fontsize=9,
        arrowprops=dict(arrowstyle="->", color="grey"),
    )


# 1. Load the file you saved in step 2
monthly = pd.read_csv(DATA_FILE, index_col=0, parse_dates=True)

# 2. Drop the partial month
monthly = monthly.loc[:LAST_COMPLETE_MONTH]

print(monthly.shape)
print(monthly.tail(3))

CHARTS_DIR.mkdir(exist_ok=True)

# 3. Chart 1: oil and rand over time, one above the other
fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
axes[0].plot(monthly.index, monthly["oil_usd"], color="black")
axes[0].set_title("Brent crude oil, monthly average")
axes[0].set_ylabel("USD per barrel")
mark_event(axes[0], monthly["oil_usd"], COVID, (-75, 14))
mark_event(axes[0], monthly["oil_usd"], MAR_2026, (-55, -10))
axes[1].plot(monthly.index, monthly["usd_zar"], color="green")
axes[1].set_title("US dollar to rand, monthly average")
axes[1].set_ylabel("Rand per US dollar")
axes[1].set_xlabel("Month")
mark_event(axes[1], monthly["usd_zar"], COVID, (65, -5))
for ax in axes:
    ax.grid(alpha=0.3)
fig.tight_layout()
save_chart(fig, "oil_and_rand.png")

# 4. How closely do the two move together?
print(monthly.corr())

# 5. Chart 2: scatter plot of oil against rand
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(monthly["oil_usd"], monthly["usd_zar"], alpha=0.6)
ax.set_xlabel("Oil price (USD per barrel)")
ax.set_ylabel("Rand per US dollar")
ax.set_title("Oil price vs rand exchange rate (monthly averages)")
ax.grid(alpha=0.3)
save_chart(fig, "oil_vs_rand_scatter.png")

# 6. The oil price in rand terms (closer to what South Africa actually pays)
monthly["oil_zar"] = monthly["oil_usd"] * monthly["usd_zar"]

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(monthly.index, monthly["oil_zar"], color="darkred")
ax.set_title("Brent crude oil in rand per barrel (monthly average)")
ax.set_ylabel("Rand per barrel")
ax.set_xlabel("Month")
ax.grid(alpha=0.3)
mark_event(ax, monthly["oil_zar"], COVID, (-75, 14))
mark_event(ax, monthly["oil_zar"], MAR_2026, (-50, 24))
save_chart(fig, "oil_in_rand.png")

# 7. Highest and lowest months
print("Highest oil month:", monthly["oil_usd"].idxmax(), monthly["oil_usd"].max())
print("Lowest oil month:", monthly["oil_usd"].idxmin(), monthly["oil_usd"].min())
print("Weakest rand month:", monthly["usd_zar"].idxmax(), monthly["usd_zar"].max())
