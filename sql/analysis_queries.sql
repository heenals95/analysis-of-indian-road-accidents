-- 1. Top cities by total accident count
SELECT city, state, COUNT(*) AS total_accidents
FROM road_accidents
GROUP BY city, state
ORDER BY total_accidents DESC, city ASC
LIMIT 10;

-- 2. Severity breakdown by state
SELECT state,
       accident_severity,
       COUNT(*) AS accidents
FROM road_accidents
GROUP BY state, accident_severity
ORDER BY state, accidents DESC;

-- 3. Weather conditions associated with the highest average risk score
SELECT weather,
       ROUND(AVG(risk_score), 3) AS avg_risk_score,
       COUNT(*) AS total_accidents
FROM road_accidents
GROUP BY weather
ORDER BY avg_risk_score DESC, total_accidents DESC;

-- 4. Peak-hour pressure by city
SELECT city,
       SUM(CASE WHEN is_peak_hour = 1 THEN 1 ELSE 0 END) AS peak_hour_accidents,
       COUNT(*) AS total_accidents,
       ROUND(100.0 * SUM(CASE WHEN is_peak_hour = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS peak_hour_pct
FROM road_accidents
GROUP BY city
HAVING COUNT(*) >= 5
ORDER BY peak_hour_pct DESC, total_accidents DESC;

-- 5. Monthly accident trend
SELECT substr(accident_date, 1, 7) AS accident_month,
       COUNT(*) AS total_accidents,
       SUM(casualties) AS total_casualties
FROM road_accidents
GROUP BY accident_month
ORDER BY accident_month;

-- 6. Road type and severity relationship
SELECT road_type,
       accident_severity,
       COUNT(*) AS accidents,
       ROUND(AVG(vehicles_involved), 2) AS avg_vehicles_involved
FROM road_accidents
GROUP BY road_type, accident_severity
ORDER BY road_type, accidents DESC;