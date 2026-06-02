"""Convert a price series into a return series."""

import numpy as np
import pandas as pd


def log_returns(prices: pd.Series) -> pd.Series:
    """Compute daily log returns from a price series.

    Convention: returns are LOG returns, ``r_t = ln(P_t / P_{t-1})``.

    The first observation has no prior price, so its return is undefined; that
    leading NaN (and any NaN from gaps in the prices) is dropped, leaving a
    series one element shorter than the input.
    """
    ratio = prices / prices.shift(1)
    returns = np.log(ratio)
    return returns.dropna()
