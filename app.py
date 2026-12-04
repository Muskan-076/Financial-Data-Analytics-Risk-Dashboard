from datetime import date, timedelta
import pandas as pd
import plotly.express as px
import streamlit as st
import yfinance as yf
from src.risk_metrics import clean_prices, calculate_daily_returns, calculate_risk_metrics, find_unusual_moves

st.set_page_config(page_title="Financial Risk Analytics", page_icon="📊", layout="wide")
st.title("📊 Financial Data Analytics & Risk Reporting")
st.caption("Historical market-data analysis | Educational project — not investment advice")

with st.sidebar:
    st.header("Analysis settings")
    ticker_text = st.text_input("Tickers (comma-separated)", "AAPL, MSFT, GOOGL")
    end_date = st.date_input("End date", date.today())
    start_date = st.date_input("Start date", end_date - timedelta(days=365))
    threshold = st.slider("Unusual-move z-score threshold", 1.5, 4.0, 2.5, 0.1)
    run = st.button("Load data & analyse", type="primary", use_container_width=True)

if run:
    tickers = list(dict.fromkeys(x.strip().upper() for x in ticker_text.split(",") if x.strip()))
    if not tickers:
        st.error("Enter at least one ticker.")
        st.stop()
    if start_date >= end_date:
        st.error("Start date must be earlier than end date.")
        st.stop()
    try:
        with st.spinner("Downloading and validating historical prices..."):
            raw = yf.download(tickers=tickers, start=start_date.isoformat(),
                              end=(end_date + timedelta(days=1)).isoformat(),
                              auto_adjust=True, progress=False, group_by="column")
            if raw.empty:
                raise ValueError("No data returned. Check ticker symbols and dates.")
            if isinstance(raw.columns, pd.MultiIndex):
                if "Close" in raw.columns.get_level_values(0):
                    prices = raw["Close"]
                elif "Close" in raw.columns.get_level_values(-1):
                    prices = raw.xs("Close", axis=1, level=-1)
                else:
                    raise ValueError("Closing prices were not found in downloaded data.")
            else:
                if "Close" not in raw.columns:
                    raise ValueError("Closing prices were not found in downloaded data.")
                prices = raw[["Close"]].rename(columns={"Close": tickers[0]})
            if isinstance(prices, pd.Series):
                prices = prices.to_frame(name=tickers[0])
            prices = clean_prices(prices)
            returns = calculate_daily_returns(prices)
            if returns.empty:
                raise ValueError("Not enough observations to calculate returns.")
            st.session_state.analysis = {"prices": prices, "returns": returns}
    except Exception as exc:
        st.error(f"Analysis could not be completed: {exc}")
        st.stop()

if "analysis" not in st.session_state:
    st.info("Choose tickers and dates in the sidebar, then click **Load data & analyse**.")
    st.markdown("The dashboard calculates daily returns, annualised volatility, historical 95% VaR, and unusual daily movements.")
    st.stop()

prices = st.session_state.analysis["prices"]
returns = st.session_state.analysis["returns"]
metrics = calculate_risk_metrics(returns)
exceptions = find_unusual_moves(returns, threshold)

a, b, c = st.columns(3)
a.metric("Tickers analysed", len(prices.columns))
b.metric("Trading days", len(prices))
c.metric("Unusual moves flagged", len(exceptions))

st.subheader("Risk metrics summary")
st.dataframe(metrics.style.format("{:.2f}"), use_container_width=True)

t1, t2, t3 = st.tabs(["Price trends", "Daily returns", "Exceptions"])
with t1:
    p = prices.rename_axis("Date").reset_index().melt(id_vars="Date", var_name="Ticker", value_name="Adjusted close")
    st.plotly_chart(px.line(p, x="Date", y="Adjusted close", color="Ticker"), use_container_width=True)
with t2:
    r = (returns * 100).rename_axis("Date").reset_index().melt(id_vars="Date", var_name="Ticker", value_name="Daily return (%)")
    st.plotly_chart(px.line(r, x="Date", y="Daily return (%)", color="Ticker"), use_container_width=True)
with t3:
    st.write(f"Moves are flagged when absolute z-score ≥ {threshold:.1f}.")
    if exceptions.empty:
        st.info("No moves met this threshold in the selected sample.")
    else:
        st.dataframe(exceptions.style.format({"Daily return (%)": "{:.2f}", "Z-score": "{:.2f}"}), use_container_width=True)

st.divider()
st.subheader("Interpretation & limitations")
st.markdown("""
- Higher historical volatility means returns varied more during the selected period.
- Historical VaR is a percentile-based threshold, not a guaranteed loss limit or worst-case loss.
- A flagged move should be investigated; it is not automatically a data error.
- Results depend on selected assets, dates, data quality, and market conditions.
- Historical observations do not guarantee future outcomes.
""")
st.caption("Data source: Yahoo Finance through yfinance. Verify data before relying on it.")
