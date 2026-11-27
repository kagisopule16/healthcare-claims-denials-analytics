
SELECT
    CASE
        WHEN auth_turnaround_hrs <= 72 THEN '72 hours or less'
        WHEN auth_turnaround_hrs > 72 THEN 'More than 72 hours'
    END AS authorisation_time_group,

    COUNT(*) AS total_claims,

    SUM(
        CASE WHEN status = 'Denied' THEN 1 ELSE 0 END
    ) AS denied_claims,

    ROUND(
        100.0 * SUM(
            CASE WHEN status = 'Denied' THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS denial_rate_pct

FROM claims_cleaned
WHERE auth_required = 'Y'
  AND auth_turnaround_hrs IS NOT NULL

GROUP BY authorisation_time_group
ORDER BY denial_rate_pct DESC;
