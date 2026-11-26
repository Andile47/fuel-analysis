from pathlib import Path

import pandas as pd
import yfinance as yf

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "monthly_oil_rand.csv"

# WARNING: this script downloads fresh data and overwrites the CSV in data/,
# so the numbers can differ from the ones in the README.
data = yf.download(["BZ=F", "ZAR=X"], start="2016-01-01")
assert data is not None, "Download failed: no data came back from Yahoo Finance"

# 2. Keep only the closing prices and give the columns clear names
close = pd.DataFrame(data["Close"])
close = close.rename(columns={"BZ=F": "oil_usd", "ZAR=X": "usd_zar"})
print(close.head())

# 3. Look at the days where oil has no price
print(close[close["oil_usd"].isna()].head(10))

# 4. Fill gaps by copying the previous day's price forward
close = close.ffill()
print(close.isna().sum())      # what is still missing?

# 5. Remove any rows that are still missing
close = close.dropna()
print(close.isna().sum())      # should now be all zeros

# 6. Convert daily prices to monthly averages
monthly = close.resample("MS").mean()
print(monthly.head())
print(monthly.shape)

# 7. Save the result
DATA_FILE.parent.mkdir(exist_ok=True)
monthly.to_csv(DATA_FILE)
print("Saved!")