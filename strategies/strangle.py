import numpy as np
from models.black_scholes import black_scholes_put, black_scholes_call


def strangle_payoff(ST, K1, K2):
    """
    Calculate strangle payoff.

    K1 : lower strike (put)
    K2 : higher strike (call)
    """

    put_payoff = np.maximum(K1 - ST, 0)

    call_payoff = np.maximum(ST - K2, 0)

    return put_payoff + call_payoff


def strangle_premium(S, K1, K2, T, r, sigma):
    """
    Calculate total premium of a long strangle.
    """

    put_premium = black_scholes_put(S, K1, T, r, sigma)

    call_premium = black_scholes_call(S, K2, T, r, sigma)

    return put_premium + call_premium


def strangle_profit(ST, S, K1, K2, T, r, sigma):
    """
    Calculate strategy profit.
    """

    premium = strangle_premium(S, K1, K2, T, r, sigma)

    payoff = strangle_payoff(ST, K1, K2)

    return payoff - premium


def strangle_breakeven(K1, K2, premium):
    """
    Calculate breakeven points.
    """

    lower = K1 - premium

    upper = K2 + premium

    return lower, upper