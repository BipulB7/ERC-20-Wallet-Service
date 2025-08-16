# Wallet Balance Service (Local)

End-to-end toy service for computing a wallet's USD balance **as-of** a timestamp.

## What it does
- Ingests token **transfers** and **prices**.
- Stores them in Postgres (Timescale-ready schema).
- Serves `GET /balance?wallet=&as_of=` with an **as-of price join** and **LRU/Redis cache**.
- Includes basic reorg/backfill hooks.

## Quick start
1) Copy `.env.example` → `.env` and adjust if needed.
2) `docker compose up --build`
3) In another terminal:
   - `docker compose exec app python scripts/seed_prices.py`
   - `docker compose exec app python scripts/seed_transactions.py`
4) Hit the API:
   - `curl "http://localhost:8000/balance?wallet=0xA1&as_of=2025-06-12T00:00:00Z"`

## Design sketch (half page)

Ingest → Decode/Validate → Store
