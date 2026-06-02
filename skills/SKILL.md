
name: portfolio-risk-engine
description: Conventions and ordered build roadmap for the portfolio-risk-engine repo, a VaR/ES market-risk engine. Use whenever adding a feature, writing tests, or refactoring in this codebase so structure, risk-math conventions, and extension patterns stay consistent.
---
 
# Portfolio Risk Engine — repo conventions
 
Computes Value-at-Risk (VaR) and Expected Shortfall (ES) on a portfolio from market data. Build as thin vertical slices, never horizontal layers: every change must leave the repo producing a real risk number end to end and `pytest` green.
 
## Stack & constraints
- Python 3.11+. Dependencies limited to `numpy`, `pandas`, `pytest`, and `yfinance`. Do not add a dependency unless explicitly asked.
- No premature optimization. Data is daily, a few thousand rows; pandas is instant. Do not add caching, async, multiprocessing, or "fast ingestion" until a measured benchmark proves a need.
- Simplicity over cleverness. Prefer explicit, readable code. Introduce an abstraction only when a second concrete implementation forces it, never speculatively.
## Risk-math rules (do not get these wrong)
- Returns are log returns: `r_t = ln(P_t / P_{t-1})`. State this convention in the docstring of every function that consumes returns.
- VaR sign convention: losses are negative returns; report VaR as a POSITIVE number equal to the loss not exceeded with probability `c`. Historical VaR at confidence `c` is `-numpy.percentile(returns, (1 - c) * 100)`.
- Implement every risk formula explicitly, with the formula written in the docstring. Never bury a risk calculation inside an opaque library call; the math must be readable in this repo.
- Every risk function gets a unit test pinning it to a hand-checkable value on a tiny fixed input, plus a test asserting the sign/shape contract.
## Layout
```
portfolio_risk/
  __init__.py
  data.py        # DataSource (abstract) + CSVSource
  returns.py     # prices -> log returns
  var.py         # historical_var(returns, c)
tests/
  test_var.py
examples/
  run.py         # load -> returns -> VaR -> print
data/            # gitignored; commit one small sample.csv
README.md
```
 
## Build roadmap — strictly in order
Implement only the next unbuilt increment per request. Never skip ahead. Each increment ends with the repo runnable and tests passing.
 
1. **Working historical VaR (the first version).**
   - `DataSource`: abstract base with `get_prices() -> pandas.Series` (DatetimeIndex, float prices). Implement only `CSVSource(path, column)`. Define the interface even with one implementation; it is the extension point.
   - `returns.py`: `log_returns(prices: pandas.Series) -> pandas.Series`, drop NaN.
   - `var.py`: `historical_var(returns: pandas.Series, confidence: float = 0.99) -> float`.
   - `examples/run.py`: load `data/sample.csv` → log returns → print 95% and 99% historical VaR.
   - `tests/test_var.py`: historical VaR on a hardcoded small series with a known answer; assert VaR is positive.
   - `README.md`: one paragraph on what it does, how to run, and the return/VaR conventions.
2. **Rolling-window backtest.** `backtest.py`: rolling historical VaR, count breaches, Kupiec POF likelihood-ratio test against chi-square(1). Test breach counting on a fixed series.
3. **More methods behind one interface.** Add parametric variance-covariance VaR, then Monte Carlo VaR, behind a shared `VaRMethod` interface. The second method is what justifies the interface; do not create it before then.
4. **Portfolio.** Position weights, covariance estimation, portfolio VaR, and Expected Shortfall (mean of returns beyond the VaR threshold).
5. **Multi-frequency.** A second `DataSource` at intraday frequency, a resample/align layer, and time-scaling of risk (sqrt-t). Document in code comments where sqrt-t scaling breaks down.
## House rules
- Keep raw data out of git: `.gitignore` the `data/` dir; commit one tiny `sample.csv` so the example runs.
- One slice per commit; conventional commit messages.
- Update README and tests in the same change as the code they describe.
- Run `pytest` before every commit; all green or do not commit.
 