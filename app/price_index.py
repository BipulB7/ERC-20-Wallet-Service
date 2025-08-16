# Scope: in-memory price index + as-of lookup (binary search); optional LRU cache.
from bisect import bisect_right
from functools import lru_cache
from decimal import Decimal
from typing import Dict, Tuple, List
from app.models import load_price_series

PRICE_CACHE: Dict[str, Tuple[List[int], List[Decimal]]] = {}

def warm_token(token: str):
    # TODO: load series from DB, coerce to Decimal, store in PRICE_CACHE
    
    ts,px = load_price_series(token)
    PRICE_CACHE[token] = (ts,[Decimal(str(p)) for p in px])

def get_series(token: str) -> tuple[list[int], list[Decimal]]:
    if token not in PRICE_CACHE:
        warm_token(token)
    return PRICE_CACHE[token]

@lru_cache(maxsize=200_000)
def asof_price(token: str, t: int, stale_seconds: int | None = None) -> Decimal:
    """
    TODO:
    - Binary search latest price where ts <= t
    - If none, return Decimal('0')
    - If stale_seconds set and (t - ts) > stale_seconds -> return Decimal('0')
    """
    ts , px = get_series(token)
    i = bisect_right(ts,t) - 1
    if i < 0:
        return Decimal("0")
    if stale_seconds is not None and (t-ts[i]) > stale_seconds:
        return Decimal("0")
    return px[i]
