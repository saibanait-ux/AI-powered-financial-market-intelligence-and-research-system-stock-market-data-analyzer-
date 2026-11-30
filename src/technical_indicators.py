def calculate_indicators(df):

    df = df.copy()

    df["SMA_20"] = (
        df["Close"].rolling(window=20).mean()
    )

    df["SMA_50"] = (
        df["Close"].rolling(window=50).mean()
    )

    df["EMA_20"] = (
        df["Close"].ewm(
            span=20,
            adjust=False
        ).mean()
    )

    print("Moving averages calculated!")

    return df
  
