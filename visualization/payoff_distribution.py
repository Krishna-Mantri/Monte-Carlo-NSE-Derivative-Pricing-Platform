import matplotlib.pyplot as plt
import numpy as np


def plot_payoff_distribution(payoff, bins=50):
    """
    Plot histogram of simulated option payoffs.
    """

    payoff = np.asarray(payoff)

    mean_payoff = np.mean(payoff)

    plt.figure(figsize=(10,6))

    plt.hist(payoff, bins=bins, alpha=0.7)

    plt.axvline(mean_payoff, color='red', linestyle='--', label="Mean Payoff")

    plt.title("Monte Carlo Payoff Distribution")

    plt.xlabel("Payoff")

    plt.ylabel("Frequency")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.show()

    # plt.axvline(var, color="orange", label="VaR")
    # plt.axvline(es, color="purple", label="Expected Shortfall")