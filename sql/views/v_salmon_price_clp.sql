-- Vista que convierte el precio del salmon de NOK a CLP.
--
-- Conversion: price_nok / valor_usd_nok * valor_usd_clp
--
-- Para cada semana de salmon_prices, busca el tipo de cambio
-- disponible mas cercano en fecha (ultimo disponible anterior o igual).
-- Esto maneja correctamente feriados y fines de semana.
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
