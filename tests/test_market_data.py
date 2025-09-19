from src.data.market_data_provider import YahooFinanceProvider
from src.data.price_path_simulator import PricePathSimulator

def test_get_ohlc():
    provider = YahooFinanceProvider()
    data = provider.get_ohlc("AAPL", "2025-09-01", "2025-09-08")  # Short period
    # Check data was fetched
    assert not data.empty # DataFrame isn't empty
    assert "Close" in data.columns # Has closing price column
    assert len(data) > 0 # Has at least 1 row of datamport pytest


def test_generate_path():
    sim = PricePathSimulator()
    df = sim.generate_path(n_steps=5)
    assert len(df) == 5
    assert "price" in df.columns
    assert df["price"].min() > 0  # Prices positive
