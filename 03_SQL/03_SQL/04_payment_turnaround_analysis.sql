
SELECT
    payer_name,
    COUNT(payment_date) AS paid_claims,
    ROUND(AVG(days_to_payment), 2) AS avg_days_to_payment,
    MIN(days_to_payment) AS fastest_payment_days,
    MAX(days_to_payment) AS slowest_payment_days
FROM claims_cleaned
WHERE payment_date IS NOT NULL
GROUP BY payer_name
ORDER BY avg_days_to_payment DESC;
