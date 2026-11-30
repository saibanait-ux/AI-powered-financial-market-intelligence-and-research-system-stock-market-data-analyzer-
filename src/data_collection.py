import pandas as pd
import yfinance as yf
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def get_stock_data(
    ticker="TCS.NS",
    start="2025-01-01",
    end="2025-12-30",
    source="csv"
):

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if source.lower() == "yfinance":

        try:
            print("Fetching data from Yahoo Finance...")

            df = yf.download(
                ticker,
                start=start,
                end=end,
                auto_adjust=True,
                progress=False
            )

            if not df.empty:

                if isinstance(df.columns, pd.MultiIndex):
                    df.columns = df.columns.get_level_values(0)

                df = df.reset_index()

                print("Online data loaded successfully!")
                return df

            print("Online data unavailable. Using CSV.")

        except Exception as error:
            print("Yahoo Finance error:", error)
            print("Using CSV fallback.")

    csv_path = DATA_DIR / "sample_stock_data.csv"

    if not csv_path.exists():
        raise FileNotFoundError(
            "Sample dataset not found. Run create_sample_data.py first."
        )

    print("Loading sample CSV data...")

    return pd.read_csv(csv_path)
  
