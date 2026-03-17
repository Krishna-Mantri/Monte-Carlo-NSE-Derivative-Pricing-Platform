import matplotlib.pyplot as plt


def plot_paths(prices, num_paths=50, title="Monte Carlo Stock Price Paths"):
    """
    Plot simulated stock price paths.

    Parameters
    ----------
    prices : ndarray
        Simulated price paths (simulations x steps)

    num_paths : int
        Number of paths to plot

    title : str
        Plot title
    """

    plt.figure(figsize=(10, 6))

    # Plot selected paths
    for i in range(min(num_paths, prices.shape[0])):
        plt.plot(prices[i], alpha=0.7)

    plt.title(title)

    plt.xlabel("Time Steps")

    plt.ylabel("Stock Price")

    plt.grid(True)

    plt.tight_layout()

    plt.show()