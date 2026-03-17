import pandas as pd
from nsepython import option_chain


def get_option_chain(symbol: str = "NIFTY") -> pd.DataFrame:
    """
    Fetch NSE option chain data and return a structured dataframe.

    Parameters
    ----------
    symbol : str
        NSE symbol (e.g., NIFTY, BANKNIFTY)

    Returns
    -------
    pd.DataFrame
        Cleaned option chain dataframe
    """

    try:

        raw_data = option_chain(symbol)

        records = raw_data["records"]["data"]

        rows = []

        for item in records:

            strike = item.get("strikePrice")

            ce = item.get("CE", {})
            pe = item.get("PE", {})

            rows.append({

                "Strike": strike,

                "CE_OI": ce.get("openInterest"),
                "PE_OI": pe.get("openInterest"),

                "CE_IV": ce.get("impliedVolatility"),
                "PE_IV": pe.get("impliedVolatility"),

                "CE_LTP": ce.get("lastPrice"),
                "PE_LTP": pe.get("lastPrice")

            })

        df = pd.DataFrame(rows)

        return df

    except Exception as e:

        print(f"Error fetching option chain: {e}")

        return pd.DataFrame()