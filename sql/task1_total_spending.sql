-- Calculate the total spending by each user.
-- The query groups orders by `user_id` and sums the amount column.
SELECT
    user_id,
    SUM(amount) AS total_spending
FROM orders
GROUP BY user_id
ORDER BY user_id;