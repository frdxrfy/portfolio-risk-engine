"""Tests for historical_var: one pinned value, one sign/shape contract."""

import pandas as pd
import pytest

from portfolio_risk.var import historical_var


def test_historical_var_known_value():
    """Pin VaR to a hand-checkable answer.

    With 11 sorted returns, numpy's linear-interpolated percentile at q=10
    lands exactly on index 1 of the sorted series:
        position = (n - 1) * q/100 = 10 * 0.10 = 1.0  -> sorted[1] = -0.04
    VaR at 90% confidence is therefore -(-0.04) = 0.04.
    """
    returns = pd.Series(
        [-0.10, -0.04, -0.03, -0.02, -0.01, 0.00, 0.01, 0.02, 0.03, 0.04, 0.05]
    )

    assert historical_var(returns, confidence=0.90) == pytest.approx(0.04)


def test_historical_var_sign_and_shape():
    """VaR of a loss-bearing series is a positive scalar float."""
    returns = pd.Series([-0.05, -0.03, -0.01, 0.00, 0.01, 0.02, 0.04])

    result = historical_var(returns, confidence=0.95)

    assert isinstance(result, float)
    assert result > 0
