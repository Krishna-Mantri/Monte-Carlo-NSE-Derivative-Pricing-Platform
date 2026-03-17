import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config import *

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from models.monte_carlo import monte_carlo_option_price
from models.black_scholes import black_scholes_call, black_scholes_put
from models.stochastic_models import geometric_brownian_motion

from analytics.greeks import delta, gamma, theta, vega, rho
from analytics.risk_metrics import value_at_risk, expected_shortfall

from strategies.straddle import straddle_payoff
from strategies.strangle import strangle_payoff, strangle_premium
from strategies.iron_condor import iron_condor_payoff, iron_condor_premium

from visualization.price_paths import plot_paths
from visualization.payoff_distribution import plot_payoff_distribution

from data.market_data import fetch_market_data
# from config import *



st.set_page_config(
    page_title="NSE Derivative Analytics Platform",
    layout="wide"
)

st.title("📈 NSE Derivative Analytics Platform")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.header("Market Parameters")

if st.sidebar.button("Fetch NIFTY Data"):
    with st.spinner("Fetching data..."):
        data = fetch_market_data("^NSEI", "1mo")
        st.session_state.market_data = data
        st.sidebar.success("Market data fetched")

S0 = st.sidebar.number_input("Spot Price", value=20000.0, step=100.0)
K = st.sidebar.number_input("Strike Price", value=20000.0, step=100.0)

sigma = st.sidebar.slider("Volatility", 0.1, 1.0, 0.2, 0.01)
expiry_choice = st.sidebar.selectbox(
    "Expiry Type",
    ["Weekly", "Monthly"]
)

if expiry_choice == "Weekly":
    T = WEEKLY_EXPIRY
else:
    T = MONTHLY_EXPIRY

r = st.sidebar.slider("Risk Free Rate", 0.01, 0.1, 0.065, 0.005)

simulations = st.sidebar.selectbox(
    "Monte Carlo Simulations",
    [1000, 5000, 10000, 50000],
    index=2
)

option_type = st.sidebar.selectbox("Option Type", ["Call", "Put"])


# --------------------------------------------------
# Tabs
# --------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs(
    ["Option Pricing", "Greeks", "Strategies", "Risk Analysis"]
)

# --------------------------------------------------
# OPTION PRICING
# --------------------------------------------------

with tab1:

    st.header("Option Pricing Models")

    col1, col2 = st.columns(2)

    # Black Scholes
    with col1:

        st.subheader("Black-Scholes")

        if option_type == "Call":
            bs_price = black_scholes_call(S0, K, T, r, sigma)
        else:
            bs_price = black_scholes_put(S0, K, T, r, sigma)

        st.metric("Black-Scholes Price", f"₹{bs_price:.2f}")

    # Monte Carlo
    with col2:

        st.subheader("Monte Carlo")

        mc_price, mc_std = monte_carlo_option_price(
            S0, K, r, sigma, T, simulations, option_type.lower()
        )

        st.metric(
            "Monte Carlo Price",
            f"₹{mc_price:.2f}",
            f"±₹{mc_std:.2f}"
        )

    # Model comparison chart
    st.subheader("Model Comparison")

    comp = pd.DataFrame({
        "Model": ["Black-Scholes", "Monte Carlo"],
        "Price": [bs_price, mc_price]
    })

    st.bar_chart(comp.set_index("Model"))

    # --------------------------------------------------
    # Monte Carlo Path Simulation
    # --------------------------------------------------

    st.subheader("Monte Carlo Price Paths")

    paths = geometric_brownian_motion(
        S0,
        r,
        sigma,
        T,
        TRADING_DAYS,
        simulations
    )

    fig_paths = plt.figure()
    for i in range(min(50, paths.shape[0])):
        plt.plot(paths[i], alpha=0.6)

    plt.title("Simulated Stock Paths")
    plt.xlabel("Time Steps")
    plt.ylabel("Price")

    st.pyplot(fig_paths)

    # --------------------------------------------------
    # Payoff Distribution
    # --------------------------------------------------

    ST = paths[:, -1]

    if option_type == "Call":
        payoff = np.maximum(ST - K, 0)
    else:
        payoff = np.maximum(K - ST, 0)

    st.subheader("Payoff Distribution")

    fig, ax = plt.subplots()
    ax.hist(payoff, bins=50, alpha=0.7)

    ax.set_title("Option Payoff Distribution")

    st.pyplot(fig)


# --------------------------------------------------
# GREEKS
# --------------------------------------------------

with tab2:

    st.header("Option Greeks")

    opt = option_type.lower()

    greeks = {
        "Delta": delta(S0, K, T, r, sigma, opt),
        "Gamma": gamma(S0, K, T, r, sigma),
        "Theta": theta(S0, K, T, r, sigma, opt),
        "Vega": vega(S0, K, T, r, sigma),
        "Rho": rho(S0, K, T, r, sigma, opt)
    }

    cols = st.columns(5)

    for i, key in enumerate(greeks):
        cols[i].metric(key, f"{greeks[key]:.4f}")


# --------------------------------------------------
# STRATEGIES
# --------------------------------------------------

with tab3:

    st.header("Options Trading Strategies")

    strategy = st.selectbox(
        "Strategy",
        ["Straddle", "Strangle", "Iron Condor"]
    )

    ST_range = np.linspace(S0 * 0.8, S0 * 1.2, 200)

    # -----------------------------
    # STRADDLE
    # -----------------------------
    if strategy == "Straddle":

        st.subheader("Long Straddle")

        premium = (
            black_scholes_call(S0, K, T, r, sigma)
            + black_scholes_put(S0, K, T, r, sigma)
        )

        st.metric("Total Premium", f"₹{premium:.2f}")

        payoff = straddle_payoff(ST_range, K) - premium


    # -----------------------------
    # STRANGLE
    # -----------------------------
    elif strategy == "Strangle":

        st.subheader("Long Strangle")

        K1 = st.number_input("Put Strike", value=S0 * 0.95)
        K2 = st.number_input("Call Strike", value=S0 * 1.05)

        premium = strangle_premium(S0, K1, K2, T, r, sigma)

        st.metric("Total Premium", f"₹{premium:.2f}")

        payoff = strangle_payoff(ST_range, K1, K2) - premium


    # -----------------------------
    # IRON CONDOR
    # -----------------------------
    else:

        st.subheader("Iron Condor")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            K1 = st.number_input("Long Put Strike (K1)", value=S0 * 0.9)

        with col2:
            K2 = st.number_input("Short Put Strike (K2)", value=S0 * 0.95)

        with col3:
            K3 = st.number_input("Short Call Strike (K3)", value=S0 * 1.05)

        with col4:
            K4 = st.number_input("Long Call Strike (K4)", value=S0 * 1.1)

        premium = iron_condor_premium(S0, K1, K2, K3, K4, T, r, sigma)

        st.metric("Net Premium Received", f"₹{premium:.2f}")

        payoff = iron_condor_payoff(ST_range, K1, K2, K3, K4) + premium


    # -----------------------------
    # PAYOFF PLOT
    # -----------------------------

    fig, ax = plt.subplots()

    ax.plot(ST_range, payoff)

    ax.axhline(0, linestyle="--")

    ax.set_xlabel("Stock Price at Expiry")

    ax.set_ylabel("Profit")

    ax.set_title("Strategy Payoff")

    st.pyplot(fig)

# --------------------------------------------------
# RISK ANALYSIS
# --------------------------------------------------

with tab4:

    st.header("Risk Metrics")

    pnl = payoff

    var95 = value_at_risk(pnl, 0.95)
    es95 = expected_shortfall(pnl, 0.95)

    col1, col2 = st.columns(2)

    col1.metric("VaR (95%)", f"₹{var95:.2f}")
    col2.metric("Expected Shortfall", f"₹{es95:.2f}")

    fig, ax = plt.subplots()

    ax.hist(pnl, bins=50, alpha=0.7)

    ax.axvline(var95, color="red", linestyle="--", label="VaR")

    ax.legend()

    ax.set_title("P&L Distribution")

    st.pyplot(fig)


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("---")

st.markdown(
    "Built with Python, Streamlit, Monte Carlo Simulation and Black-Scholes Models"
)