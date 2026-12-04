-- Measure response time against ticket SLA.
SELECT ticket,MAX(0,response_min-target_min) AS breach_minutes
FROM observations
ORDER BY breach_minutes DESC;
