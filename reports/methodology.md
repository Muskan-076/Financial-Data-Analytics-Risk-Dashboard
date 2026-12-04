# Methodology

## Data
The app requests historical adjusted closing prices from Yahoo Finance through `yfinance`. Data availability and ticker conventions are controlled by the provider.

## Data checks
Dates are converted to datetime, duplicate dates are removed, values are converted to numeric, non-positive prices are treated as invalid, fully empty columns are removed, and remaining gaps are forward-filled. Forward-filling is a simple teaching choice; production workflows should investigate missing observations.

## Daily returns
For adjusted close price P(t): `return(t) = P(t) / P(t-1) - 1`.

## Annualised volatility
`standard deviation(daily returns) × √252`. 252 is a conventional approximation for trading days per year. This describes variability in the selected historical sample.

## Historical 95% VaR
`VaR = - fifth percentile of daily returns`. The result is shown as a positive percentage loss threshold. It is not a worst-case loss and does not describe the size of losses beyond the threshold.

## Unusual movements
For each ticker, `z = (daily return - sample mean) / sample standard deviation`. The app flags observations with absolute z-score at or above the selected threshold. This is a simple screening rule, not a complete risk model.

## Limitations
This project does not model portfolios, correlations, liquidity, credit risk, stress scenarios, transaction costs, or regulatory capital. Historical results do not predict future performance.
