-- Inicialización completa de la base de datos salmon_db
-- Ejecutado automáticamente por PostgreSQL al crear el contenedor

CREATE TABLE IF NOT EXISTS exchange_rates (
    fecha         DATE          PRIMARY KEY,
    valor_usd_clp NUMERIC(10,2)
);

CREATE TABLE IF NOT EXISTS salmon_prices (
    week_start  DATE          PRIMARY KEY,
    price_nok   NUMERIC(10,2) NOT NULL,
    source      VARCHAR(50)   DEFAULT 'SSB',
    created_at  TIMESTAMPTZ   DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS usd_nok_rates (
    fecha         DATE          PRIMARY KEY,
    valor_usd_nok NUMERIC(10,4) NOT NULL,
    source        VARCHAR(50)   DEFAULT 'Frankfurter',
    created_at    TIMESTAMPTZ   DEFAULT NOW()
);

CREATE OR REPLACE VIEW v_salmon_price_clp AS
WITH closest_usd_nok AS (
    SELECT DISTINCT ON (sp.week_start)
        sp.week_start,
        un.valor_usd_nok
    FROM salmon_prices sp
    LEFT JOIN usd_nok_rates un ON un.fecha <= sp.week_start
    ORDER BY sp.week_start, un.fecha DESC
),
closest_usd_clp AS (
    SELECT DISTINCT ON (sp.week_start)
        sp.week_start,
        er.valor_usd_clp
    FROM salmon_prices sp
    LEFT JOIN exchange_rates er ON er.fecha <= sp.week_start
    ORDER BY sp.week_start, er.fecha DESC
)
SELECT
    sp.week_start,
    sp.price_nok,
    un.valor_usd_nok,
    uc.valor_usd_clp,
    ROUND(
        (sp.price_nok / un.valor_usd_nok * uc.valor_usd_clp)::numeric,
        2
    ) AS price_clp
FROM salmon_prices sp
LEFT JOIN closest_usd_nok un ON sp.week_start = un.week_start
LEFT JOIN closest_usd_clp uc ON sp.week_start = uc.week_start;
