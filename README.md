# large-cap-dcf-screen

A simple DCF valuation screen across 15 large-cap S&P 500 and Dow constituents.

## What it does

Pulls live financial data via yfinance, runs a 5-year discounted cash flow model, and outputs a three-scenario valuation (conservative, base, optimistic) for each ticker. Results are saved to a CSV.

## Tickers covered

MSFT, AAPL, NVDA, META, GOOGL, BRK-B, LLY, UNH, V, AMGN, AXP, HD, SHW, GS, JPM

**Excluded:** AMZN (suppressed base-year FCF), GOOG (GOOGL duplicate), TSLA and CAT (inputs unreliable for standard DCF).

**Flagged:** GS, JPM, AXP use net income as a FCF proxy. Treat those values directionally only.

## Results (May 2026)

| Ticker | Company | Price | Conservative | Base Value | Optimistic | Upside | WACC | Growth |
|--------|---------|-------|-------------|------------|------------|--------|------|--------|
| GS * | Goldman Sachs | $938 | $2,122 | $2,588 | $3,106 | +175.8% | 7.0% | 14.5% |
| BRK-B | Berkshire Hathaway | $470 | $999 | $1,219 | $1,462 | +159.3% | 7.1% | 4.4% |
| JPM * | JPMorgan Chase | $316 | $531 | $647 | $776 | +104.9% | 7.0% | 12.7% |
| AXP * | American Express | $322 | $394 | $480 | $576 | +49.0% | 8.5% | 11.6% |
| UNH | UnitedHealth | $368 | $326 | $397 | $477 | +7.9% | 7.0% | 3.0% |
| V | Visa | $320 | $249 | $303 | $364 | -5.3% | 8.1% | 16.0% |
| AMGN | Amgen | $331 | $209 | $255 | $306 | -23.1% | 7.0% | 5.8% |
| AAPL | Apple | $285 | $109 | $133 | $160 | -53.3% | 9.6% | 16.0% |
| META | Meta Platforms | $615 | $168 | $205 | $246 | -66.7% | 10.2% | 16.0% |
| SHW | Sherwin-Williams | $327 | $72 | $88 | $106 | -73.0% | 9.2% | 6.8% |
| HD | Home Depot | $323 | $71 | $87 | $104 | -73.2% | 8.4% | 3.0% |
| LLY | Eli Lilly | $991 | $213 | $260 | $312 | -73.7% | 7.2% | 16.0% |
| MSFT | Microsoft | $415 | $74 | $90 | $108 | -78.2% | 9.6% | 16.0% |
| GOOGL | Alphabet | $397 | $70 | $86 | $103 | -78.4% | 10.6% | 16.0% |
| NVDA | NVIDIA | $205 | $27 | $33 | $40 | -83.8% | 13.0% | 16.0% |

* GS, JPM, AXP use net income as FCF proxy. Treat those values directionally only.

## Assumptions

- Risk-free rate: 10Y Treasury (live via yfinance)
- Equity risk premium: 5.0%
- Terminal growth: 2.5%
- Projection period: 5 years
- FCF: 3-year trailing average
- Growth: revenue CAGR, capped 3% to 14%
- WACC: CAPM-based, bounded 7% to 13%
- Scenarios: conservative (g-3%, WACC+1%), base, optimistic (g+2%, WACC-1%)

## Usage

```bash
pip install yfinance pandas
python dcf_model.py
```

Outputs `dcf_results.csv` with conservative, base, and optimistic intrinsic values per share alongside upside/downside vs. current price.

## Limitations

This is a screening tool, not a buy/sell signal generator. A standard DCF cannot capture long-duration growth optionality, platform moat value, or speculative premiums, all of which are priced into several names in this universe. Use the output to understand what assumptions are embedded in current prices, not as a standalone valuation.

For educational purposes only. Not investment advice.
