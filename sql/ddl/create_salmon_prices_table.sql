CREATE TABLE IF NOT EXISTS salmon_prices (
    week_start  DATE          PRIMARY KEY,
    price_nok   NUMERIC(10,2) NOT NULL,
    source      VARCHAR(50)   DEFAULT 'SSB',
    created_at  TIMESTAMPTZ   DEFAULT NOW()
);
