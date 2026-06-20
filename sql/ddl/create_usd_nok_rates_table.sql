CREATE TABLE IF NOT EXISTS usd_nok_rates (
    fecha         DATE          PRIMARY KEY,
    valor_usd_nok NUMERIC(10,4) NOT NULL,
    source        VARCHAR(50)   DEFAULT 'Frankfurter',
    created_at    TIMESTAMPTZ   DEFAULT NOW()
);
