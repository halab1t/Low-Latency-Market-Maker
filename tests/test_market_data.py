from src.data.market_data_provider import YahooFinanceProvider

def test_get_ohlc():
    provider = YahooFinanceProvider()
    data = provider.get_ohlc("AAPL", "2025-09-01", "2025-09-08")  # Short period
    # Check data was fetched
    assert not data.empty # DataFrame isn't empty
    assert "Close" in data.columns # Has closing price column
    assert len(data) > 0 # Has at least 1 row of datamport pytest
