import os
import yaml
import pandas as pd
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
import yfinance as yf

class MarketDataProvider(ABC):
    @abstractmethod
    def get_ohlc(self, symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
        pass

    @abstractmethod
    def get_trades(self, symbol: str, date: str) -> Optional[pd.DataFrame]:
        pass

class YahooFinanceProvider(MarketDataProvider):
    def __init__(self):
        self.api_key = None  # Not needed for Yahoo

    def get_ohlc(self, symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
        data = yf.download(symbol, start=start_date, end=end_date, interval="1m")
        if data.empty:
            raise ValueError(f"No data for {symbol} from {start_date} to {end_date}")
        return data

    def get_trades(self, symbol: str, date: str) -> Optional[pd.DataFrame]:
        # Yahoo doesn't provide easy tick-level trades; return None for now
        return None
