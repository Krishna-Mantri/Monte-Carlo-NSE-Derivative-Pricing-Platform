"""
Global configuration parameters for the NSE Derivatives
Monte Carlo Pricing & Risk Analytics Platform.
"""

# -----------------------------
# Market Parameters
# -----------------------------

# Risk-free interest rate (approx RBI repo / treasury yield)
RISK_FREE_RATE = 0.065


# -----------------------------
# Simulation Parameters
# -----------------------------

# Number of Monte Carlo simulations
SIMULATIONS = 10000

# Number of trading days in a year (NSE)
TRADING_DAYS: int = 252

# -----------------------------
# Time to Expiry Settings
# -----------------------------

# Time to maturity expressed in years

DAYS_IN_YEAR = 365

# Weekly expiry (NSE weekly options)
WEEKLY_EXPIRY = 7 / DAYS_IN_YEAR

# Bi-weekly expiry
BIWEEKLY_EXPIRY = 14 / DAYS_IN_YEAR

# Monthly expiry (approx 30 days)
MONTHLY_EXPIRY = 30 / DAYS_IN_YEAR

# Quarterly expiry
QUARTERLY_EXPIRY = 90 / DAYS_IN_YEAR

# Default expiry used in simulations
TIME_TO_MATURITY: float = WEEKLY_EXPIRY


# -----------------------------
# Model Parameters
# -----------------------------

# Default volatility if not calculated
DEFAULT_VOLATILITY: float = 0.20

# Monte Carlo time steps
TIME_STEPS: int = TRADING_DAYS