-- Project 1: Healthcare Claims & Denials Analytics
-- Query 1: Claim status breakdown

SELECT
    status,
    COUNT(*) AS total_claims
FROM claims_cleaned
GROUP BY status
ORDER BY total_claims DESC;