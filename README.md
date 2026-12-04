# Financial Data Analytics & Risk Reporting Dashboard

A beginner-friendly project that downloads historical stock prices, validates data, calculates risk metrics, and displays results in an interactive Streamlit dashboard.

## Features
- Historical adjusted closing prices for user-selected tickers
- Basic data-quality checks: duplicate dates, missing values, invalid prices
- Daily percentage returns
- Annualised historical volatility
- Historical 95% daily Value at Risk (VaR)
- Unusual daily movements flagged using a z-score rule
- Interactive price, return, and exception views

## Run locally (Mac)
1. Install Python 3.10+ from https://www.python.org/downloads/
2. Open this folder in VS Code.
3. Open **Terminal → New Terminal**, then run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

The browser should open. If not, open the local URL printed in the terminal (usually `http://localhost:8501`).

On Windows, activate the environment with `.venv\\Scripts\\activate`.

## Suggested first test
Use the default tickers `AAPL, MSFT, GOOGL` and a one-year date range, then click **Load data & analyse**. Internet access is required to retrieve market data.

## Metric definitions
- Daily return = current adjusted close / previous adjusted close − 1.
- Annualised volatility = standard deviation of daily returns × √252.
- Historical 95% VaR = negative of the 5th percentile of daily returns, shown as a positive loss percentage.
- Unusual move = an observation whose absolute z-score is at least the selected threshold.

Read `reports/methodology.md` for assumptions and limitations.

## Findings — fill this after running
- Period analysed:
- Tickers analysed:
- Highest annualised volatility:
- Highest historical 95% daily VaR:
- One unusual movement investigated:
- What I learned:

## Push to GitHub
Create a public repository named `Financial-Data-Analytics-Risk-Dashboard`, then run these commands from this folder:

```bash
git init
git add .
git commit -m "Build financial risk analytics dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Financial-Data-Analytics-Risk-Dashboard.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Never upload passwords, API keys, or private data.

> Educational historical analysis only; not investment advice. This is a simplified learning model, not an institutional risk system.
