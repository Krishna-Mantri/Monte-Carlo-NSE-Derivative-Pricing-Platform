import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from models.black_scholes import black_scholes_call, black_scholes_put

def implied_volatility(price, S, K, T, r, option_type='call'):
    """
    Calculate implied volatility using Black-Scholes model
    """
    def objective(sigma):
        if option_type.lower() == 'call':
            model_price = black_scholes_call(S, K, T, r, sigma)
        else:
            model_price = black_scholes_put(S, K, T, r, sigma)
        return abs(model_price - price)

    result = minimize_scalar(objective, bounds=(0.01, 2.0), method='bounded')
    return result.x

def build_volatility_surface(option_chain, S, r):
    """
    Build implied volatility surface from option chain data
    Assumes option_chain is a dict with 'calls' and 'puts' DataFrames
    """
    vol_surface = {}

    # Process calls
    if 'calls' in option_chain:
        calls = option_chain['calls']
        call_vols = []
        for _, row in calls.iterrows():
            try:
                T = row['time_to_expiry'] / 365  # Convert to years
                K = row['strike_price']
                price = row['last_price']
                if price > 0 and T > 0:
                    iv = implied_volatility(price, S, K, T, r, 'call')
                    call_vols.append({
                        'strike': K,
                        'expiry': T,
                        'iv': iv,
                        'type': 'call'
                    })
            except:
                continue
        vol_surface['calls'] = pd.DataFrame(call_vols)

    # Process puts
    if 'puts' in option_chain:
        puts = option_chain['puts']
        put_vols = []
        for _, row in puts.iterrows():
            try:
                T = row['time_to_expiry'] / 365
                K = row['strike_price']
                price = row['last_price']
                if price > 0 and T > 0:
                    iv = implied_volatility(price, S, K, T, r, 'put')
                    put_vols.append({
                        'strike': K,
                        'expiry': T,
                        'iv': iv,
                        'type': 'put'
                    })
            except:
                continue
        vol_surface['puts'] = pd.DataFrame(put_vols)

    return vol_surface