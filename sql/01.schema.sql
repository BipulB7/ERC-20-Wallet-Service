-- Tokens
CREATE TABLE IF NOT EXISTS tokens (
  token TEXT PRIMARY KEY
);

-- Prices (append-only)
CREATE TABLE IF NOT EXISTS prices (
  token TEXT NOT NULL REFERENCES tokens(token),
  ts BIGINT NOT NULL,           -- unix seconds
  price_usd DOUBLE PRECISION NOT NULL,
  PRIMARY KEY (token, ts)
);
CREATE INDEX IF NOT EXISTS prices_token_ts_idx ON prices(token, ts);

-- Transfers (event-sourced)
CREATE TABLE IF NOT EXISTS transfers (
  wallet TEXT NOT NULL,
  token  TEXT NOT NULL REFERENCES tokens(token),
  amount NUMERIC NOT NULL,      -- human units (Decimal)
  ts BIGINT NOT NULL,           -- unix seconds
  -- reorg safety fields (optional in this toy)
  block_number BIGINT,
  tx_index INT,
  log_index INT,
  is_reorged BOOLEAN DEFAULT FALSE,
  PRIMARY KEY (wallet, token, ts, COALESCE(block_number,0), COALESCE(tx_index,0), COALESCE(log_index,0))
);
CREATE INDEX IF NOT EXISTS transfers_wallet_ts_idx ON transfers(wallet, ts);
CREATE INDEX IF NOT EXISTS transfers_token_idx ON transfers(token);
