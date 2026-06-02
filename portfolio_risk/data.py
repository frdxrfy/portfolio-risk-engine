"""Market data sources.

`DataSource` is the abstract extension point: every concrete source returns a
clean price series so the rest of the engine never touches I/O details. Only
`CSVSource` is implemented in this increment; more sources (intraday feeds, live
APIs) plug in behind the same interface later.
"""

from abc import ABC, abstractmethod

import pandas as pd


class DataSource(ABC):
    """Abstract source of a price series.

    Implementations return a `pandas.Series` of float prices indexed by a
    `DatetimeIndex`, sorted ascending by date. This is the single contract the
    returns/VaR layers depend on.
    """

    @abstractmethod
    def get_prices(self) -> pd.Series:
        """Return prices as a float `Series` with a `DatetimeIndex`."""
        raise NotImplementedError


class CSVSource(DataSource):
    """Read prices from a CSV file with a date column and a price column.

    Parameters
    ----------
    path : str
        Path to the CSV file.
    column : str
        Name of the column holding prices (e.g. ``"close"``).
    date_column : str
        Name of the column holding dates (default ``"date"``).
    """

    def __init__(self, path: str, column: str, date_column: str = "date"):
        self.path = path
        self.column = column
        self.date_column = date_column

    def get_prices(self) -> pd.Series:
        frame = pd.read_csv(self.path, parse_dates=[self.date_column])
        prices = (
            frame.set_index(self.date_column)[self.column]
            .astype(float)
            .sort_index()
        )
        prices.name = self.column
        return prices
