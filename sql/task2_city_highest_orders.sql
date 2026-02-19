-- Identify the city with the highest total orders in terms of amount.
-- Join users and orders on user_id, sum amounts per city, and return the top city.
SELECT
    u.city,
    SUM(o.amount) AS total_amount
FROM users u
JOIN orders o ON u.user_id = o.user_id
GROUP BY u.city
ORDER BY total_amount DESC
LIMIT 1;