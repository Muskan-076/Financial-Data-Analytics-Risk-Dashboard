import numpy as np
import pandas as pd

def clean_prices(prices):
    if prices is None or prices.empty:
        raise ValueError("No price data returned. Check tickers, dates, or internet connection.")
    df = prices.copy()
    df.index = pd.to_datetime(df.index)
    df = df[~df.index.duplicated(keep="last")].sort_index()
    df = df.apply(pd.to_numeric, errors="coerce")
    df = df.where(df > 0).dropna(axis=1, how="all").ffill().dropna(how="all")
    if df.empty or df.shape[1] == 0:
        raise ValueError("No valid positive prices remain after cleaning.")
    return df

def calculate_daily_returns(prices):
    return prices.pct_change(fill_method=None).dropna(how="all")

def calculate_risk_metrics(returns):
    rows = []
    for ticker in returns.columns:
        s = returns[ticker].dropna()
        if s.empty:
            continue
        rows.append({
            "Ticker": ticker,
            "Observations": int(s.count()),
            "Mean daily return (%)": s.mean() * 100,
            "Annualised volatility (%)": s.std(ddof=1) * np.sqrt(252) * 100,
            "Historical 95% VaR (%)": max(0.0, -s.quantile(0.05) * 100),
            "Worst daily return (%)": s.min() * 100,
            "Best daily return (%)": s.max() * 100,
        })
    return pd.DataFrame(rows).set_index("Ticker") if rows else pd.DataFrame()

def find_unusual_moves(returns, threshold=2.5):
    rows = []
    for ticker in returns.columns:
        s = returns[ticker].dropna()
        sd = s.std(ddof=1)
        if pd.isna(sd) or sd == 0:
            continue
        z = (s - s.mean()) / sd
        for dt, value in s[z.abs() >= threshold].items():
            rows.append({"Date": dt, "Ticker": ticker,
                         "Daily return (%)": value * 100,
                         "Z-score": z.loc[dt],
                         "Direction": "Down" if value < 0 else "Up"})
    return pd.DataFrame(rows, columns=["Date", "Ticker", "Daily return (%)", "Z-score", "Direction"]).sort_values("Date", ascending=False) if rows else pd.DataFrame(columns=["Date", "Ticker", "Daily return (%)", "Z-score", "Direction"])
