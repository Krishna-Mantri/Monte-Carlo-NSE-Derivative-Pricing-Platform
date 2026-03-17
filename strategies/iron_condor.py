import numpy as np
from models.black_scholes import black_scholes_put, black_scholes_call


def iron_condor_payoff(ST, K1, K2, K3, K4):
    """
    Calculate iron condor payoff.

    K1 < K2 < K3 < K4
    """

    bull_put = np.maximum(K2 - ST, 0) - np.maximum(K1 - ST, 0)

    bear_call = np.maximum(ST - K3, 0) - np.maximum(ST - K4, 0)

    return bull_put + bear_call


def iron_condor_premium(S, K1, K2, K3, K4, T, r, sigma):
    """
    Calculate net premium of iron condor.
    """

    premium_received = (
        black_scholes_put(S, K2, T, r, sigma)
        + black_scholes_call(S, K3, T, r, sigma)
    )

    premium_paid = (
        black_scholes_put(S, K1, T, r, sigma)
        + black_scholes_call(S, K4, T, r, sigma)
    )

    return premium_received - premium_paid


def iron_condor_profit(ST, S, K1, K2, K3, K4, T, r, sigma):
    """
    Calculate iron condor profit.
    """

    premium = iron_condor_premium(S, K1, K2, K3, K4, T, r, sigma)

    payoff = iron_condor_payoff(ST, K1, K2, K3, K4)

    return premium + payoff


def iron_condor_breakeven(K2, K3, net_premium):
    """
    Correct breakeven points.
    """

    lower = K2 - net_premium

    upper = K3 + net_premium

    return lower, upper