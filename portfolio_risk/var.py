"""Value-at-Risk estimators."""

import numpy as np
import pandas as pd


def historical_var(returns: pd.Series, confidence: float = 0.99) -> float:
    """Historical (non-parametric) Value-at-Risk.

    Input is a series of LOG returns, ``r_t = ln(P_t / P_{t-1})``.

    Formula
    -------
    Losses are negative returns. VaR at confidence ``c`` is the loss that is not
    exceeded with probability ``c``, reported as a POSITIVE number::

        VaR(c) = -percentile(returns, (1 - c) * 100)

    For example, at ``c = 0.99`` we take the 1st percentile of the return
    distribution (a large negative return) and negate it, so a return of -0.03
    becomes a reported VaR of +0.03.
    """
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must be in the open interval (0, 1)")

    # The (1 - c) lower tail of the return distribution is the worst-case
    # return at this confidence level (a negative number for a real loss).
    tail_percentile = (1.0 - confidence) * 100.0
    worst_return = np.percentile(returns, tail_percentile)

    # Negate so a loss is reported as a positive VaR.
    return float(-worst_return)
