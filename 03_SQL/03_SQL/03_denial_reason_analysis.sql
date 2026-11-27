
SELECT
    d.carc_code,
    d.denial_reason,
    d.category,
    COUNT(c.claim_id) AS denied_claims,
    ROUND(
        100.0 * COUNT(c.claim_id) /
        (SELECT COUNT(*)
         FROM claims_cleaned
         WHERE status = 'Denied'),
        2
    ) AS denial_percentage
FROM claims_cleaned c
JOIN denial_reasons_cleaned d
    ON c.carc_code = d.carc_code
WHERE c.status = 'Denied'
GROUP BY
    d.carc_code,
    d.denial_reason,
    d.category
ORDER BY denied_claims DESC;
