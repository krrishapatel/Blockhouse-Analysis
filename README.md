# Blockhouse Order Book Analysis

My work trial task for Blockhouse. It has two parts: model the temporary market impact function g_t(x) from real order book data, and set up the optimization problem for splitting a large order across a trading day to minimize total impact.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)

## Results

I simulated market orders of 100 to 5,000 shares against 5,000 order book snapshots per ticker, walking the book to get the average fill price and slippage, then fit linear and power law models to slippage vs. order size.

| Ticker | Linear R² | Power Law R² | Best Model |
|--------|-----------|--------------|------------|
| CRWV | 0.421 | 0.850 | Power Law |
| FROG | 0.395 | 0.852 | Power Law |
| SOUN | 0.994 | 0.858 | Linear |

- Power law fits CRWV and FROG much better than linear.
- SOUN is close to linear.
- Where power law wins, impact grows sub-linearly with order size: doubling the order less than doubles the slippage.

`blockhouse_analysis_writeup.md` has the square root fits, the fitted exponents, and the full writeup.

## Optimal execution

```
minimize Σᵢ₌₁ᴺ g_tᵢ(xᵢ)
subject to Σᵢ₌₁ᴺ xᵢ = S
           xᵢ ≥ 0 for all i
```

- S = total shares to execute
- N = number of trading periods
- g_t(x) = temporary impact function at time t
- xᵢ = shares to execute in period i

How to solve it depends on the impact model:

1. Linear impact: closed form via Lagrange multipliers
2. Power law impact: numerical optimization (convex only when γ ≥ 1)
3. General time-varying impact: dynamic programming

## Data

Order book snapshots for three tickers: CRWV (56.6 MB), FROG (18.1 MB) and SOUN (148.7 MB). Each snapshot has bid and ask prices and sizes for up to 10 levels, with timestamps across the trading day. The raw data is not in this repo. The scripts expect CSVs under `extracted_data/<TICKER>/`.

## Files

```
final_analysis.py               # main analysis: impact fits + execution framework
blockhouse_analysis.py          # longer version with plots
simple_analysis.py              # stripped-down version
demo.py                         # demo runner
CRWV_impact_analysis.png        # impact plots per ticker
FROG_impact_analysis.png
SOUN_impact_analysis.png
blockhouse_analysis_writeup.md  # writeup
FINAL_SUMMARY.md                # summary of results
requirements.txt
```

## Run it

```bash
python3 -m venv blockhouse_env
source blockhouse_env/bin/activate  # On Windows: blockhouse_env\Scripts\activate

pip install -r requirements.txt

python final_analysis.py
```

Needs Python 3.8+ and pandas, numpy, scipy, matplotlib and seaborn. 4GB+ of RAM is recommended for the full datasets.
