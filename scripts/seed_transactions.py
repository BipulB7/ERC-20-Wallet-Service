# Scope: load a small JSON into DB for transfers (dev convenience).

import json
from pathlib import Path
from app.ingest import ingest_transfers  # your ingest function

def main():
    # Load the local sample file
    sample_path = Path(__file__).parent / "../samples/transfers.json"
    with open(sample_path, "r") as f:
        transfers = json.load(f)

    # Call into your ingestion logic
    # TODO in app.ingest.ingest_transfers: store in DB with proper schema
    ingest_transfers(transfers)

if __name__ == "__main__":
    main()
