import yfinance as yf

# 1. Download daily Brent crude (BZ=F) and US dollar to rand (ZAR=X) from Yahoo Finance
data = yf.download(["BZ=F", "ZAR=X"], start="2016-01-01")
assert data is not None, "Download failed: no data came back from Yahoo Finance"

# 2. Look at what came back
print(data.head())
print(data.shape)
print(data.columns)
print(data.index.min())
print(data.index.max())
print(data.isna().sum())