"""Download a sample price series so the example runs out of the box.

Fetches ~2 years of daily closing prices for one liquid ticker (default SPY)
via yfinance and writes them to ``data/sample.csv`` with two columns: ``date``
and ``close``.

Usage::

    python scripts/fetch_sample.py            # SPY, ~2 years
    python scripts/fetch_sample.py QQQ        # a different ticker
"""

import sys
from pathlib import Path

import yfinance as yf

DEFAULT_TICKER = "SPY"
PERIOD = "2y"
OUT_PATH = Path(__file__).resolve().parents[1] / "data" / "sample.csv"


def main() -> None:
    ticker = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_TICKER

    data = yf.download(
        ticker, period=PERIOD, interval="1d", auto_adjust=True, progress=False
    )
    if data.empty:
        raise SystemExit(f"No data returned for ticker {ticker!r}")

    # yfinance may return a single- or multi-level column index; normalise to a
    # flat 'close' series either way.
    close = data["Close"]
    if hasattr(close, "columns"):  # DataFrame (multi-ticker shape)
        close = close.iloc[:, 0]

    out = close.rename("close").rename_axis("date").reset_index()
    out["date"] = out["date"].dt.strftime("%Y-%m-%d")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT_PATH, index=False)
    print(f"Wrote {len(out)} rows for {ticker} to {OUT_PATH}")


if __name__ == "__main__":
    main()
