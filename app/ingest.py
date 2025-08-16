# Scope: transform/validate JSON into DB rows; dedupe; idempotent writes.
from decimal import Decimal
from app.models import upsert_tokens, insert_prices, insert_transfers

def ingest_prices(prices_json: dict):
    """
    TODO:
    - upsert tokens
    - flatten token->prices array into rows
    - insert_pricess (idempotent keys: token, ts)
    """
    tokens = prices_json.keys()
    upsert_tokens(tokens)
    rows = []

    for token,data in prices_json.items():
        for entry in data['prices']:
            rows.append((token.lower(), int(entry['timestamp']), float(entry['price'])))
    insert_prices(rows)

    




def ingest_transfers(transfers_json: list[dict]):
    """
    TODO:
    - upsert tokens
    - map JSON fields -> (wallet, token, amount(human), ts, block_number?, tx_index?, log_index?)
    - insert_transfers (idempotent on composite PK)
    """
    tokens = {row['token'].lower() for row in transfers_json}
    upsert_tokens(tokens)

    rows = []

    for r in transfers_json:
        rows.append((r['wallet_address'].lower(),r['token'].lower(),Decimal(str(r['amount'])), int(r['timestamp']), r.get("block_number"),r.get("tx_index"),r.get('log_index')))
    insert_transfers(rows)