import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "images"


def generate_charts(df):

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # 1. Stock price trend
    plt.figure(figsize=(11, 5))

    plt.plot(
        df["Date"],
        df["Close"],
        label="Closing Price"
    )

    plt.title("Stock Price Trend")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        IMAGE_DIR / "stock_price_chart.png"
    )
    plt.close()

    # 2. Moving averages
    plt.figure(figsize=(11, 5))

    plt.plot(
        df["Date"], df["Close"],
        label="Close"
    )

    plt.plot(
        df["Date"], df["SMA_20"],
        label="SMA 20"
    )

    plt.plot(
        df["Date"], df["SMA_50"],
        label="SMA 50"
    )

    plt.plot(
        df["Date"], df["EMA_20"],
        label="EMA 20"
    )

    plt.title("Moving Average Analysis")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        IMAGE_DIR / "moving_average_chart.png"
    )
    plt.close()

    # 3. Daily return distribution
    plt.figure(figsize=(9, 5))

    sns.histplot(
        df["Daily_Return"].dropna(),
        bins=20,
        kde=True
    )

    plt.title("Daily Return Distribution")
    plt.xlabel("Daily Return (%)")
    plt.ylabel("Frequency")
    plt.tight_layout()

    plt.savefig(
        IMAGE_DIR / "return_distribution_chart.png"
    )
    plt.close()

    # 4. Rolling volatility
    rolling_volatility = (
        df["Daily_Return"].rolling(20).std()
        * (252 ** 0.5)
    )

    plt.figure(figsize=(11, 5))

    plt.plot(
        df["Date"],
        rolling_volatility,
        label="20-Day Annualized Volatility"
    )

    plt.title("Historical Stock Volatility")
    plt.xlabel("Date")
    plt.ylabel("Annualized Volatility (%)")
    plt.legend()
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        IMAGE_DIR / "volatility_chart.png"
    )
    plt.close()

    print("All charts generated successfully!")
  
