import numpy as np
import pandas as pd
from typing import Tuple

class PricePathSimulator:
    def generate_path(
        self,
        S0: float = 100.0,  # Starting price
        mu: float = 0.05,   # Drift
        sigma: float = 0.2, # Volatility
        T: float = 1.0,     # Time horizon (years)
        dt: float = 1/252,  # Time step (daily)
        n_steps: int = 252  # Number of steps
    ) -> pd.DataFrame:
        t = np.linspace(0, T, n_steps)
        W = np.random.standard_normal(size=n_steps)
        W = np.cumsum(W) * np.sqrt(dt)  # Brownian motion
        log_S = np.log(S0) + (mu - 0.5 * sigma**2) * t + sigma * W
        prices = np.exp(log_S)
        df = pd.DataFrame({"timestamp": pd.date_range(start="2025-01-01", periods=n_steps, freq="D"), "price": prices})
        return df
