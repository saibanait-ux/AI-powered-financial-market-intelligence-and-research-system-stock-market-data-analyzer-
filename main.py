from pathlib import Path

from src.data_collection import get_stock_data
from src.data_cleaning import clean_stock_data
from src.technical_indicators import calculate_indicators
from src.return_analysis import calculate_returns
from src.risk_analysis import calculate_risk
from src.visualization import generate_charts
from src.report_generation import generate_reports


# Project configuration

TICKER = "TCS.NS"

START_DATE = "2025-01-01"
END_DATE = "2025-12-30"

# Select csv or yfinance
DATA_SOURCE = "csv"


def main():

    print("\n================================")
    print("   STOCK MARKET DATA ANALYZER")
    print("================================\n")

    try:

        # Step 1: Collect data
        print("1. Collecting stock data...")

        raw_data = get_stock_data(
            ticker=TICKER,
            start=START_DATE,
            end=END_DATE,
            source=DATA_SOURCE
        )

        # Step 2: Clean data
        print("\n2. Cleaning stock data...")

        df = clean_stock_data(raw_data)

        # Step 3: Technical indicators
        print("\n3. Calculating moving averages...")

        df = calculate_indicators(df)

        # Step 4: Returns
        print("\n4. Calculating stock returns...")

        df = calculate_returns(df)

        # Step 5: Risk analysis
        print("\n5. Performing risk analysis...")

        summary = calculate_risk(df)

        # Step 6: Save data
        output_dir = (
            Path(__file__).resolve().parent / "outputs"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            output_dir / "stock_analysis.csv",
            index=False
        )

        # Step 7: Generate charts
        print("\n6. Generating charts...")

        generate_charts(df)

        # Step 8: Generate reports
        print("\n7. Generating reports...")

        generate_reports(df, summary)

        print("\n================================")
        print("   PROJECT EXECUTED SUCCESSFULLY")
        print("================================")

        print("\nGenerated folders:")
        print("outputs/")
        print("images/")
        print("reports/")

    except Exception as error:

        print("\nPROJECT ERROR:")
        print(error)


if __name__ == "__main__":
    main()
  
