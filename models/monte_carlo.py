import numpy as np


def monte_carlo_option_price(
    S0: float,
    K: float,
    r: float,
    sigma: float,
    T: float,
    simulations: int,
    option_type: str = "call",
    seed: int | None = None
):
    """
    Monte Carlo pricing for European options.

    Returns
    -------
    price : float
    std_error : float
    """

    if seed is not None:
        np.random.seed(seed)

    Z = np.random.standard_normal(simulations)

    ST = S0 * np.exp(
        (r - 0.5 * sigma**2) * T +
        sigma * np.sqrt(T) * Z
    )

    if option_type.lower() == "call":
        payoff = np.maximum(ST - K, 0)

    elif option_type.lower() == "put":
        payoff = np.maximum(K - ST, 0)

    else:
        raise ValueError("option_type must be 'call' or 'put'")

    discount_factor = np.exp(-r * T)

    price = discount_factor * np.mean(payoff)

    std_error = discount_factor * np.std(payoff) / np.sqrt(simulations)

    return price, std_error


def monte_carlo_asian_option(
    S0: float,
    K: float,
    r: float,
    sigma: float,
    T: float,
    simulations: int,
    n_steps: int,
    option_type: str = "call",
    seed: int | None = None
):
    """
    Monte Carlo pricing for arithmetic Asian options.
    """

    if seed is not None:
        np.random.seed(seed)

    dt = T / n_steps

    prices = np.zeros((simulations, n_steps + 1))
    prices[:, 0] = S0

    for t in range(1, n_steps + 1):

        Z = np.random.standard_normal(simulations)

        prices[:, t] = prices[:, t-1] * np.exp(
            (r - 0.5 * sigma**2) * dt +
            sigma * np.sqrt(dt) * Z
        )

    average_price = np.mean(prices[:, 1:], axis=1)

    if option_type.lower() == "call":
        payoff = np.maximum(average_price - K, 0)

    else:
        payoff = np.maximum(K - average_price, 0)

    price = np.exp(-r * T) * np.mean(payoff)

    return price