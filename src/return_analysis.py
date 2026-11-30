def calculate_returns(df):

    df = df.copy()

    df["Daily_Return"] = (
        df["Close"].pct_change() * 100
    )

    df["Cumulative_Return"] = (
        (1 + df["Daily_Return"].fillna(0) / 100)
        .cumprod() - 1
    ) * 100

    print("Returns calculated!")

    return df
  
