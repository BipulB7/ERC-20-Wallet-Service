# Scope: block-range backfills (simplified, pluggable provider).

from typing import Any
from decimal import Decimal
from datetime import datetime
import random

# Replace with your DB + state helpers
from app.db.transfers import insert_transfers  # <-- your DB insert helper
from app.state import save_checkpoint          # <-- checkpoint table helper


# ---- Provider mocks ----
def fetch_block(block_number: int) -> dict[str, Any]:
    """
    Mock: return a block with a timestamp and fake transactions.
    Replace with web3.eth.get_block(block_number).
    """
    return {
        "number": block_number,
        "timestamp": int(datetime.utcnow().timestamp()),
        "transactions": [f"0x{block_number:06x}{i}" for i in range(3)],  # fake tx hashes
    }


def fetch_logs(start_block: int, end_block: int) -> list[dict[str, Any]]:
    """
    Mock: generate fake ERC20 Transfer logs.
    Replace with web3.eth.get_logs({fromBlock, toBlock, topics=[Transfer]}).
    """
    logs: list[dict[str, Any]] = []
    for block in range(start_block, end_block + 1):
        for i in range(2):  # 2 logs per block
            logs.append({
                "blockNumber": block,
                "txIndex": i,
                "logIndex": i,
                "token": "USDC",
                "wallet": f"0xWallet{block}{i}",
                "amount": random.randint(1, 1000),
                "timestamp": fetch_block(block)["timestamp"],
            })
    return logs


# ---- Decoder ----
def decode_transfer_log(log: dict[str, Any]) -> tuple[str, str, Decimal, int, int, int, int]:
    """
    Decode ERC20 Transfer log into DB row.

    Returns:
      (wallet, token, amount, ts, block_number, tx_index, log_index)
    """
    return (
        log["wallet"],
        log["token"],
        Decimal(str(log["amount"])),
        log["timestamp"],
        log["blockNumber"],
        log["txIndex"],
        log["logIndex"],
    )


# ---- Backfill orchestration ----
def backfill_blocks(start_block: int, end_block: int):
    """
    Fetch logs, decode ERC-20 Transfers, insert into DB,
    and record checkpoint.
    """
    print(f"Backfilling blocks {start_block}..{end_block}")

    # 1. Fetch logs
    logs = fetch_logs(start_block, end_block)
    if not logs:
        print("No logs in this range.")
        return

    # 2. Decode into DB rows
    rows = []
    for log in logs:
        try:
            row = decode_transfer_log(log)
            rows.append(row)
        except Exception as e:
            print(f"Decode error: {e} for log {log}")

    # 3. Idempotent insert into DB
    if rows:
        insert_transfers(rows)
        print(f"Inserted {len(rows)} transfers.")

    # 4. Save checkpoint
    save_checkpoint("transfers_backfill", end_block)
    print(f"Checkpoint saved at block {end_block}.")


if __name__ == "__main__":
    backfill_blocks(10000000, 10000002)
