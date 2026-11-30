import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

dates = pd.bdate_range(
    start="2025-01-01",
    periods=100
)

returns = np.random.normal(
    loc=0.001,
    scale=0.015,
    size=len(dates)
)

close_prices = 1000 * np.cumprod(1 + returns)

open_prices = close_prices * (
    1 + np.random.normal(0, 0.004, len(dates))
)

high_prices = (
    np.maximum(open_prices, close_prices) * 1.01
)

low_prices = (
    np.minimum(open_prices, close_prices) * 0.99
)

volume = np.random.randint(
    100000, 500000, len(dates)
)

df = pd.DataFrame({
    "Date": dates,
    "Open": open_prices,
    "High": high_prices,
    "Low": low_prices,
    "Close": close_prices,
    "Volume": volume
})

file_path = DATA_DIR / "sample_stock_data.csv"

df.to_csv(file_path, index=False)

print("Sample stock dataset created!")
print("Total records:", len(df))
print("\nDataset preview:")
print(df.head())
