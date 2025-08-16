from pathlib import Path
import json
from app.ingest import ingest_prices

def main():
    with open(Path(__file__).parent / "../samples/prices.json") as f:
        prices = json.load(f)
    ingest_prices(prices)

if __name__ == "__main__":
    main()
