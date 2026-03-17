import numpy as np


def geometric_brownian_motion(
    S0: float,
    r: float,
    sigma: float,
    T: float,
    steps: int,
    simulations: int,
    seed: int | None = None
) -> np.ndarray:
    """
    Simulate stock price paths using Geometric Brownian Motion.

    Parameters
    ----------
    S0 : float
        Initial stock price

    r : float
        Risk-free rate

    sigma : float
        Volatility

    T : float
        Time to maturity (years)

    steps : int
        Number of time steps

    simulations : int
        Number of Monte Carlo paths

    seed : int
        Random seed for reproducibility

    Returns
    -------
    np.ndarray
        Simulated price paths
        shape = (simulations, steps)
    """

    if seed is not None:
        np.random.seed(seed)

    dt = T / steps

    # Random shocks
    Z = np.random.standard_normal((simulations, steps))

    # Drift
    drift = (r - 0.5 * sigma**2) * dt

    # Diffusion
    diffusion = sigma * np.sqrt(dt) * Z

    # Log returns
    log_returns = drift + diffusion

    # Price paths
    prices = np.zeros((simulations, steps))
    prices[:, 0] = S0

    for t in range(1, steps):
        prices[:, t] = prices[:, t-1] * np.exp(log_returns[:, t])

    return prices