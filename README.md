# portfolio-risk-engine

Computes Value-at-Risk (VaR) on a portfolio from market data. This first
increment loads a daily price series, converts it to log returns, and reports
the 1-day historical (non-parametric) VaR end to end.

## Run

```bash
# (optional) refresh the sample data — ~2 years of daily SPY closes
python scripts/fetch_sample.py

# load -> log returns -> 95% and 99% historical VaR
python examples/run.py

# tests
pytest
```

A small `data/sample.csv` is committed so the example runs without fetching
anything.

## Conventions

- **Returns are log returns:** `r_t = ln(P_t / P_{t-1})`.
- **VaR sign convention:** losses are negative returns; VaR is reported as a
  **positive** number equal to the loss not exceeded with probability `c`.
  Historical VaR at confidence `c` is `-numpy.percentile(returns, (1 - c) * 100)`.
