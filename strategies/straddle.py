import numpy as np


def straddle_payoff(ST, K, call_premium=0, put_premium=0):
    """
    Calculate payoff or profit for a long straddle strategy.

    Parameters
    ----------
    ST : float or np.ndarray
        Stock price at maturity

    K : float
        Strike price

    call_premium : float
        Call option premium paid

    put_premium : float
        Put option premium paid

    Returns
    -------
    np.ndarray or float
        Strategy profit or payoff
    """

    call_payoff = np.maximum(ST - K, 0)

    put_payoff = np.maximum(K - ST, 0)

    payoff = call_payoff + put_payoff

    total_premium = call_premium + put_premium

    profit = payoff - total_premium

    return profit