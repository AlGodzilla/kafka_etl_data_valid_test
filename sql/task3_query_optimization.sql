-- Example of optimizing a query that calculates total order amounts per user.
--
-- Original (inefficient) version:
--
--   SELECT u.name, u.age, u.city, SUM(o.amount) AS total
--   FROM users u
--   LEFT JOIN orders o ON u.user_id = o.user_id
--   GROUP BY u.user_id, u.name, u.age, u.city
--   HAVING SUM(o.amount) > 100;
--
-- Problems with the original query:
--   * A left join returns all users even when there are no matching orders; if we only care about users with orders, an inner join is sufficient and reduces the result set.
--   * Grouping by multiple columns makes the grouping operation more expensive than necessary.  Grouping only by `u.user_id` is enough because user_id uniquely identifies the user.
--   * No supporting index exists on orders.user_id; creating one will accelerate the join and aggregation.

-- Optimised version:
-- Add an index on the foreign key to improve join performance.
CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders (user_id);

-- Perform an inner join and group only by user_id.  Selecting the user_id and the aggregated amount avoids redundant grouping columns.
SELECT
    u.user_id,
    SUM(o.amount) AS total
FROM orders o
JOIN users u ON u.user_id = o.user_id
GROUP BY u.user_id
HAVING SUM(o.amount) > 100;