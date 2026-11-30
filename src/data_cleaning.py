import pandas as pd


def clean_stock_data(df):

    print("Cleaning stock market data...")

    df = df.copy()

    df.columns = [
        str(col).strip().title()
        for col in df.columns
    ]

    if "Date" not in df.columns:
        df = df.reset_index()
        df.columns = [
            str(col).strip().title()
            for col in df.columns
        ]

    required = [
        "Date", "Open", "High",
        "Low", "Close", "Volume"
    ]

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            "Missing columns: " + str(missing)
        )

    df["Date"] = pd.to_datetime(
        df["Date"], errors="coerce"
    )

    numeric_columns = [
        "Open", "High", "Low",
        "Close", "Volume"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    df = df.dropna(
        subset=[
            "Date", "Open", "High",
            "Low", "Close"
        ]
    )

    df = df.drop_duplicates(subset=["Date"])

    df = df[
        (df["Open"] > 0) &
        (df["High"] > 0) &
        (df["Low"] > 0) &
        (df["Close"] > 0) &
        (df["High"] >= df["Low"])
    ]

    df["Volume"] = df["Volume"].fillna(0)

    df = df.sort_values("Date")
    df = df.reset_index(drop=True)

    if df.empty:
        raise ValueError("No valid stock records found.")

    print("Data cleaning completed!")

    return df
  
