"""
DCF Model - Large Cap Stocks (S&P 500 + Dow)
Pulls live data from yfinance, runs a simple 3-scenario DCF.

Excluded: AMZN (FCF too suppressed), GOOG (duplicate of GOOGL),
          TSLA (FCF too small/noisy), CAT (16% growth wrong for industrials)
Note: GS, JPM, AXP use net income instead of FCF - treat as rough only
"""

import yfinance as yf
import pandas as pd

RF = 0.0436   # 10Y Treasury
ERP = 0.05
T_GROWTH = 0.025

TICKERS = [
    ("MSFT", "Microsoft"),   ("AAPL", "Apple"),       ("NVDA", "NVIDIA"),
    ("META", "Meta"),        ("GOOGL", "Alphabet"),   ("BRK-B", "Berkshire"),
    ("LLY",  "Eli Lilly"),   ("UNH",  "UnitedHealth"),("V",    "Visa"),
    ("AMGN", "Amgen"),       ("AXP",  "Am. Express"), ("HD",   "Home Depot"),
    ("SHW",  "Sherwin-Wms"), ("GS",   "Goldman"),     ("JPM",  "JPMorgan"),
]
FINANCIALS = {"GS", "JPM", "AXP"}


def get_fcf(tkr):
    """3-year average FCF; falls back to net income for banks."""
    for stmt, rows in [(tkr.cashflow, ["Free Cash Flow", "Operating Cash Flow"]),
                       (tkr.financials, ["Net Income", "Net Income Common Stockholders"])]:
        for r in rows:
            if r in stmt.index:
                vals = [float(v) for v in stmt.loc[r].dropna()[:3] if float(v) > 0]
                if vals:
                    src = "net_income" if "Income" in r else "fcf"
                    return sum(vals) / len(vals), src
    return None, None


def get_inputs(ticker):
    t = yf.Ticker(ticker)
    info = t.info
    price  = float(info.get("currentPrice") or info.get("regularMarketPrice") or 0)
    shares = float(info.get("sharesOutstanding") or 0)
    beta   = min(max(float(info.get("beta") or 1.0), 0.5), 2.5)
    wacc   = min(max(RF + beta * ERP, 0.07), 0.13)
    fcf, src = get_fcf(t)

    # revenue CAGR clamped to 3-14%
    growth = 0.05
    fin = t.financials
    for r in ["Total Revenue", "Operating Revenue"]:
        if r in fin.index:
            rev = [float(v) for v in fin.loc[r].dropna() if float(v) > 0]
            if len(rev) >= 2:
                growth = min(max((rev[0]/rev[min(3,len(rev)-1)])**(1/min(3,len(rev)-1))-1, 0.03), 0.14)
                break

    return price, shares, wacc, growth, fcf, src


def dcf(fcf, g, wacc, shares, scenario="base"):
    shifts = {"conservative": (-0.03, +0.01, -0.005),
              "base":         (0,      0,      0),
              "optimistic":   (+0.02, -0.01, +0.005)}
    dg, dw, dt = shifts[scenario]
    g    = min(max(g + dg, 0.03), 0.14)
    wacc = min(max(wacc + dw, 0.07), 0.13)
    tg   = min(max(T_GROWTH + dt, 0.01), 0.03)

    cf, pv = fcf, 0
    for yr in range(1, 6):
        cf *= (1 + g)
        pv += cf / (1 + wacc)**yr
    tv = cf * (1 + tg) / (wacc - tg) / (1 + wacc)**5
    return round((pv + tv) / shares, 2)


rows = []
for ticker, name in TICKERS:
    price, shares, wacc, g, fcf, src = get_inputs(ticker)
    if not all([price, shares, fcf]):
        print(f"Skipping {ticker} - missing data")
        continue
    base = dcf(fcf, g, wacc, shares)
    rows.append({
        "ticker": ticker, "company": name,
        "price": price,
        "conservative": dcf(fcf, g, wacc, shares, "conservative"),
        "base": base,
        "optimistic": dcf(fcf, g, wacc, shares, "optimistic"),
        "upside_%": round((base/price - 1)*100, 1),
        "wacc_%": round(wacc*100, 1),
        "growth_%": round(g*100, 1),
        "fcf_source": src,
        "note": "fin_proxy" if ticker in FINANCIALS else "",
    })

df = pd.DataFrame(rows).sort_values("upside_%", ascending=False)
df.to_csv("dcf_results.csv", index=False)
print(df[["ticker","price","base","upside_%","note"]].to_string(index=False))
