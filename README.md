# 📈 Monte Carlo NSE Derivative Pricing Platform

A quantitative finance platform for pricing **Indian market derivatives (NSE options)** using **Monte Carlo simulation, Black-Scholes models, and volatility analytics**.

The project provides tools for:

- Option pricing
- Risk analytics
- Volatility modeling
- Strategy payoff analysis
- Interactive visualization via a Streamlit dashboard

---

# 🚀 Features

### 1️⃣ Option Pricing Models
- Monte Carlo simulation pricing
- Black-Scholes analytical model
- Asian option pricing (path-dependent derivatives)

### 2️⃣ Option Greeks
Calculate key sensitivity measures:
- Delta
- Gamma
- Theta
- Vega
- Rho

These help analyze how option prices respond to changes in market variables.

---

### 3️⃣ Risk Analytics
Implements institutional risk metrics:

- Value at Risk (VaR)
- Expected Shortfall (CVaR)
- P&L distribution analysis

---

### 4️⃣ Volatility Analytics
- Volatility smile visualization
- 3D implied volatility surface
- Strike vs expiry volatility analysis

---

### 5️⃣ Options Trading Strategies

The platform simulates common derivatives strategies:

| Strategy | Description |
|--------|-------------|
| **Straddle** | Volatility breakout strategy |
| **Strangle** | Lower-cost volatility strategy |
| **Iron Condor** | Range-bound income strategy |

Each strategy includes:

- payoff visualization
- premium calculation
- profit analysis

---

### 6️⃣ Market Data Integration
Fetch real market data using:

- **Yahoo Finance (yfinance)**
- **NSE Python API**

Used for:
- NIFTY price data
- volatility estimation

---

### 7️⃣ Interactive Dashboard
A **Streamlit web interface** allows users to:

- price options interactively
- visualize Monte Carlo simulations
- analyze Greeks
- test strategies
- evaluate risk metrics

---

# 🧠 Models Implemented

### Black-Scholes Model

Closed-form analytical solution for European options.

### Monte Carlo Simulation

Used to simulate thousands of possible price paths:

```
S(t+Δt) = S(t) * exp((r - 0.5σ²)Δt + σ√Δt * Z)
```

Used for:

- European option pricing
- Asian option pricing
- strategy simulations

---

# 📊 Project Architecture

```
Monte-Carlo-NSE-Derivative-Pricing-Platform
│
├── config.py
├── main.py
│
├── data/
│   └── market_data.py
│
├── models/
│   ├── monte_carlo.py
│   ├── black_scholes.py
│   └── stochastic_models.py
│
├── analytics/
│   ├── greeks.py
│   └── risk_metrics.py
│
├── strategies/
│   ├── straddle.py
│   ├── strangle.py
│   └── iron_condor.py
│
├── visualization/
│   ├── price_paths.py
│   ├── payoff_distribution.py
│   └── volatility_plot.py
│
└── dashboard/
    └── streamlit_app.py
```

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/yourusername/Monte-Carlo-NSE-Derivative-Pricing-Platform.git
cd Monte-Carlo-NSE-Derivative-Pricing-Platform
```

---

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Run the CLI demo

```
python main.py
```

This will run:

- option pricing
- Greeks calculations
- strategy simulations
- risk metrics
- market data analysis

---

### 4️⃣ Launch the interactive dashboard

```
streamlit run dashboard/streamlit_app.py
```

Open in browser:

```
http://localhost:8501
```

---

# 📷 Dashboard Preview

Example modules available in the dashboard:

- Option Pricing (Monte Carlo vs Black-Scholes)
- Greeks Analysis
- Trading Strategy Simulator
- Risk Metrics Dashboard

*(Add screenshots here once deployed)*

---

# 📚 Skills Demonstrated

This project showcases skills in:

- Quantitative Finance
- Derivatives Pricing
- Monte Carlo Simulation
- Financial Risk Modeling
- Python Financial Libraries
- Data Visualization
- Interactive Dashboards

---

# 🔮 Future Improvements

Possible extensions include:

- Implied volatility solver
- Heston stochastic volatility model
- Option chain analytics
- Put-Call ratio analysis
- Max pain calculation
- Real-time data streaming
- Strategy backtesting engine

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository  
2. Create a feature branch  
3. Submit a pull request  

---

# 📄 License

This project is for **educational and research purposes**.

---

# 👨‍💻 Author

Krishna Mantri  

Quantitative Finance | Machine Learning | Financial Engineering