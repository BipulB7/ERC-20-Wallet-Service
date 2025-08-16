# Scope: HTTP API shell using FastAPI. Converts input, calls model/index layers.
from fastapi import FastAPI, HTTPException, Query
from decimal import Decimal
from app.models import sum_balances_asof
from app.price_index import asof_price

app = FastAPI(title="Wallet Balance Service (Skeleton)")

@app.get("/health")
def health():
    # TODO: optionally check DB connection, cache warm status
    return {"ok": True}

@app.get("/balance")
def balance(wallet: str = Query(...), as_of: str = Query(...), stale_seconds: int | None = Query(None)):
    """
    TODO:
    - parse as_of (ISO8601 -> unix)
    - fetch per-token balances as of that time
    - for each token, fetch as-of price (apply staleness if provided)
    - sum to total; floor if needed; return JSON
    """
    raise HTTPException(501, detail="Not implemented")
