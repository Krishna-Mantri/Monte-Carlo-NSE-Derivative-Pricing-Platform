import numpy as np
from scipy.stats import norm


def _compute_d1_d2(S, K, T, r, sigma):
    """
    Helper function to compute d1 and d2.
    """

    if sigma <= 0 or T <= 0:
        raise ValueError("Sigma and T must be positive.")

    d1 = (
        np.log(S / K) +
        (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    return d1, d2


def black_scholes_call(S, K, T, r, sigma):
    """
    Calculate Black-Scholes price for a European call option.
    """

    d1, d2 = _compute_d1_d2(S, K, T, r, sigma)

    call = (
        S * norm.cdf(d1)
        - K * np.exp(-r * T) * norm.cdf(d2)
    )

    return call


def black_scholes_put(S, K, T, r, sigma):
    """
    Calculate Black-Scholes price for a European put option.
    """

    d1, d2 = _compute_d1_d2(S, K, T, r, sigma)

    put = (
        K * np.exp(-r * T) * norm.cdf(-d2)
        - S * norm.cdf(-d1)
    )

    return put