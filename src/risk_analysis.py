import numpy as np


def calculate_risk(df):

    returns = df["Daily_Return"].dropna()

    if returns.empty:
        raise ValueError(
            "Not enough data to calculate risk."
        )

    daily_volatility = returns.std()

    annual_volatility = (
        daily_volatility * np.sqrt(252)
    )

    summary = {
        "Highest_Price": df["High"].max(),
        "Lowest_Price": df["Low"].min(),
        "Average_Close": df["Close"].mean(),
        "Latest_Close": df["Close"].iloc[-1],
        "Average_Daily_Return": returns.mean(),
        "Daily_Volatility": daily_volatility,
        "Annualized_Volatility": annual_volatility,
        "Total_Trading_Days": len(df)
    }

    print("Risk analysis completed!")

    return summary
  
