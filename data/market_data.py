import yfinance as yf
import pandas as pd
import numpy as np
from config import TRADING_DAYS


def fetch_market_data(symbol: str = "^NSEI", period: str = "1y") -> pd.DataFrame:
    """
    Fetch historical market data from Yahoo Finance
    and compute returns and volatility.

    Parameters
    ----------
    symbol : str
        Stock or index symbol (e.g., ^NSEI, RELIANCE.NS)

    period : str
        Data period (e.g., 1y, 2y, 5y)

    Returns
    -------
    pd.DataFrame
        Dataframe with price data, log returns, and volatility
    """

    try:

        data = yf.download(symbol, period=period)

        if data.empty:
            raise ValueError("No data returned from Yahoo Finance.")

        # Simple returns
        data["Returns"] = data["Close"].pct_change()

        # Log returns
        data["Log_Returns"] = np.log(
            data["Close"] / data["Close"].shift(1)
        )

        # Historical volatility
        volatility = data["Log_Returns"].std() * np.sqrt(TRADING_DAYS)

        data["Volatility"] = volatility

        data.dropna(inplace=True)

        return data

    except Exception as e:

        print(f"Error fetching market data: {e}")
        return pd.DataFrame()