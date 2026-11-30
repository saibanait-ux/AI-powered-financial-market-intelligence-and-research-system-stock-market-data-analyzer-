
# 📈 Stock Market Data Analyzer

A Python-based financial data analysis project that analyzes historical stock prices, calculates technical indicators, measures returns and volatility, and generates visual reports.

## 📌 Project Overview

The Stock Market Data Analyzer automates historical stock market analysis using Python.

It collects stock data through Yahoo Finance or CSV files, processes the data, calculates moving averages, analyzes daily returns, measures historical volatility, and generates charts and reports.

## 🎯 Problem Statement

Manual stock market analysis can be time-consuming and requires multiple calculations.

This project automates:
- Historical stock price analysis.
- Market trend analysis.
- Moving average calculations.
- Daily return calculations.
- Volatility measurement.
- Financial chart generation.
- Automated report generation.

## 🏢 Industry Relevance

The project demonstrates concepts used in:
- Financial services.
- Investment research.
- FinTech.
- Portfolio analysis.
- Financial data analytics.
- Business intelligence.

## ✨ Features

- Yahoo Finance historical data collection.
- CSV fallback for offline analysis.
- Data cleaning and preprocessing.
- Highest and lowest price analysis.
- SMA 20 and SMA 50.
- EMA 20.
- Daily and cumulative returns.
- Historical volatility analysis.
- Stock price trend visualization.
- Moving average visualization.
- Return distribution chart.
- Automated CSV and text reports.
- Optional Streamlit dashboard.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing |
| NumPy | Numerical calculations |
| Matplotlib | Visualization |
| Seaborn | Statistical charts |
| yfinance | Stock data |
| Streamlit | Optional dashboard |
| GitHub | Version control |

## 📂 Folder Structure

```text
Stock-Market-Data-Analyzer/
├── data/
├── src/
├── outputs/
├── images/
├── reports/
├── screenshots/
├── create_sample_data.py
├── main.py
├── dashboard.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

First generate the sample dataset:

```bash
python create_sample_data.py
```

Then run:

```bash
python main.py
```

For Yahoo Finance, change DATA_SOURCE to "yfinance" in main.py.

For the optional dashboard:

```bash
streamlit run dashboard.py
```

## 📊 Analysis Performed

1. Stock price movement.
2. Highest and lowest prices.
3. Simple Moving Average.
4. Exponential Moving Average.
5. Daily returns.
6. Cumulative returns.
7. Historical volatility.
8. Financial visualizations.
9. Automated insights report.


## 🎓 Learning Outcomes

- Python programming and modular development.
- Pandas and NumPy.
- Financial data analysis.
- Data cleaning and preprocessing.
- Technical indicators.
- Return and volatility calculations.
- Data visualization.
- Automated report generation.
- GitHub version control.

## 🔮 Future Improvements

- RSI and MACD indicators.
- Strategy backtesting.
- Portfolio performance analysis.
- Interactive dashboards.
- Database integration.
- FastAPI backend.
- Automated stock alerts.

## ⚠️ Disclaimer

This project is developed strictly for educational and learning purposes.

Sample data may contain simulated stock prices. Historical market analysis does not guarantee future performance.

This application does not provide professional investment recommendations or guaranteed trading signals. It is not financial advice.

## 👨‍💻 Project Status

Completed as a student Python and financial data analytics project.

**Built with Python | Data Analysis | Financial Analytics**
