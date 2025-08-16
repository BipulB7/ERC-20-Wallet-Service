#  DB read/write operations (no business logic).
from decimal import Decimal
from typing import Iterable, Tuple
from app.db import get_conn

def upsert_tokens(tokens: Iterable[str]) -> None:
    # TOdo: insert tokens; ON CONFLICT DO NOTHING
    if not tokens:
        return
    with get_conn() as conn, conn.cursor() as curr:
        curr.executemany('INSERT INTO tokens(token) VALUES(%s) ON CONFLICT DO NOTHING')
        conn.commit()
    
    #TOKENS.update(tokens)



def insert_prices(rows: Iterable[Tuple[str, int, float]]) -> None:
    with get_conn() as conn, conn.cursor() as curr:
        curr.executemany(
            "INSERT INTO prices(token,ts,price_usd) VALUES(%s,%s,%s) ON CONFLICT DO NOTHING",
            rows
        )
        conn.commit()
    
    #for token, ts, price in rows:
        #PRICES[token].append((ts, price))
    # optionally keep sorted by ts
    #PRICES[token].sort()

def insert_transfers(rows: Iterable[Tuple[str, str, Decimal, int, int | None, int | None, int | None]]) -> None:
    with get_conn() as conn, conn.cursor() as cur:
        cur.executemany(
            """
            INSERT INTO transfers(wallet, token, amount, ts, block_number, tx_index, log_index)
            VALUES(%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT DO NOTHING
            """,
            rows,
        )
        conn.commit()
    #for wallet, token, amount, ts, *_ in rows:
        #TRANSFERS[wallet].append((token, amount, ts))

def load_price_series(token: str) -> tuple[list[int], list[float]]:
    # TODO: select (ts, price_usd) ordered by ts -> return lists
    with get_conn() as conn,conn.cursor() as curr:
        curr.execute("SELECT ts, price_usd FROM prices WHERE token = %s ORDER by ts", (token,))
        data = curr.fetchall()
        if not data: return [],[]
        ts, px = zip(*data)
        return list(ts), list(px)
    
    #series = PRICES.get(token, [])
    #if not series:
        #return [], []
    #ts, px = zip(*sorted(series))
    #return list(ts), list(px)



def sum_balances_asof(wallet: str, asof_ts: int) -> dict[str, Decimal]:
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            """
            SELECT token, COALESCE(SUM(amount),0) AS bal
            FROM transfers
            WHERE wallet = %s AND ts <= %s AND is_reorged = FALSE
            GROUP BY token
            """,
            (wallet, asof_ts),
        )
        return {token: Decimal(str(bal)) for token, bal in cur.fetchall()}

    #bals = defaultdict(Decimal)
    #for token, amount, ts in TRANSFERS.get(wallet, []):
        #if ts <= asof_ts:  # reverse scan would speed this up if sorted
            #bals[token] += amount
    #return dict(bals)

