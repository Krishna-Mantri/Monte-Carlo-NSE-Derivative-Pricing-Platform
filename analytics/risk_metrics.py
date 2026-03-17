import numpy as np


def value_at_risk(pnl: np.ndarray, confidence: float = 0.95) -> float:
    """
    Calculate Value at Risk (VaR).

    Parameters
    ----------
    pnl : np.ndarray
        Profit and loss distribution

    confidence : float
        Confidence level (default 95%)

    Returns
    -------
    float
        VaR estimate
    """

    pnl = np.asarray(pnl)

    if pnl.size == 0:
        raise ValueError("PnL array cannot be empty")

    percentile = (1 - confidence) * 100

    var = np.percentile(pnl, percentile)

    return var


def expected_shortfall(pnl: np.ndarray, confidence: float = 0.95) -> float:
    """
    Calculate Expected Shortfall (Conditional VaR).

    Parameters
    ----------
    pnl : np.ndarray
        Profit and loss distribution

    confidence : float
        Confidence level

    Returns
    -------
    float
        Expected shortfall
    """

    pnl = np.asarray(pnl)

    var = value_at_risk(pnl, confidence)

    losses = pnl[pnl <= var]

    if len(losses) == 0:
        return var

    es = losses.mean()

    return es