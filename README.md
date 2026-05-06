# large-cap-dcf-screen

A simple DCF valuation screen across 15 large-cap S&P 500 and Dow constituents.

## What it does

Pulls live financial data via yfinance, runs a 5-year discounted cash flow model, and outputs a three-scenario valuation (conservative, base, optimistic) for each ticker. Results are saved to a CSV.

## Tickers covered

MSFT, AAPL, NVDA, META, GOOGL, BRK-B, LLY, UNH, V, AMGN, AXP, HD, SHW, GS, JPM

**Excluded:** AMZN (suppressed base-year FCF), GOOG (GOOGL duplicate), TSLA and CAT (inputs unreliable for standard DCF).

**Flagged:** GS, JPM, AXP use net income as a FCF proxy — treat those values directionally only.

## Assumptions

- Risk-free rate: 10Y Treasury (live via yfinance)
- Equity risk premium: 5.0%
- Terminal growth: 2.5%
- Projection period: 5 years
- FCF: 3-year trailing average
- Growth: revenue CAGR, capped 3%–14%
- WACC: CAPM-based, bounded 7%–13%

## Usage

```bash
pip install yfinance pandas
python dcf_model.py
```

Outputs `dcf_results.csv` with conservative, base, and optimistic intrinsic values per share alongside upside/downside vs. current price.

## Limitations

This is a screening tool, not a buy/sell signal generator. A standard DCF cannot capture long-duration growth optionality, platform moat value, or speculative premiums — all of which are priced into several names in this universe. Use the output to understand what assumptions are embedded in current prices, not as a standalone valuation.

For educational purposes only. Not investment advice.
