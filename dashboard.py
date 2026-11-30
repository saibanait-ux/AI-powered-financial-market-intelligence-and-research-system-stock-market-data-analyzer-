import streamlit as st
import matplotlib.pyplot as plt

from src.data_collection import get_stock_data
from src.data_cleaning import clean_stock_data
from src.technical_indicators import calculate_indicators
from src.return_analysis import calculate_returns
from src.risk_analysis import calculate_risk


st.set_page_config(
    page_title="Stock Market Analyzer",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Stock Market Data Analyzer")

st.write(
    "Analyze historical stock prices, "
    "returns, moving averages and risk."
)

ticker = st.sidebar.text_input(
    "Stock Symbol",
    value="TCS.NS"
)

source = st.sidebar.selectbox(
    "Data Source",
    ["csv", "yfinance"]
)

start = st.sidebar.text_input(
    "Start Date",
    "2025-01-01"
)

end = st.sidebar.text_input(
    "End Date",
    "2025-12-30"
)

if st.sidebar.button("Analyze Stock"):

    try:

        raw = get_stock_data(
            ticker=ticker,
            start=start,
            end=end,
            source=source
        )

        df = clean_stock_data(raw)
        df = calculate_indicators(df)
        df = calculate_returns(df)

        summary = calculate_risk(df)

        st.success("Analysis completed!")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Latest Price",
            f"{summary['Latest_Close']:.2f}"
        )

        col2.metric(
            "Highest Price",
            f"{summary['Highest_Price']:.2f}"
        )

        col3.metric(
            "Lowest Price",
            f"{summary['Lowest_Price']:.2f}"
        )

        col4.metric(
            "Annualized Volatility",
            f"{summary['Annualized_Volatility']:.2f}%"
        )

        st.subheader("Stock Price Trend")

        fig, ax = plt.subplots(figsize=(10, 4))

        ax.plot(df["Date"], df["Close"])

        ax.set_xlabel("Date")
        ax.set_ylabel("Closing Price")
        ax.grid(True)

        st.pyplot(fig)
        plt.close(fig)

        st.subheader("Moving Average Analysis")

        fig, ax = plt.subplots(figsize=(10, 4))

        ax.plot(df["Date"], df["Close"], label="Close")
        ax.plot(df["Date"], df["SMA_20"], label="SMA 20")
        ax.plot(df["Date"], df["SMA_50"], label="SMA 50")
        ax.plot(df["Date"], df["EMA_20"], label="EMA 20")

        ax.legend()
        ax.grid(True)

        st.pyplot(fig)
        plt.close(fig)

        st.subheader("Daily Returns")

        st.line_chart(
            df.set_index("Date")["Daily_Return"]
        )

        st.subheader("Stock Data Preview")

        st.dataframe(df.tail(20))

        st.download_button(
            "Download Stock Analysis CSV",
            data=df.to_csv(index=False),
            file_name="stock_analysis.csv",
            mime="text/csv"
        )

    except Exception as error:

        st.error(f"Analysis failed: {error}")
          
