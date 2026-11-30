from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "outputs"
REPORT_DIR = BASE_DIR / "reports"


def generate_reports(df, summary):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # Complete stock analysis
    df.to_csv(
        OUTPUT_DIR / "stock_analysis.csv",
        index=False
    )

    # Returns report
    df[
        [
            "Date",
            "Close",
            "Daily_Return",
            "Cumulative_Return"
        ]
    ].to_csv(
        OUTPUT_DIR / "return_analysis.csv",
        index=False
    )

    # Risk summary
    pd.DataFrame(
        [summary]
    ).to_csv(
        OUTPUT_DIR / "risk_summary.csv",
        index=False
    )

    first_price = df["Close"].iloc[0]
    last_price = df["Close"].iloc[-1]

    total_return = (
        (last_price / first_price) - 1
    ) * 100

    if last_price > first_price:
        trend = "Upward"
    elif last_price < first_price:
        trend = "Downward"
    else:
        trend = "Sideways"

    report = f"""
========================================
       STOCK MARKET DATA ANALYZER
          FINAL INSIGHTS REPORT
========================================

Total Trading Days: {summary['Total_Trading_Days']}

Highest Price: {summary['Highest_Price']:.2f}
Lowest Price: {summary['Lowest_Price']:.2f}

Average Closing Price: {summary['Average_Close']:.2f}
Latest Closing Price: {summary['Latest_Close']:.2f}

Average Daily Return:
{summary['Average_Daily_Return']:.2f}%

Total Period Return:
{total_return:.2f}%

Daily Volatility:
{summary['Daily_Volatility']:.2f}%

Annualized Volatility:
{summary['Annualized_Volatility']:.2f}%

Historical Trend: {trend}

========================================
           ANALYSIS COMPLETED
========================================

Disclaimer:
This project is for educational purposes only.
It does not provide financial advice.
"""

    report_path = (
        REPORT_DIR / "final_insights_report.txt"
    )

    with open(
        report_path, "w", encoding="utf-8"
    ) as file:

        file.write(report)

    print("All reports generated successfully!")
    print(report)
  
