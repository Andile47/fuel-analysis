from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "monthly_oil_rand.csv"
CHARTS_DIR = ROOT / "charts"

# The last complete month. October 2026 was only partly finished when the data
# was downloaded, so everything after this date is left out.
LAST_COMPLETE_MONTH = "2026-09-01"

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
axes[0].set_title("Brent crude oil, monthly average (USD per barrel)")
axes[1].plot(monthly.index, monthly["usd_zar"], color="green")
axes[1].set_title("US dollar to rand, monthly average")
plt.tight_layout()
plt.savefig(CHARTS_DIR / "oil_and_rand.png")
plt.show()

# 4. How closely do the two move together?
print(monthly.corr())

# 5. Chart 2: scatter plot of oil against rand
plt.figure(figsize=(7, 5))
plt.scatter(monthly["oil_usd"], monthly["usd_zar"], alpha=0.6)
plt.xlabel("Oil price (USD per barrel)")
plt.ylabel("Rand per US dollar")
plt.title("Oil price vs rand exchange rate")
plt.savefig(CHARTS_DIR / "oil_vs_rand_scatter.png")
plt.show()

# 6. The oil price in rand terms (closer to what South Africa actually pays)
monthly["oil_zar"] = monthly["oil_usd"] * monthly["usd_zar"]

plt.figure(figsize=(10, 4))
plt.plot(monthly.index, monthly["oil_zar"], color="darkred")
plt.title("Brent crude oil in rand per barrel (monthly average)")
plt.savefig(CHARTS_DIR / "oil_in_rand.png")
plt.show()

# 7. Highest and lowest months
print("Highest oil month:", monthly["oil_usd"].idxmax(), monthly["oil_usd"].max())
print("Lowest oil month:", monthly["oil_usd"].idxmin(), monthly["oil_usd"].min())
print("Weakest rand month:", monthly["usd_zar"].idxmax(), monthly["usd_zar"].max())