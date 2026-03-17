import numpy as np
from scipy.stats import norm


def _compute_d1_d2(S, K, T, r, sigma):

    if sigma <= 0 or T <= 0:
        raise ValueError("Sigma and T must be positive")

    d1 = (
        np.log(S / K) +
        (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    return d1, d2


def delta(S, K, T, r, sigma, option_type="call"):

    d1, _ = _compute_d1_d2(S, K, T, r, sigma)

    if option_type.lower() == "call":
        return norm.cdf(d1)

    elif option_type.lower() == "put":
        return norm.cdf(d1) - 1

    else:
        raise ValueError("option_type must be 'call' or 'put'")


def gamma(S, K, T, r, sigma):

    d1, _ = _compute_d1_d2(S, K, T, r, sigma)

    return norm.pdf(d1) / (S * sigma * np.sqrt(T))


def theta(S, K, T, r, sigma, option_type="call"):

    d1, d2 = _compute_d1_d2(S, K, T, r, sigma)

    first_term = -S * norm.pdf(d1) * sigma / (2 * np.sqrt(T))

    if option_type.lower() == "call":

        second_term = -r * K * np.exp(-r * T) * norm.cdf(d2)

    else:

        second_term = r * K * np.exp(-r * T) * norm.cdf(-d2)

    return (first_term + second_term) / 365


def vega(S, K, T, r, sigma):

    d1, _ = _compute_d1_d2(S, K, T, r, sigma)

    return S * np.sqrt(T) * norm.pdf(d1) * 0.01


def rho(S, K, T, r, sigma, option_type="call"):

    _, d2 = _compute_d1_d2(S, K, T, r, sigma)

    if option_type.lower() == "call":

        return K * T * np.exp(-r * T) * norm.cdf(d2) * 0.01

    else:

        return -K * T * np.exp(-r * T) * norm.cdf(-d2) * 0.01