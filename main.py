import numpy as np
import pandas as pd

from models.monte_carlo import monte_carlo_option_price, monte_carlo_asian_option
from models.black_scholes import black_scholes_call, black_scholes_put
from analytics.greeks import delta, gamma, theta, vega, rho
from analytics.risk_metrics import value_at_risk, expected_shortfall

from strategies.straddle import straddle_payoff
from strategies.strangle import strangle_payoff, strangle_premium
from strategies.iron_condor import iron_condor_payoff, iron_condor_premium

from data.market_data import fetch_market_data
from config import *


# -----------------------------
# Pricing Demo
# -----------------------------

def run_pricing_demo(S0, K, sigma, T, r, simulations):

    print("=== Option Pricing Models ===\n")

    mc_price, mc_std = monte_carlo_option_price(
        S0, K, r, sigma, T, simulations, "call"
    )

    bs_price = black_scholes_call(S0, K, T, r, sigma)

    print(f"Monte Carlo Price : ₹{mc_price:.2f} ± ₹{mc_std:.2f}")
    print(f"Black-Scholes Price : ₹{bs_price:.2f}")

    diff = abs(mc_price - bs_price)

    print(f"Pricing Difference : ₹{diff:.2f}\n")


# -----------------------------
# Greeks Demo
# -----------------------------

def run_greeks_demo(S0, K, sigma, T, r):

    print("=== Option Greeks ===\n")

    print(f"Delta : {delta(S0, K, T, r, sigma, 'call'):.4f}")
    print(f"Gamma : {gamma(S0, K, T, r, sigma):.4f}")
    print(f"Theta : {theta(S0, K, T, r, sigma, 'call'):.4f}")
    print(f"Vega  : {vega(S0, K, T, r, sigma):.4f}")
    print(f"Rho   : {rho(S0, K, T, r, sigma, 'call'):.4f}\n")


# -----------------------------
# Asian Option Demo
# -----------------------------

def run_asian_option_demo(S0, K, sigma, T, r, simulations):

    print("=== Asian Option Pricing ===\n")

    asian_price = monte_carlo_asian_option(
        S0, K, r, sigma, T, simulations, 252, "call"
    )

    print(f"Asian Option Price : ₹{asian_price:.2f}\n")


# -----------------------------
# Strategy Demo
# -----------------------------

def run_strategy_demo(S0, K, sigma, T, r):

    print("=== Trading Strategies ===\n")

    ST_range = np.linspace(S0 * 0.8, S0 * 1.2, 100)

    # Straddle
    straddle_payoffs = straddle_payoff(ST_range, K)
    print(f"Straddle Max Payoff : ₹{np.max(straddle_payoffs):.2f}")

    # Strangle
    K1, K2 = K * 0.95, K * 1.05

    strangle_prem = strangle_premium(S0, K1, K2, T, r, sigma)

    print(f"Strangle Premium : ₹{strangle_prem:.2f}")

    # Iron Condor
    K1, K2, K3, K4 = K * 0.9, K * 0.95, K * 1.05, K * 1.1

    iron_condor_prem = iron_condor_premium(
        S0, K1, K2, K3, K4, T, r, sigma
    )

    print(f"Iron Condor Premium : ₹{iron_condor_prem:.2f}\n")


# -----------------------------
# Risk Analysis Demo
# -----------------------------

def run_risk_analysis(S0, K, sigma, T, r, simulations):

    print("=== Risk Analysis ===\n")

    Z = np.random.standard_normal(simulations)

    ST = S0 * np.exp(
        (r - 0.5 * sigma**2) * T +
        sigma * np.sqrt(T) * Z
    )

    payoff = np.maximum(ST - K, 0)

    pnl = np.exp(-r * T) * payoff

    var_95 = value_at_risk(pnl, 0.95)
    es_95 = expected_shortfall(pnl, 0.95)

    print(f"Value at Risk (95%) : ₹{-var_95:.2f}")
    print(f"Expected Shortfall : ₹{-es_95:.2f}\n")


# -----------------------------
# Market Data Demo
# -----------------------------

def run_market_data_demo():

    print("=== Market Data ===\n")

    try:

        data = fetch_market_data("^NSEI", "1mo")

        if data.empty:

            print("No market data available\n")
            return

        close_price = data["Close"].iloc[-1]

        print(f"NIFTY Current Price : ₹{close_price:.2f}")

        volatility = data["Returns"].std() * np.sqrt(TRADING_DAYS) * 100

        print(f"Historical Volatility (1M) : {volatility:.2f}%\n")

    except Exception as e:

        print(f"Market data error : {e}\n")


# -----------------------------
# Main Runner
# -----------------------------

def main():

    print("\n===================================")
    print(" NSE Derivative Pricing Platform ")
    print("===================================\n")

    # Default parameters
    S0 = 20000
    K = 20000
    sigma = 0.2
    T = 1
    r = RISK_FREE_RATE
    simulations = SIMULATIONS

    print("Parameters\n----------")

    print(f"Spot Price : ₹{S0}")
    print(f"Strike Price : ₹{K}")
    print(f"Volatility : {sigma*100:.1f}%")
    print(f"Time to Maturity : {T} year")
    print(f"Risk-free Rate : {r*100:.2f}%")
    print(f"Simulations : {simulations}\n")

    run_pricing_demo(S0, K, sigma, T, r, simulations)

    run_greeks_demo(S0, K, sigma, T, r)

    run_asian_option_demo(S0, K, sigma, T, r, simulations)

    run_strategy_demo(S0, K, sigma, T, r)

    run_risk_analysis(S0, K, sigma, T, r, simulations)

    run_market_data_demo()


if __name__ == "__main__":
    main()