"""End-to-end example: load prices -> log returns -> historical VaR.

Run from the repo root::

    python examples/run.py
"""

import sys
from pathlib import Path

# Make the repo root importable when run as a plain script (python examples/run.py).
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from portfolio_risk.data import CSVSource
from portfolio_risk.returns import log_returns
from portfolio_risk.var import historical_var

SAMPLE = Path(__file__).resolve().parents[1] / "data" / "sample.csv"


def main() -> None:
    prices = CSVSource(str(SAMPLE), column="close").get_prices()
    returns = log_returns(prices)

    var_95 = historical_var(returns, confidence=0.95)
    var_99 = historical_var(returns, confidence=0.99)

    print(f"Loaded {len(prices)} prices -> {len(returns)} daily log returns")
    print(f"95% 1-day historical VaR: {var_95:.4%}")
    print(f"99% 1-day historical VaR: {var_99:.4%}")
    print("(VaR is the positive loss not exceeded with the given confidence.)")


if __name__ == "__main__":
    main()
