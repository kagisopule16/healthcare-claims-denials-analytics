
-- Query 3: Denial rate by payer

SELECT
    payer_name,
    COUNT(*) AS total_claims,

    SUM(
        CASE
            WHEN status = 'Denied' THEN 1
            ELSE 0
        END
    ) AS denied_claims,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN status = 'Denied' THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS denial_rate_pct

FROM claims_cleaned

GROUP BY payer_name

ORDER BY denial_rate_pct DESC;
