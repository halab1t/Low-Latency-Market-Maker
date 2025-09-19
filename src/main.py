import yaml
from data.market_data_provider import YahooFinanceProvider

def load_config():
    with open("config/config.yaml", "r") as f:
        return yaml.safe_load(f)

if __name__ == "__main__":
    config = load_config()
    provider = YahooFinanceProvider()
    data = provider.get_ohlc(
        symbol=config["data"]["symbol"],
        start_date=config["data"]["start_date"],
        end_date=config["data"]["end_date"]
    )
    print(data.head())  # Preview first 5 rows
    data.to_csv("data/historical/aapl_ohlc.csv")  # Save for later use
