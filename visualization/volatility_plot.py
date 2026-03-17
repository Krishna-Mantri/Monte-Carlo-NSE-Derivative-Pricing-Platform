import matplotlib.pyplot as plt
import numpy as np


def plot_volatility_surface(vol_surface):

    fig = plt.figure(figsize=(12, 8))

    ax = fig.add_subplot(111, projection='3d')

    if 'calls' in vol_surface and not vol_surface['calls'].empty:

        calls = vol_surface['calls']

        ax.scatter(
            calls['strike'],
            calls['expiry'],
            calls['iv'],
            c=calls['iv'],
            cmap='viridis',
            label='Calls',
            alpha=0.7
        )

    if 'puts' in vol_surface and not vol_surface['puts'].empty:

        puts = vol_surface['puts']

        ax.scatter(
            puts['strike'],
            puts['expiry'],
            puts['iv'],
            c=puts['iv'],
            cmap='plasma',
            label='Puts',
            alpha=0.7
        )

    ax.set_xlabel("Strike Price")

    ax.set_ylabel("Time to Expiry")

    ax.set_zlabel("Implied Volatility")

    ax.set_title("Implied Volatility Surface")

    ax.legend()

    plt.show()